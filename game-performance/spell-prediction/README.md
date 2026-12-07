# Spell prediction

**Status:** idea, not scheduled. To be built after the MVP content ([Version 1.0 - MVP](https://github.com/you-are-not-prepared/moba-arpg-game/issues/46)), as part of the game-performance work. What we have now works fine on a local game server.

## Summary

On the game server, a spell only appears **a full round trip after you press the key**. On localhost that's about 0 ms and nobody notices. Over the internet it's 60–150 ms on every cast, which feels sluggish in a fast action RPG with skillshots.

The fix is **client-side prediction**: your own client shows the cast right away (animation, cooldown, the projectile leaving your hero). The server stays the only one that decides what actually happens (hits, damage, stuns), and your client lines its picture up with the server's when the answer arrives.

To make that possible, every spell is split into three parts:

| Part | What it is | Where it runs |
|---|---|---|
| **Shape** | directions, number of projectiles, origins, area centre and radius | client and server, with the same result |
| **Outcome** | damage, stuns, burns, buffs, cooldown refunds, gold | server only |
| **Visuals** | projectiles, explosions, spell looks | wherever someone is watching |

## How it works today

Code links point at the game repo's `dev` branch as of 2026-12-07.

1. You press Q. The client sends `CastServerRpc(slot, point, target)` and **does nothing else** ([NetworkHero.cs](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/Assets/_Project/Scripts/Net/NetworkHero.cs), "Orders").
2. The server walks the hero into range if needed, then `AbilityCaster.TryCast` checks it, pays mana, starts the cooldown and calls the spell's `Execute` ([AbilityCaster.cs](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/Assets/_Project/Scripts/Abilities/AbilityCaster.cs)).
3. `Execute` does everything at once. For example, [ProjectileSpell](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/Assets/_Project/Scripts/Abilities/ProjectileSpell.cs) works out the fan of directions, builds the damage payload and calls `SpellProjectile.Launch`, which calls `NetworkMatch.BroadcastSpellProjectile`.
4. Only then does the projectile appear on your screen, launched from where the **server** thinks your hero is.

Visuals are sent from inside gameplay code in three places: `SpellProjectile.Launch`, `SpellExplosion.Spawn` and `SpellLook`. Cooldown and mana on the client simply follow the server's numbers.

There is already a small version of prediction: inventory and loadout changes are made on the client right away, and the server's numbers are ignored for a moment (`_predictUntil` in `NetworkHero.SendLoadout`).

## The idea

### 1. Each spell declares how much the client may predict

```csharp
public enum CastPrediction
{
    None,        // nothing until the server confirms (e.g. Cooldown Reset)
    Cosmetic,    // cast animation, facing, cooldown/mana display right away
    Spawns,      // + the projectiles/areas it creates are shown right away
    MovesCaster, // + moves your own hero (Leap, dashes): needs movement prediction, see "Not covered"
}
```

### 2. The shape is a pure function

```csharp
public abstract class AbilityDefinition : InventoryItem
{
    public virtual CastPrediction Prediction => CastPrediction.Cosmetic;

    // Pure: no side effects, no gameplay Random. Same inputs → same shape on client and server.
    public virtual CastShape Shape(in AbilityCastContext ctx) => CastShape.Empty;

    // Server and offline only: the real outcome. Visuals go through `fx`, never NetworkMatch directly.
    public abstract void Execute(in AbilityCastContext ctx, in CastShape shape, ICastFx fx);
}

public struct CastShape            // small and fixed-size, so it costs nothing to compute twice
{
    public ShotList Shots;          // (origin, direction) per projectile
    public Vector3 AreaCenter;
    public float AreaRadius;
    public float Delay;
}
```

There's **no separate `Predict()` per spell**. The client takes `Shape()` and draws it with the same visuals code. That means a new spell gets prediction for free if its shape is right, and spell authors never write two versions of the same spell.

### 3. Visuals go through one sink and carry a cast key

```csharp
public readonly struct CastKey { public readonly ulong HeroNetId; public readonly ushort Seq; public readonly byte Index; }

public interface ICastFx
{
    void Projectile(CastKey key, Vector3 origin, Vector3 dir, in ProjectileLook look);
    void ProjectileEnd(CastKey key, Vector3 at);
    void Area(CastKey key, Vector3 center, float radius, in AreaLook look);
}
```

There are three implementations:

- **`LocalFx`**: offline play, spawns visuals directly. This is today's behaviour.
- **`ServerFx`**: broadcasts with the key. It replaces the `NetworkMatch.Instance` calls in `SpellProjectile`, `SpellExplosion` and `SpellLook`.
- **`PredictedFx`**: the owning client spawns visuals right away and remembers them by key.

### 4. The cast round trip

```
Owning client                                   Server
─────────────                                   ──────
press Q
GetCastBlock() == None && InCastRange()?  ──no──► send as today (walk into range first, no prediction)
seq++
shape = spell.Shape(ctx)
PredictedFx draws shape, keyed (hero, seq, i)
predicted cooldown + mana (like _predictUntil)
CastServerRpc(slot, point, target, seq) ───────► TryCast → Execute(ctx, Shape(ctx), ServerFx(seq))
                                                 broadcasts carry (hero, seq, i)
owner: key matches → ADOPT the predicted ◄────── SpellProjectileClientRpc(key, …)
  visual and blend it to the server's position
others: spawn as today
                                                 TryCast failed (stunned, no mana…)
owner: destroy predicted visuals, drop    ◄───── CastRejectedClientRpc(seq, CastBlock)
  predicted cooldown/mana
no word within ~2×RTT → drop the prediction
```

A cast that first needs to walk into range isn't predicted: the server decides when the hero arrives.

### 5. Example: ProjectileSpell under the pattern

```csharp
public override CastPrediction Prediction => CastPrediction.Spawns;

public override CastShape Shape(in AbilityCastContext ctx)
{
    Vector3 dir = Flat(ctx.Point - ctx.Caster.transform.position, ctx.Caster.transform.forward);
    Vector3 origin = ctx.Caster.transform.position + dir * (ctx.Caster.radius + 0.3f);
    int count = 1 + Mathf.Max(0, ctx.Modifiers.extraProjectiles);
    var shape = new CastShape();
    for (int i = 0; i < count; i++)
        shape.Shots.Add(origin, Quaternion.Euler(0f, (i - (count - 1) * 0.5f) * spreadAngle, 0f) * dir);
    return shape;
}

public override void Execute(in AbilityCastContext ctx, in CastShape shape, ICastFx fx)
{
    var payload = BuildPayload(ctx);            // damage, burn, stun, chain, StaticCharge: server only
    for (int i = 0; i < shape.Shots.Count; i++)
        SpellProjectile.Launch(shape.Shots[i], payload, fx, ctx.Key(i));
}
```

Forks, chains and explosions only happen **on a hit**, so they stay server-only and the client never predicts them. That's on purpose: guessing hits on the client is how you get "I saw it hit but it didn't".

## Rules for writing spells

These rules make a spell ready for prediction, whether or not prediction exists yet. Once the work starts, they go into the game repo's `new-hero` skill and CONTRIBUTING.md.

1. **Outcomes go only in `Execute`.** `TakeDamage`, `Stun`, `Burning`, buffs, cooldown refunds and gold never go in `Shape` or in visuals code.
2. **`Shape` only reads things the client also knows:** the caster's position and facing, the cast point, rank, and `SpellModifiers`. Mods, ranks and passives already reach the client through the kit sync and `ChooseFromServer`, so `BuildModifiers` gives the same result on both sides. Hidden server state, like `StaticCharge.NextIsCharged`, has to stay out of the shape.
3. **No `UnityEngine.Random` in gameplay.** Visual jitter (`LightningBolt`, `SpellBurstEffect`) is fine. Server-only picks (`StormCloud`'s target) are fine. Anything that changes the shape has to be seeded from `(heroNetId, seq)`.
4. **Visuals go through `ICastFx`, never `NetworkMatch.Instance` directly**, so everything carries a key.
5. **Every spell sets `Prediction` on purpose.** The default is `Cosmetic`, and `Spawns` is opt-in once its `Shape` is pure.

## Analysis

### What it touches

- `AbilityDefinition`, `AbilityCaster` and every spell type with an `Execute`, 14 today: Aura, Buff, Burst, CooldownReset, ExtraSocketUltimate, Haste, Heal, Leap, Melee, Projectile, ShieldWall, SpellStorm, StormCloud, Zone.
- The visuals code that broadcasts by itself: `SpellProjectile`, `SpellExplosion`, `SpellLook`, `LightningBolt`.
- `NetworkHero` (cast RPC with `seq`, rejection RPC, predicted cooldown and mana) and `NetworkMatch` (broadcasts carry the key).
- Not touched: damage, damage types, mods, the shop, bots, the backend.

### Rough size, in steps

| Step | What | Size | Changes how the game plays? |
|---|---|---|---|
| 1 | Add `Shape`, `ICastFx` and `CastKey`, wrap every `Execute`; `LocalFx`/`ServerFx` behave exactly like today | medium, mostly mechanical | no |
| 2 | Pilot: `ProjectileSpell` gets `Spawns` and the client side of the round trip. Test with Unity Transport's network simulator at ~100 ms | medium, the tricky part | yes, Projectile only |
| 3 | `BurstSpell`, `ZoneSpell`, `MeleeSpell` (areas and cones) | small each | yes |
| 4 | The rest stay `Cosmetic`: instant cooldown and mana display only | small | yes, slightly |

Step 1 is safe to do on its own and can be checked with the existing tests (offline playtest + `pvp-e2e-test`).

### Why it's cheaper the sooner the rules are followed

The MVP content adds 20 spells ([game#48](https://github.com/you-are-not-prepared/moba-arpg-game/issues/48)), the ultimates of 10 heroes ([game#47](https://github.com/you-are-not-prepared/moba-arpg-game/issues/47)) and 30 mods ([game#49](https://github.com/you-are-not-prepared/moba-arpg-game/issues/49)). Each spell written with outcomes mixed into its visuals has to be taken apart again in step 1. Spells that already follow rules 1–3 only need to be wrapped. The rules cost almost nothing while writing a spell, and none of them need the prediction code to exist. See open question 2.

### Risks

- **Mismatched shapes:** if client and server compute a different shape (state the client doesn't have, an unsynced passive), the predicted projectile flies somewhere else and snaps. Rule 2 prevents this; a debug overlay that draws both would catch it.
- **Position drift:** the client predicts from where it sees its hero, the server from where the hero really is. Small differences are blended away; large ones (heavy lag, a stun the client hasn't heard about yet) end in a rejection.
- **Double visuals:** a broadcast that misses the key matching spawns a second projectile for the caster. Every broadcast must carry the key.

## Not covered by this idea

- **Moving your own hero (Leap, dashes, and moving in general).** The hero's NetworkTransform is server-authoritative, so any local move gets overwritten. Predicting movement means client movement prediction with reconciliation for the whole hero. That's the biggest single piece of netcode work and a separate idea. Until then, those spells are marked `MovesCaster` but run as `Cosmetic`, so they're easy to find later.
- **Hit fairness on the server (lag compensation).** The server can fast-forward a new projectile by half the caster's latency (capped at about 100 ms) so it lines up with what the caster saw. It's a server-only change and doesn't affect how spells are written.
- **Auto-attacks.** Ranged autos also come from the server (`NetworkMatch` → `Projectile.Launch`). The same key approach would work for them; see open question 4.

## Open questions

1. **When exactly?** Prediction only matters with real lag. Do it before inviting friends over the internet (game server stage 4c), or play 4c first and measure how bad it feels?
2. **Follow the writing rules already for the MVP spells?** Rules 1–3 cost almost nothing now and save the most work later. Rules 4–5 need the new types, so they wait.
3. **How far to go:** `Spawns` only, or also `MovesCaster` (the full movement prediction project)?
4. **Auto-attacks too**, or only spells?
5. **Which latency to design for:** one region (~30–60 ms) or worldwide (150 ms+)? This decides whether lag compensation is needed at all.
6. **Correcting a wrong guess:** blend the predicted projectile into the server's over a few frames, or snap it?
