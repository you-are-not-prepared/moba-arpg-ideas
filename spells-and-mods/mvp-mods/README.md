# MVP mods (30)

**Status:** being built in moba-arpg-game (started 2026-12-11), for [moba-arpg-game#49](https://github.com/you-are-not-prepared/moba-arpg-game/issues/49) "30 complete mods" in the Version 1.0 - MVP milestone. Names, numbers and effects are first versions to rewrite and tune. The [assumptions](#assumed-for-now) below were made so building could start; change any of them.

## Summary

Thirty support mods for the shop. A mod is socketed into a spell slot (3 sockets per slot, more with some ultimates) and changes the spell in it. **Mods are where builds happen:** the same Bolt is a shotgun with Volley, a chain of sparks with Chain, or a slow, heavy sniper shot with Heavy Shot and Velocity.

They cover **every kind of spell** in [the 20 shop spells](../mvp-shop-spells/): projectiles, areas, melee, damage over time, movement and ally spells. Each one works with the spells whose **tags** it needs (a Pierce mod needs a Projectile spell). Most of them trade something: more damage for a longer cooldown, a bigger area for less damage.

**Rough split:** 6 projectile, 5 area, 5 melee, 10 for any damaging spell, 1 duration, 1 movement, 2 ally. Two of today's placeholders (Volley, Fork) stay, finished; the third (Searing) is replaced by Infused.

## How it works today

Code links point at the game repo's `dev` branch as of 2026-12-11.

- Three placeholder mods are in the shop, built in `GameBuilder.cs` (`Mod(...)`):

  | Mod | Needs | Does | Cost |
  |---|---|---|---|
  | Volley | Projectile | +2 projectiles in a fan | 500 |
  | Fork | Projectile | Projectiles split in two on hit | 450 |
  | Searing | any spell | +30% damage, burn for 60% of the hit over 3s | 550 |

- `ModDefinition` is pure data: its fields add up into the cast's `SpellModifiers` (extra projectiles, forks, a damage multiplier, burn).
- A mod works only if the spell has all of the mod's `requiredTags`. Spell tags: `Projectile`, `AreaOfEffect`, `Melee`, `Duration`, `Movement`, `Ally` (the last three are new with the 20 spells).
- Each spell slot has 3 sockets; R has 3, and some ultimates give the basic slots a 4th. Mods in the inventory take a slot like items.
- **Type effects** (Fire burn, Frost slow, Nature heal, Lightning arc, Physical low-health bonus, Air push) are added to the **direct hits** of the shop spells. Mods that add effects on hit follow the same rule: direct hits only, never damage over time ticks, zones or chained hits.
- Bots don't buy mods for now (`BotBrain.fullShopping` is off).

## The mods

Each mod lists what it does, its numbers, which spells it works with, and its price. "Hits" means direct hits (see above). "Damaging spell" means any spell that deals damage (so not Rally, Vanish or Challenge).

### Projectile (6)

| # | Mod | Does | Works with |
|---|---|---|---|
| 1 | **Volley** | +2 projectiles in a fan; each deals 20% less | Bolt, Lance, Blight, Snare, Hook, Mending Wave |
| 2 | **Fork** | Projectiles split in two on their first hit, flying off at ±30° | same |
| 3 | **Pierce** | Projectiles pass through every enemy; 15% less damage | same |
| 4 | **Chain** | Each hit jumps to 2 more enemies within 5m for 50% | same |
| 5 | **Velocity** | Projectiles fly 40% faster and 25% further | same |
| 6 | **Heavy Shot** | Projectiles are 50% bigger and deal 30% more, but fly 30% slower | same |

- Volley and Fork stay from the placeholders. Volley gets the 20% penalty so 3 projectiles aren't 3 times the damage (Kael's passive adds a projectile too).
- On Mending Wave, Volley, Fork and Chain also spread the heal (the wave heals each ally once per projectile).

### Area (5)

| # | Mod | Does | Works with |
|---|---|---|---|
| 7 | **Expanse** | +30% area; 10% less damage | area spells: Eruption, Miasma, Vortex, Rend, Sunder, Riposte, Challenge, Rally |
| 8 | **Concentrate** | -25% area; 30% more damage | damaging area spells |
| 9 | **Echo** | The spell happens again at the same spot 0.8s later, for 50% | ground-targeted area spells: Eruption, Miasma, Vortex, Rend, Sunder |
| 10 | **Shockwave** | Hits push enemies 1.5m away from the centre | damaging area spells |
| 11 | **Implosion** | Hits pull enemies 1m toward the centre | damaging area spells |

- Expanse and Concentrate change the radius of circles and the length of cones and lines. On Rally and Challenge, Expanse grows the area that's buffed or taunted.
- Echo repeats everything, effects included (the second Vortex pulls again, the second Miasma lays a second zone). It's cancelled if you're stunned or dead when it fires.

### Melee (5)

| # | Mod | Does | Works with |
|---|---|---|---|
| 12 | **Brutal** | 25% more damage, but no type effect | melee spells |
| 13 | **Reach** | +1m reach (cones, slams, Riposte's and Challenge's circles) | melee area spells: Rend, Sunder, Riposte, Challenge |
| 14 | **Rupture** | Hits make the enemy bleed for 40% of the damage over 4s (Physical) | damaging melee spells |
| 15 | **Sweep** | Single-target hits also deal 50% to other enemies within 2m of the target | single-target melee: Charge, Shadowstep, Drain Strike |
| 16 | **Bloodthirst** | Hits heal you for 12% of the damage | damaging melee spells |

### Any damaging spell (10)

