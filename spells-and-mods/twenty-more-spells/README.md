# Twenty more shop spells (21-40)

**Status:** proposal, written 2026-12-13, for [moba-arpg-game#105](https://github.com/you-are-not-prepared/moba-arpg-game/issues/105) "20 more spells (21-40)", part of [moba-arpg-game#103](https://github.com/you-are-not-prepared/moba-arpg-game/issues/103) "Content round 2". Not scheduled. The second part of the round (10 heroes, 20 spells, 30 mods, 3 maps); everything is reviewed together once the round is written. Names, numbers and effects are first versions.

## Summary

The shop has 20 adaptive spells ([mvp-shop-spells](../mvp-shop-spells/), built for [moba-arpg-game#48](https://github.com/you-are-not-prepared/moba-arpg-game/issues/48)). This proposal adds **20 more**, so the shop has 40 to choose from for Q/W/E.

They follow the same rules as the first 20, as decided on 2026-12-11: every spell is **adaptive** (the hero's base damage type, colours and a name per type), direct hits get the **type effect**, heals and shields are flat, and everything costs **1 gold** while testing (the prices below are for later).

**What the 20 add:**
- **New kinds of crowd control:** silence in an area, **polymorph** (Hex), **fear** (Dread), **blind** (Blinding Flash), and a **tether** that stuns (Leash).
- **Answers:** an **anti-heal** (Wither) for the healing in the game, a **self-cleanse** (Purify), a **vision ward** (Sentry) that finds stealth and traps.
- **New ways to shoot:** a **homing** shot, a **returning** glaive, an aimed **channel** (Barrage), a **hold-to-charge** wave (Surge).
- **Melee gaps:** a leap, a spin, a pull-yourself-in, a reset-on-kill finisher, thorns.
- **Support:** heal over time, damage sharing with an ally, blink.
- **Reuse of the ten new heroes' mechanics** ([ten-new-heroes](../../heroes/ten-new-heroes/#the-new-mechanics-as-building-blocks)): tether, hold to charge, cleanse, Unstoppable, damage sharing and thorns become shop spells. Walls, traps and swaps stay with Mirela, Ottar and Wren for now, so those heroes keep their identity.

**Split:** 8 ranged, 6 melee, 6 any range (the first 20 were 8 / 7 / 5).

## How it works today

Code links point at the game repo's `dev` branch as of 2026-12-13.

- Shop spells are built in [`Editor/GameBuilder.ShopSpells.cs`](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/Assets/_Project/Editor/GameBuilder.ShopSpells.cs) with `Shop<T>(...)`: an id, a name per type, tags, type effects on or off, cooldown and mana by rank. The shop lists them ranged, melee, then any range.
- 5 ranks, scaling only with rank. Heroes have 550-740 health and 300-420 mana.
- **Tags for mods:** `Projectile`, `AreaOfEffect`, `Melee`, `Duration`, `Movement`, `Ally`.
- **Type effects** on direct hits: Fire burns 20% over 3s, Frost slows 15%, Nature heals 8%, Lightning arcs 20% to one more enemy, Physical +15% below 40% health, Air pushes 1m.
- **Effects the game has:** damage, stun, slow, root, pull and push, taunt, weaken, burn and typed damage over time, shields, heals, stealth, parry, channels, leaps, dashes, blink-strike, zones, auras, timed buffs, execute, silence (Nyx only), marks and reveal (Kael only).

The numbers below are pitched against the first 20: a spammable spell does about Bolt's damage, a long-cooldown control spell gives up damage.

## Coverage

| # | Spell | Range | Damage | Assassin | Over time | Control | Tank | Heal / shield | Utility |
|---|---|---|---|---|---|---|---|---|---|
| 21 | [Seeker](#21-seeker) | ranged | ● | | | | | | can't miss |
| 22 | [Glaive](#22-glaive) | ranged | ● | | | | | | |
| 23 | [Barrage](#23-barrage) | ranged | ● | | ● | | | | |
| 24 | [Surge](#24-surge) | ranged | ● | | | push | | | |
| 25 | [Wither](#25-wither) | ranged | ● | | | | | | anti-heal |
| 26 | [Null Field](#26-null-field) | ranged | | | | silence | | | |
| 27 | [Hex](#27-hex) | ranged | | ● | | polymorph | | | |
| 28 | [Leash](#28-leash) | ranged | ● | | | tether, stun | | | |
| 29 | [Leap Slam](#29-leap-slam) | melee | ● | | | slow | | | engage |
| 30 | [Whirl](#30-whirl) | melee | ● | | ● | | | | |
| 31 | [Latch](#31-latch) | melee | ● | ● | | stun | | | engage |
| 32 | [Reap](#32-reap) | melee | ● | ● | | | | | resets |
| 33 | [Spiked Guard](#33-spiked-guard) | melee | ● | | | | ● | | thorns |
| 34 | [Dread](#34-dread) | melee | | | | fear | ● | | peel |
| 35 | [Blink](#35-blink) | any | | ● | | | | | mobility |
| 36 | [Purify](#36-purify) | any | | | | | ● | | cleanse |
| 37 | [Lifeline](#37-lifeline) | any | | | ● | | | heal | |
| 38 | [Soul Link](#38-soul-link) | any | | | | | ● | protect | |
| 39 | [Sentry](#39-sentry) | any | | | | | | | vision |
| 40 | [Blinding Flash](#40-blinding-flash) | any | | | | blind | ● | | peel |

**Example builds** (Q is the signature spell), mixing old and new:
- **Ranged mage:** Barrage + Null Field, or Surge + Vortex.
- **Anti-heal mage:** Wither + Blight against a Maela, Calla or Oren team.
- **Ranged assassin:** Hex + Lance, or Seeker + Blink.
- **Melee assassin:** Latch + Reap, or Blink + Shadowstep.
- **Tank:** Spiked Guard + Challenge, or Dread + Leap Slam.
- **Bruiser:** Whirl + Drain Strike, or Leap Slam + Purify.
- **Support:** Lifeline + Soul Link, or Sentry + Blinding Flash.
- **Against crowd control:** Purify with anything.

## The spells

Each spell lists its shape, what it does, its numbers by rank (1 → 5), its tags (for mods) and its name per damage type (Fire / Frost / Nature / Lightning / Physical / Air). "Type damage" means the hero's base damage type.

### Ranged

#### 21. Seeker
*Poke that can't miss.*
Click an enemy within 11m: a slow orb flies after it and **follows it** until it hits. It is lost only if the target turns invisible or gets more than 16m away.
- **Numbers:** damage 60 / 85 / 110 / 135 / 160 · cooldown 6 → 4s · mana 35 → 45 · speed 14 · **450 gold**
- **Tags:** Projectile
- **Names:** Flame Wisp / Frost Wisp / Firefly / Ball Lightning / Tracking Shot / Wind Wisp
- **Built from:** `ProjectileSpell`. New: **homing** (steering toward a target each frame).

#### 22. Glaive
*Poke that rewards standing in the right place.*
Throws a spinning blade 10m in a line; it **comes back** to the caster, hitting every enemy it passes on the way out and again on the way back.
- **Numbers:** damage 55 / 80 / 105 / 130 / 155 per pass · cooldown 7 → 5s · mana 40 → 50 · speed 18 · **450 gold**
- **Tags:** Projectile
- **Names:** Sun Disc / Ice Disc / Briar Ring / Arc Disc / Glaive / Gale Disc
- **Built from:** `ProjectileSpell` with pierce. New: a **returning** projectile (flies back toward the caster's current position).

#### 23. Barrage
*Sustained ranged damage you aim while it fires.*
A 1.2s channel: fires **6 bolts**, one every 0.2s, toward where you aim. You can turn while channelling but not move. Each bolt hits the first enemy in its path.
- **Numbers:** 25 / 32 / 39 / 46 / 53 per bolt (150 → 318 if all hit) · cooldown 10 → 8s · mana 60 → 80 · 11m, speed 26 · **500 gold**
- **Tags:** Projectile, Duration
- **Names:** Ember Barrage / Hail Barrage / Thorn Spray / Spark Barrage / Rapid Fire / Gust Barrage
- **Built from:** `Channel` + `ProjectileSpell`. New: an **aimed channel** (reads the aim each shot, not once).

#### 24. Surge
*Hold to charge, release a wave.*
**Hold** the key up to 1.2s, then **release**: a wave in a 40° cone in front of you. Its length grows from 5m to 9m and its damage from 60% to 100% with the hold; a full charge also **pushes** enemies 1.5m back. You move 30% slower while holding.
- **Numbers:** full damage 110 / 150 / 190 / 230 / 270 · cooldown 9 → 7s · mana 50 → 70 · **500 gold**
- **Tags:** AreaOfEffect
- **Names:** Flame Surge / Frost Surge / Spore Surge / Static Surge / Force Wave / Gale Surge
- **Built from:** `MeleeSpell` cone (at range). Uses **hold to charge** from Sable's Long Draw ([heroes](../../heroes/sable-skyhunter/)).

#### 25. Wither
*The answer to healing.*
Marks a 3m circle up to 9m away. After 0.5s, enemies inside take damage and are **withered** for 5s: they get **50% less** from heals, shields and lifesteal.
- **Numbers:** damage 60 / 85 / 110 / 135 / 160 · wither 5s · cooldown 12 → 9s · mana 60 → 70 · **500 gold**
- **Tags:** AreaOfEffect, Duration
- **Names:** Ashfall / Numbing Frost / Wither / Nerve Shock / Rust Cloud / Stifle
- **Built from:** `BurstSpell`. New: a **wither** status (a healing-received multiplier on `Unit`, read by heals, shields, lifesteal, Cauterize, Nature's type effect).

#### 26. Null Field
*Stop a team from casting.*
Marks a 2.5m circle up to 8m away. After 0.6s, enemies inside take damage and are **silenced** (no spells; attacks and moving still work).
- **Numbers:** damage 40 / 60 / 80 / 100 / 120 · silence 1 / 1.1 / 1.2 / 1.3 / 1.5s · cooldown 16 → 12s · mana 80 · **600 gold**
- **Tags:** AreaOfEffect
- **Names:** Smother / Still Frost / Hushing Spores / Null Field / Dampening Field / Vacuum
- **Built from:** `BurstSpell` + `Silence` (made for Nyx's Ambush). Silence was Nyx's alone in the hero decisions; this proposes opening it up.

#### 27. Hex
*Take one hero out of the fight.*
A projectile that turns the first enemy hero it hits into a **small critter**: it can't attack or cast and moves 30% slower. No damage. Creeps are passed through.
- **Numbers:** hex 1 / 1.1 / 1.2 / 1.3 / 1.5s · cooldown 20 → 16s · mana 90 · 9m, speed 18 · **650 gold**
- **Tags:** Projectile
- **Names:** Salamander Hex / Snowhare Hex / Toad Hex / Moth Hex / Rat Hex / Sparrow Hex (the critter depends on the caster's type)
- **Built from:** `ProjectileSpell`. New: a **polymorph** status (blocks attacks and casts, a slow, and swaps the capsule for a small one).

#### 28. Leash
*Stay close or be stunned.*
A projectile; the first enemy hero hit takes damage and is **tethered** to you for 2s. If it is still within 7m of you when the tether ends, it takes the damage again (50%) and is **stunned 1s**. If it gets further away, the tether snaps.
- **Numbers:** damage 50 / 75 / 100 / 125 / 150 · stun 1s · cooldown 14 → 11s · mana 70 · 9m, speed 22 · **550 gold**
- **Tags:** Projectile, Duration
- **Names:** Burning Leash / Frost Leash / Vine Leash / Static Leash / Chain Leash / Wind Leash
- **Built from:** `ProjectileSpell`. Uses the **tether** from Halvard's Live Wire ([heroes](../../heroes/halvard-stormhammer/)).

### Melee

#### 29. Leap Slam
*Bruiser engage from above.*
Leaps to a spot up to 6m away (0.4s in the air) and slams down: everything within 2.5m takes damage and is slowed 30% for 1.5s. Charge goes in a line and stops on a hero; Leap Slam goes over things.
- **Numbers:** damage 80 / 115 / 150 / 185 / 220 · cooldown 12 → 9s · mana 60 → 70 · **500 gold**
- **Tags:** Melee, AreaOfEffect, Movement
- **Names:** Flame Drop / Ice Drop / Root Drop / Thunder Drop / Leap Slam / Sky Drop
- **Built from:** `LeapSpell` (Oren's Blazing Leap, Nyx's Pounce). Numbers only.

#### 30. Whirl
*Spin through a crowd.*
Spins for 1.5s while you keep moving, hitting everything within 2.5m **3 times**. A small, short version of the Whirlwind ultimate.
- **Numbers:** 35 / 48 / 61 / 74 / 87 per hit (105 → 261) · cooldown 9 → 7s · mana 45 → 60 · **450 gold**
- **Tags:** Melee, AreaOfEffect, Duration
- **Names:** Blaze Spin / Frost Spin / Thorn Spin / Static Spin / Whirl / Gale Spin
- **Built from:** `AuraSpell` (as Whirlwind). Numbers only.

#### 31. Latch
*Pull yourself in.*
Throws a line 8m; the first enemy hit (hero or creep) **pulls you to it**. It takes damage, and a hero is stunned 0.5s. Hook brings them to you; Latch brings you to them.
- **Numbers:** damage 60 / 85 / 110 / 135 / 160 · cooldown 14 → 11s · mana 60 · speed 26 · **500 gold**
- **Tags:** Projectile, Melee, Movement
- **Names:** Flare Latch / Ice Latch / Vine Latch / Arc Latch / Latch / Wind Latch
- **Built from:** `ProjectileSpell` + `Leap` (forced movement on the caster instead of the target).

#### 32. Reap
*Finisher that keeps going.*
A strike in a 3m, 90° cone. If it **kills an enemy hero**, its cooldown **resets**; killing a creep gives back 30%.
- **Numbers:** damage 90 / 125 / 160 / 195 / 230 · cooldown 10 → 7s · mana 50 → 65 · **550 gold**
- **Tags:** Melee, AreaOfEffect
- **Names:** Ember Reap / Frost Reap / Harvest / Storm Reap / Reap / Wind Reap
- **Built from:** `MeleeSpell` + cooldown refund. New: a **reset on kill** (the kill reported back to the spell).

#### 33. Spiked Guard
*Make attacking you hurt.*
For 4s you take **15% less damage**, and every enemy attack on you deals type damage **back** to the attacker (attacks only, not spells).
- **Numbers:** 20 / 28 / 36 / 44 / 52 back per attack · cooldown 16 → 12s · mana 60 · **450 gold**
- **Tags:** Duration
- **Names:** Ember Armor / Rime Armor / Thorn Armor / Static Armor / Spiked Guard / Gale Guard
- **Built from:** `BuffSpell` (damage reduction). Uses **thorns** from Fen's Thornhide ([heroes](../../heroes/fen-wildheart/)).

#### 34. Dread
*Make them run.*
A roar: enemies within 3.5m take small damage and **flee** from you (they run straight away and can't attack or cast).
- **Numbers:** damage 40 / 60 / 80 / 100 / 120 · fear 1 / 1.1 / 1.2 / 1.3 / 1.5s · cooldown 18 → 14s · mana 80 · **600 gold**
- **Tags:** Melee, AreaOfEffect
- **Names:** Dread Flame / Chilling Dread / Panic Spores / Shock Dread / Dread / Terror Gale
- **Built from:** `TauntSpell`'s shape. New: a **fear** status (like Taunt, it takes over orders and bot decisions, but moves away).

### Any range

#### 35. Blink
*Pure mobility.*
Teleports you up to 6m toward where you aim, instantly. Over walls too, as long as the spot is walkable.
- **Numbers:** cooldown 16 → 12s · mana 50 · **500 gold**
- **Tags:** Movement
- **Names:** Flame Blink / Ice Blink / Leaf Blink / Arc Blink / Blink / Wind Blink
- **Built from:** `Leap` (zero-time) and a NavMesh check. Small.

#### 36. Purify
*Break free.*
Removes every stun, root, slow, taunt, silence, Chill, fear, hex, blind and damage over time from **you**, then you're **Unstoppable** for 1s and 20% faster for 1.5s. Usable while stunned, hexed or feared.
- **Numbers:** cooldown 24 → 16s · mana 50 · **500 gold**
- **Tags:** Movement
- **Names:** Cleansing Fire / Clear Ice / Purify / Discharge / Shake Off / Clear Wind
- **Built from:** **cleanse** (Calla's Purifying Bloom) and **Unstoppable** (Dagna) ([heroes](../../heroes/ten-new-heroes/)). New: a spell that can be cast while crowd-controlled.

#### 37. Lifeline
*Heal over time that's strongest when it's needed.*
An allied hero within 8m (or you) heals over 4s. Each second, the heal is **doubled** if they are below 40% health.
- **Numbers:** 100 / 140 / 180 / 220 / 260 over 4s (up to double) · cooldown 12 → 9s · mana 60 → 80 · **450 gold**
- **Tags:** Ally, Duration
- **Names:** Kindle / Soothing Frost / Regrowth / Vital Spark / Field Dressing / Breath of Life
- **Built from:** `HealSpell` targeting. New: a **heal over time** status.

#### 38. Soul Link
*Take hits for an ally.*
Links you to an allied hero within 8m for 4s (it breaks past 10m). **30% of the damage they take** goes to you instead. When it ends, you both heal for a small amount.
- **Numbers:** heal at the end 40 / 60 / 80 / 100 / 120 · cooldown 18 → 14s · mana 70 · **500 gold**
- **Tags:** Ally, Duration
- **Names:** Flame Pact / Frost Pact / Root Pact / Arc Link / Iron Pact / Wind Pact
- **Built from:** **damage sharing** from Torvald's Bulwark and the tether line ([heroes](../../heroes/torvald-bulwark/)).

#### 39. Sentry
*See what's coming.*
Places a small ward up to 6m away. It gives your team **sight** in a 7m circle and **reveals stealth and traps** within 4m. Enemies see it when it's in their sight and can kill it with 2 attacks. Up to 2 at once.
- **Numbers:** lasts 60 / 70 / 80 / 90 / 100s · cooldown 30 → 20s · mana 25 · **300 gold**
- **Tags:** Duration
- **Names:** Watchfire / Ice Eye / Watchful Sapling / Static Sensor / Sentry / Wind Chime
- **Built from:** `Vision` / `FogOfWar` (a sight source that isn't a unit's body). New: a **ward** object with health.

#### 40. Blinding Flash
*Stop the auto-attackers.*
A flash in a 3m circle up to 7m away: enemies take damage and are **blinded**: their attacks **miss** (spells still hit).
- **Numbers:** damage 40 / 60 / 80 / 100 / 120 · blind 2 / 2.25 / 2.5 / 2.75 / 3s · cooldown 14 → 10s · mana 60 · **500 gold**
- **Tags:** AreaOfEffect, Duration
- **Names:** Blinding Flare / Snow Blind / Pollen Cloud / Arc Flash / Sand Toss / Dust Devil
- **Built from:** `BurstSpell`. New: a **blind** status (`Attacker` checks it; a miss shows "miss").

## How they meet the heroes

- **Healing:** Wither cuts Maela, Calla, Oren's Cauterize, Drain Strike, Bloodthirst and Nature's type effect in half for 5s.
- **Auto-attack heroes** (Kael, Sable, Oren, Nyx, Empower builds) are hit hard by Blinding Flash; Spiked Guard punishes them too.
- **Stealth and traps:** Sentry shows Vanish, Nyx's Ambush and Ottar's traps; standing in a Sentry's sight is "being seen", so it also stops Nyx's Ambush from getting ready.
- **Walls:** Blink and Leap Slam cross Mirela's walls; Latch pulls you over one if the target is on the other side.
- **Crowd control:** Purify answers everything, including the new hex, fear and blind, and Halvard's tether. Dagna's Unstoppable blocks hex and fear too, but not blind: it doesn't stop her moving, so her attacks still miss.

## Reserve ideas

Spells that didn't make the 20 but could swap in:
- **Rampart:** a short wall (as Mirela's, smaller). Kept back so Mirela stays the wall hero.
- **Rune Trap:** a hidden trap that explodes (as Ottar's). Kept back for Ottar.
- **Transpose:** swap places with a hero (as Wren's). Kept back for Wren.
- **Mirror Image:** a decoy copy of you runs forward while you turn invisible for 1s (needs fake units that bots and clients treat as real).
- **Undying:** for 2s you can't drop below 1 health (a self version of Maela's Second Bloom).
- **Meditate:** channel 2s to restore 25% of your mana.

## Building blocks

What the 20 need that the game doesn't have yet. Some come from the [ten new heroes](../../heroes/ten-new-heroes/), so those spells wait for the heroes' pieces.

| New piece | Used by | From |
|---|---|---|
| Homing projectile | Seeker | new |
| Returning projectile | Glaive | new |
| Aimed channel (aim read every shot) | Barrage | new, on `Channel` |
| Hold to charge | Surge | Sable (game#104) |
| Wither (healing received) | Wither | new |
| Silence for everyone | Null Field | Nyx (exists) |
| Polymorph | Hex | new |
| Tether | Leash, Soul Link | Halvard (game#104) |
| Caster pulled to target | Latch | new, on `Leap` |
| Reset on kill | Reap | new, on cooldown refunds |
| Thorns | Spiked Guard | Fen (game#104) |
| Fear | Dread | new, like `Taunt` |
| Blink to a point | Blink | `Leap`, small |
| Cleanse + Unstoppable, castable while crowd-controlled | Purify | Calla, Dagna (game#104) |
| Heal over time | Lifeline | new |
| Damage sharing with one ally | Soul Link | Torvald's Bulwark (exists) |
| Ward object with sight | Sentry | new, on `Vision` |
| Blind (attacks miss) | Blinding Flash | new |

**Crowd control list:** hex, fear and blind are three new crowd-control statuses. Cleanse (Calla, Purify), Unstoppable (Dagna) and Still Mind (Wren) must all know about them, so they belong in the one shared list the hero proposal suggests.

**For the mods** (the next part of this round): Barrage and Surge suggest a `Channel` tag (for "charge faster" or "channel while moving" mods), and Wither is the base for an anti-heal mod.

The [spell prediction writing rules](../../game-performance/spell-prediction/README.md#rules-for-writing-spells) apply to every new spell: outcomes only in `Execute`, the shape from client-known state, no `Random` in gameplay. Seeker and Glaive follow moving targets, so their paths must be simulated on the server only.

## Open questions

1. **Silence for everyone:** the heroes decision kept silence for Nyx alone "for now". Is Null Field the right time to open it up?
2. **Hex, fear and blind on creeps and monsters:** the proposal says heroes only for Hex; Dread and Blinding Flash hit everything. Is that right?
3. **Wither strength:** 50% less healing for 5s, from one spell. Too much against a healer team?
4. **Blink over walls:** yes over Mirela's walls and map walls if the spot is walkable? Breach's cracked walls?
5. **Sentry limit:** 2 per hero, or 2 per team?
6. **Prices:** everything costs 1 gold while testing; are the listed prices the right spread later (300-650)?

## Suggested order

1. **Mostly existing blocks:** Leap Slam, Whirl, Blink, Glaive, Barrage, Reap.
2. **New statuses:** Wither, Null Field, Hex, Dread, Blinding Flash, Lifeline.
3. **New objects and targeting:** Seeker, Latch, Sentry.
4. **After the ten heroes' pieces exist** ([game#104](https://github.com/you-are-not-prepared/moba-arpg-game/issues/104)): Surge, Leash, Spiked Guard, Purify, Soul Link.

Each step: the spells, bot use (`BotBrain`), tooltips, the looks per type, a test offline and on the game server, and the [logic diagrams](https://github.com/you-are-not-prepared/moba-arpg-game/tree/dev/docs/logic) for spells.

## What it touches in the game

- **`Editor/GameBuilder.ShopSpells.cs`:** the 20 definitions and the shop order (ranged, melee, any).
- **Spell types** (`Scripts/Abilities/`): homing and returning projectiles, aimed channels, caster pull, reset on kill, ward placement.
- **Statuses** (`Scripts/Statuses/`): wither, polymorph, fear, blind, heal over time; silence opened up.
- **`Unit` / `Attacker`:** healing-received multiplier, misses.
- **Game server:** the new statuses, the hex look, wards (seen per team) reaching clients.
- **`BotBrain`:** when to cast each spell (Purify when stunned, Wither on a healed target, Sentry at objectives, Dread when dived).
- **Mods:** check every existing mod against the new spells (Volley on Barrage, Pierce on Glaive, Echo on Wither); new tags.
- **Tooltips, shop, Codex, match history, backoffice:** the new spells and their names per type.
