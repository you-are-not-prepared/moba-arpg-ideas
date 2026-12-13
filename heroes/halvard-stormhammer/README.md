# Halvard, Stormhammer

**Status:** proposal, 2026-12-13, part of [ten new heroes](../ten-new-heroes/). Not scheduled. Numbers are first versions.

> A hammer-swinging diver who chains himself to his target and won't let go.

| | |
|---|---|
| Role | Melee diver |
| Damage type | Lightning (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire 0 · Frost +5 · Nature -15 · Lightning +25 · Physical -5 · Air +10 |
| Spell colours | Electric blue / white / brass |
| Base stats | 650 HP · 33 damage · 1 range (melee) · 1.1 attacks/s · 6.7 speed · 300 mana |
| New mechanic | **Tethers** (and the **recast**, shared with [Eira](../eira-frostblade/)) |

## The new mechanic: tethers

A **tether** is a crackling line between Halvard and one enemy hero. It **holds** as long as the enemy stays within **6m** of him; if it holds for its full time, something happens (a stun). If the enemy gets further than 6m away, it **snaps** and nothing happens. One tether at a time.

It makes a fight a chase with a clock on it: the enemy has a few seconds to get away, and everything that helps them get away (dashes, slows on Halvard, a swap) suddenly matters.

## Passive: Live Wire
His spell hits on an enemy hero **tether** him to it for **2.5s**. If the tether holds, the target takes Lightning damage (40 + 5 per level) and is **stunned 0.75s**. While a tether holds, his attacks on that hero are 15% faster.

## Signature (Q): Storm Hammer
Throws his hammer in a line (**8m**). The first enemy hit takes damage (and Live Wire tethers it if it's a hero). **Recast** within 3s to **dash to the target** and strike it again for 50% of the damage. It takes his damage type and look, and sells back for its full price.

The recast is the second new piece: a spell that can be cast a second time within a short window to do its second part. Eira's Frostcut uses it too.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 60 | 11s | 45 |
| 2 | 85 | 10.5s | 47 |
| 3 | 110 | 10s | 49 |
| 4 | 135 | 9.5s | 51 |
| 5 | 160 | 9s | 53 |

## Ultimates (R, chosen at level 6)

### A: High Voltage
For 6s, Live Wire's tethers stun after **1.25s** instead of 2.5s, and his attacks **chain** to 2 more enemies within 4m for 50%.

| Rank | Duration | Cooldown | Mana |
|---|---|---|---|
| 1 | 6s | 80s | 80 |
| 2 | 6s | 70s | 80 |
| 3 | 6s | 60s | 80 |

### B: Storm Anchor
Slams his hammer into the ground at his feet (4m): damage, and **every enemy hero** in range is tethered **to the hammer** for 2s. Those still within 7m of it when it ends are **pulled 2m toward it** and **stunned 1s**.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 120 | 90s | 100 |
| 2 | 180 | 75s | 100 |
| 3 | 240 | 60s | 100 |

### C: Stormbreak
*New, shared by Lightning, melee heroes.* Slams the ground round the hero (3.5m): damage and a **0.75s stun**, then static stays on the ground for 3s and arcs to enemies inside twice a second.

| Rank | Damage / arc | Cooldown | Mana |
|---|---|---|---|
| 1 | 120 / 15 | 70s | 80 |
| 2 | 180 / 22 | 60s | 80 |
| 3 | 240 / 30 | 50s | 80 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **tethers hold out to 8m** or **+0.25s Live Wire stun**.
- Level 16: **tethers stun after 2s** or **+15 attack damage**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, High Voltage | +1.5s · or · -15% cooldown | +1 chain · or · -25% cooldown |
| B, Storm Anchor | +1m radius · or · -15% cooldown | +0.5s stun · or · -25% cooldown |
| C, Stormbreak | +0.25s stun · or · +20% damage | +25% radius · or · +30% damage |

## Playstyle
Throws the hammer at a squishy target, dashes in on the recast and stays on it until the tether stuns, then the team follows up. Storm Anchor turns a team fight round him into a group stun if the enemies can't spread out in time.

**Good against:** heroes who can't get 6m away fast (Varga, Calla, Mirela, Brann). **Weak against:** dashes and swaps (Thessa, Eira, Wren), Dagna's Unstoppable, and slows that keep him from following.

## What it needs in the game
- A `Tether` status in `Scripts/Statuses/` (source, target, range, time, what happens when it holds); the line reuses the tether look from Bulwark and Cauterize. Network sync for both ends.
- `LiveWirePassive` in `Scripts/Heroes/` on top of `SpellHitPassive`.
- **Recast** in `AbilityCaster`: after a cast, a window in which the same slot casts the second part, with its own (no) mana cost; the cooldown starts when the window ends. A recast prompt on the slot in the HUD.
- Storm Hammer: a `ProjectileSpell` whose recast is a dash to the hit target (`BlinkStrikeSpell`). Storm Anchor: a burst that tethers to a point. Stormbreak: a `BurstSpell` with a stun plus a short `GroundZone` that arcs.
- Bots: throw at a hero within 8m, always recast when the target is low or alone; Storm Anchor when 2+ enemy heroes are within 4m.