| # | Mod | Does | Works with |
|---|---|---|---|
| 17 | **Infused** | 15% more damage and the type effect is twice as strong | damaging spells |
| 18 | **Finisher** | 40% more damage to targets below 35% health | damaging spells |
| 19 | **Opener** | 35% more damage to targets above 90% health | damaging spells |
| 20 | **Duelist** | 25% more damage to heroes, 25% less to everything else | damaging spells |
| 21 | **Crippling** | Hits slow 25% for 1.5s | damaging spells |
| 22 | **Concussive** | Hits stun for 0.35s; 30% longer cooldown | damaging spells |
| 23 | **Weakening** | Hits weaken the enemy (takes 10% more damage) for 3s | damaging spells |
| 24 | **Quickened** | 20% shorter cooldown; 15% less damage | any spell |
| 25 | **Efficient** | 35% less mana | any spell |
| 26 | **Momentum** | After casting, 25% more movement speed, fading over 2s | any spell |

- Quickened, Efficient and Momentum work with every spell, damaging or not.
- Infused replaces Searing: instead of a Fire burn on any hero, it doubles the hero's own type effect (a Fire hero burns twice as much, a Frost hero slows twice as much, a Nature hero heals twice as much...).
- Finisher and Physical's type effect stack (Physical: +15% below 40% health).

### Duration (1)

| # | Mod | Does | Works with |
|---|---|---|---|
| 27 | **Prolonged** | Everything the spell leaves behind lasts 40% longer: zones, damage over time (same damage per second, so 40% more in total), buffs, shields, stealth, taunts | Blight, Miasma, Rend, Challenge, Ward, Rally, Empower, Vanish |

### Movement (1)

| # | Mod | Does | Works with |
|---|---|---|---|
| 28 | **Evasive** | After the spell, you take 25% less damage for 2s | Charge, Shadowstep, Vanish |

### Ally (2)

| # | Mod | Does | Works with |
|---|---|---|---|
| 29 | **Bolstering** | Heals and shields are 30% stronger | Mending Wave, Ward |
| 30 | **Sanctuary** | Allies you heal or shield also take 15% less damage for 3s | Mending Wave, Ward |

## Prices

Everything costs 1 gold while `TestPrices` is on. Proposed prices for later: **350** for the simple trades (Expanse, Concentrate, Quickened, Efficient, Momentum, Velocity), **450** for most, **550** for the strong ones (Volley, Chain, Echo, Infused, Concussive, Sweep, Prolonged), **650** for Fork. Total for a full slot: roughly 1,300-1,600.

## Assumed for now

So building could start right away, these were decided without a discussion; change any of them:

1. **Volley and Fork stay** (finished), counted in the 30. **Searing goes** (Infused replaces it).
2. **Direct hits only:** mods that add something on hit (Crippling, Rupture, Chain...) never trigger from damage over time ticks, zones, chained or forked hits, or other mods' extra hits. No mod triggers another mod.
3. **No randomness:** no "chance to" mods (stun chance, crit chance). This keeps spells predictable for the [spell prediction](../../game-performance/spell-prediction/README.md) plan.
4. **The same mod twice in one slot** isn't allowed: socketing a second copy shows a message (bots already avoid it).
5. **Ultimates take mods too,** like today: a mod works on R if the ultimate has the tags.
6. **"Damaging spell"** is a property of the spell, not a new tag: Rally, Vanish, Challenge and the heroes' pure buffs and heals don't accept damage mods.

## Building blocks

What the mods need that the game doesn't have yet:

| New piece | Used by | Notes |
|---|---|---|
| Cooldown and mana multipliers | Quickened, Efficient, Concussive | Where `AbilityCaster` charges a cast |
| After-cast effects | Momentum, Evasive, Echo | `AbilityCaster` right after `Execute`; Echo calls `Execute` again |
| One place for "a spell hits a unit" | every on-hit mod | Today five places call the type effects; they'd share one helper that does the damage bonuses, the type effect and the mod riders |
| Projectile speed, range, size, pierce, chain | Velocity, Heavy Shot, Pierce, Chain | `ProjectileSpell` has fixed values today; chain already exists for Kael's kit |
| Reach and area | Reach, Expanse, Concentrate | `SpellModifiers.Radius` exists; melee spells use their own reach |
| Duration and heal multipliers | Prolonged, Bolstering | Each Duration/Ally spell reads them |
| "Deals damage" on spells | the damage mods | A property, false for buffs, stealth, taunt and heals |
| Mod rules: excluded spells, no duplicates | all | `ModDefinition.Supports` |

## Open questions

1. **Volley's penalty:** 20% less per projectile, or none (today it has none)?
2. **Echo on melee spells:** a second Rend swing 0.8s later reads oddly. Keep it, or ground-targeted spells only (Eruption, Miasma, Vortex)?
3. **Concussive:** a stun on every hit of an area spell is strong in teamfights even at 0.35s. Is the 30% cooldown penalty enough?
4. **Ally mods:** only two. Add more (e.g. "Mending Wave also cleanses slows") once there are more ally spells?
5. **Prices:** is 350-650 the right spread next to spells (400-600)?

## What it touches in the game

- **`ModDefinition` and `SpellModifiers`:** many new fields, tooltips (`StatsText`) for each.
- **Spells:** every shop spell reads the modifiers it supports (speed, range, reach, area, duration, heals).
- **`AbilityCaster`:** cooldown and mana, after-cast effects, Echo.
- **The hit helper:** shared by `SpellArea`, `SpellProjectile`, `ChargeSpell`, `StrikeSpell`.
- **Shop and inventory:** the 30 mods in the catalog, after the spells; Searing removed.
- **Game server:** mods are computed by the server; their effects reach clients through the existing status, position and look sync. Nothing new to send.
