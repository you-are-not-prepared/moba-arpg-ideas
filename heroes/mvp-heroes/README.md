# MVP heroes (10)

**Status:** agreed 2026-12-12 (see [Decided](#decided-2026-12-12)) for [moba-arpg-game#47](https://github.com/you-are-not-prepared/moba-arpg-game/issues/47) "10 complete heroes" in the Version 1.0 - MVP milestone. Numbers are first versions to tune in playtests.

## Decided (2026-12-12)

- **Finish the ten heroes the game has** (Kael, Vesh, Brann, Torvald, Nyx, Thessa, Oren, Ilsa, Maela, Corvin) instead of replacing them.
- **Capsules stay** for the bodies for now. The work goes into the kits, the spell effects and the numbers.
- **5 melee, 5 ranged** (today 3 and 7), so **Thessa and Ilsa become melee**.
- **One new mechanic per hero**, something the game doesn't have yet; the rest of the kit reuses what exists.
- **The lineup below as written:** Torvald damage sharing, Ilsa Chill → Freeze, Oren healing from burns, Nyx silence from Ambush, Thessa spell charges, Kael marks and reveal, Vesh echoes, Corvin orbiting orbs, Brann a turret, Maela death prevention.
- **Base types stay** as they are (Physical ×3).
- **Silence is Nyx's alone** for now; shop spells or mods can get it later.
- **Towers shoot Brann's turret,** like a creep.

## Summary

game#47 says a hero is complete when it has a clear identity and role, final stats and resistances, a passive, a signature spell (Q), three ultimates to choose from at level 6, an ascension tree, and working visuals and effects offline and on the game server. The ten heroes have all of that on paper, but most of it is a first version: five passives are plain stat bonuses, three heroes are close copies of each other's role, and the talents are flat numbers.

**The proposal:**
- Every hero gets **a role of its own** in a 3v3 team: two tanks, a bruiser, an assassin, a skirmisher, a marksman, two mages, an artillery caster and a support.
- Every hero gets **one new mechanic** that defines how it plays (a mark, an echo, a turret, damage sharing, an ambush with silence, spell charges, burn healing, chill that freezes, death prevention, orbiting orbs).
- **Thessa and Ilsa move to melee** with new signatures, and the two new type/range pairs get **two new shared ultimates** (Air melee, Frost melee).
- **Final numbers**: base stats in two clear bands (melee, ranged) and resistances that follow one pattern.
- **Ascension talents** that upgrade the new mechanic, not only flat stats.
- **Effects** for every new mechanic, readable on capsules: marks over heads, chill rings, tethers, orbs, charge pips on the HUD.

## How it works today

Code links point at the game repo's `dev` branch as of 2026-12-12.

- **Heroes** are built by `Heroes()` in [`Editor/GameBuilder.cs`](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/Assets/_Project/Editor/GameBuilder.cs); kits in `GameBuilder.Kits.cs`, talents in `GameBuilder.Ascension.cs`.
- **Kit rules** ([hero kit rework](../../game-mechanics/hero-kit-rework/)): a passive, a signature spell in Q, three ultimates at level 6 (two unique, one shared by base type and melee/ranged), and ascensions at 6/11/16 where every talent upgrades the ultimate and the passive.
- **Today's ten:**

| Hero | Melee/ranged | Base type | Passive today | Signature | Ultimates |
|---|---|---|---|---|---|
| Kael, Ranger | ranged | Physical | +1 projectile on projectile spells | Piercing Shot | Skybreaker Arrow · Hawk Eye · Arrow Storm |
| Vesh, Chronomancer | ranged | Lightning | 20% shorter cooldowns | Chrono Bolt | Rewind · Time Stop · Thunderstrike |
| Brann, Artificer | ranged | Fire | Items give 10% more stats | Blast Charge | Overcharged Sockets · Bombardment · Meteor |
| Torvald, Bulwark | melee | Physical | +50 health per level, 15% slower | Shield Bash | Aegis Wall · Unbreakable · Whirlwind |
| Nyx, Stalker | melee | Physical | +15% damage to isolated targets | Pounce | Bloodrush · Shadow Execute · Whirlwind |
| Thessa, Windrunner | ranged | Air | Tailwind: speed after each cast | Gale Shot | Eye of the Storm · Gale Force · Cyclone |
| Oren, Ember Duelist | melee | Fire | Kindled Blade: Heat, then a burst | Searing Strike | Blazing Leap · Phoenix Form · Inferno |
| Ilsa, Frostwarden | ranged | Frost | Spell hits slow; slowed take +10% | Ice Lance | Glacial Prison · Avalanche · Blizzard |
| Maela, Grovekeeper | ranged | Nature | Spell hits heal the nearest ally | Mending Seed | Sanctuary · Wild Growth · Overgrowth |
| Corvin, Stormcaller | ranged | Lightning | Every 4th spell chains | Arc Bolt | Thunderhead · Chain Storm · Thunderstrike |

- **What the game can already do** (and the new heroes reuse): stun, slow, root, taunt, weaken, burn, shields, stealth, parry, channels, leaps, dashes, ground zones, auras, heals, chain hits, timed buffs, cooldown resets, extra sockets.
- **What it can't do yet** (the new mechanics below): marks, delayed echoes, summons, damage sharing, silence, spell charges, healing from burns, stacking chill, death prevention, orbiting projectiles.

## The roster

| Hero | Role | Melee/ranged | Base type | New mechanic | Passive | Signature (Q) | Ultimates (level 6) |
|---|---|---|---|---|---|---|---|
| **Torvald**, Bulwark | Tank: protector | melee | Physical | **Damage sharing** | Bulwark | Shield Bash | Aegis Wall · Unbreakable · Whirlwind |
| **Ilsa**, Frostwarden | Tank: control | **melee** (was ranged) | Frost | **Chill → Freeze** | Permafrost | **Frozen Strike** (new) | Glacial Prison · Avalanche · **Frost Nova** (new shared) |
| **Oren**, Ember Duelist | Bruiser | melee | Fire | **Healing from burns** | Kindled Blade + Cauterize | Searing Strike | Blazing Leap · Phoenix Form · Inferno |
| **Nyx**, Stalker | Assassin | melee | Physical | **Silence** | Ambush | Pounce | Bloodrush · Shadow Execute · Whirlwind |
| **Thessa**, Windrunner | Skirmisher | **melee** (was ranged) | Air | **Spell charges** | Tailwind | **Gale Step** (new) | Eye of the Storm · Gale Force · **Tempest** (new shared) |
| **Kael**, Ranger | Marksman | ranged | Physical | **Marks and reveal** | Hunter's Mark | Piercing Shot | Skybreaker Arrow · Hawk Eye · Arrow Storm |
| **Vesh**, Chronomancer | Mage: control | ranged | Lightning | **Echoes** | Echo | Chrono Bolt | Rewind · Time Stop · Thunderstrike |
| **Corvin**, Stormcaller | Mage: sustained damage | ranged | Lightning | **Orbiting orbs** | Static Charge | **Storm Orbs** (new) | Thunderhead · Chain Storm · Thunderstrike |
| **Brann**, Artificer | Artillery | ranged | Fire | **Summons (turrets)** | Masterwork Gear | **Deploy Turret** (new) | Overcharged Sockets · Bombardment · Meteor |
| **Maela**, Grovekeeper | Support | ranged | Nature | **Death prevention** | Verdant Bond | Mending Seed | Sanctuary · **Second Bloom** (new) · Overgrowth |

**A team of three** can now be built round a plan: a frontline (Torvald, Ilsa), a fighter (Oren, Nyx, Thessa), and damage or support from range (Kael, Vesh, Corvin, Brann, Maela).

## Base stats and resistances

Two bands, so melee and ranged read differently and no hero is a copy of another. Each hero sits where its role puts it.

| Hero | Health | Damage | Range | Attacks/s | Speed | Mana |
|---|---|---|---|---|---|---|
| Torvald | 740 | 30 | 1 | 0.95 | 6.3 | 300 |
| Ilsa | 700 | 30 | 1 | 1.0 | 6.4 | 320 |
| Oren | 670 | 35 | 1 | 1.15 | 6.6 | 300 |
| Nyx | 590 | 36 | 1 | 1.2 | 6.8 | 300 |
| Thessa | 610 | 32 | 1 | 1.25 | 6.8 | 320 |
| Kael | 560 | 34 | 6.5 | 1.25 | 6.6 | 300 |
| Vesh | 570 | 27 | 5.5 | 1.1 | 6.5 | 400 |
| Corvin | 550 | 27 | 6 | 1.1 | 6.5 | 380 |
| Brann | 600 | 30 | 5.5 | 1.1 | 6.4 | 320 |
| Maela | 580 | 25 | 5.5 | 1.0 | 6.5 | 420 |

- **Resistances** keep today's pattern: **+25** on the base type, a small plus on one or two others, minuses on the types the base type is weak to. Today's values stay, except Torvald, who loses Iron Hide (his health moves into the base stat) and Ilsa, who gets +5 Physical as a melee tank.
- **Base types:** Physical ×3 (Kael, Torvald, Nyx), Fire ×2, Lightning ×2, Air, Frost, Nature (kept, decided).

## The heroes

Every passive, signature and ultimate below gets its numbers in the build, set from today's spells of the same kind; the effects listed are what a player sees on a capsule.

### Torvald, Bulwark: tank, protector
- **Passive: Bulwark** (new mechanic: **damage sharing**). Allied heroes within 5m of him take **15% less damage**; Torvald takes that 15% instead (reduced by his own resistances). Replaces Iron Hide.
- **Signature:** Shield Bash (as now: a cone that stuns 0.75s).
- **Ultimates:** Aegis Wall (blocks projectiles) · Unbreakable (40–60% less damage taken; with Bulwark he becomes the team's shield) · Whirlwind (shared).
- **Talents:** a bigger share and range for Bulwark; ultimate upgrades as today.
- **Effects:** a faint gold ring of 5m round him, and a thin gold tether to each ally he's covering.

### Ilsa, Frostwarden: tank, control (now melee)
- **Passive: Permafrost** (new mechanic: **chill that freezes**). Her attacks and spell hits add **Chill** (each stack slows 6% for 3s). At **5 Chill** the target **freezes** for 1s (a stun), then can't be chilled for 4s. Replaces Chilling Touch.
- **Signature: Frozen Strike** (new, replaces Ice Lance): a short cone in front of her that adds 2 Chill and deals Frost damage.
- **Ultimates:** Glacial Prison (freezes an area after a delay) · Avalanche (a wide wave that stuns) · **Frost Nova** (new shared, Frost melee): a burst all round her that adds 3 Chill and slows.
- **Talents:** fewer stacks to freeze, a longer freeze, more health; ultimate upgrades as today.
- **Effects:** frost pips under a chilled enemy (one per stack), an ice shell on a frozen one.

### Oren, Ember Duelist: bruiser
- **Passive: Kindled Blade + Cauterize** (new mechanic: **healing from burns**). Heat and the burst stay as now; the burns he deals **heal him for 50%** of their damage.
- **Signature:** Searing Strike (as now: a burning cone that adds 2 Heat).
- **Ultimates:** Blazing Leap · Phoenix Form (attack speed, 2 Heat per attack) · Inferno (shared).
- **Talents:** more healing from burns, more Heat; ultimate upgrades as today.
- **Effects:** small orange sparks flying from a burning enemy to Oren while he heals.

### Nyx, Stalker: assassin
- **Passive: Ambush** (new mechanic: **silence**). When no enemy hero has seen her for **2s** (fog, brush, stealth), her next attack or Pounce deals **35% more** and **silences** the target for **1s** (no spells; attacks and moving still work). Replaces Lone Prey.
- **Signature:** Pounce (as now: a short leap that hits where she lands).
- **Ultimates:** Bloodrush (speed, refreshed on kills) · Shadow Execute (dash, +15% of missing health) · Whirlwind (shared).
- **Talents:** a shorter wait, a longer silence, more ambush damage; ultimate upgrades as today.
- **Effects:** her capsule's colour dims while Ambush is ready; a silenced enemy shows a crossed-out spell mark over its health bar.

### Thessa, Windrunner: skirmisher (now melee)
- **Passive:** Tailwind (as now: each cast, +25% speed for 2s).
- **Signature: Gale Step** (new, replaces Gale Shot; new mechanic: **spell charges**). A dash through enemies that hits everything she passes. It holds **2 charges**, each recharging on its own (8s).
- **Ultimates:** Eye of the Storm (free, faster spells; with charges, Gale Step recharges twice as fast) · Gale Force (a wide slowing wave) · **Tempest** (new shared, Air melee): winds round her for 4s that hit nearby enemies and slow them 30%.
- **Talents:** a third charge, faster recharge, more Tailwind; ultimate upgrades as today.
- **Effects:** charge pips on her Q slot and over her health bar; a pale wind trail on each dash.

### Kael, Ranger: marksman
- **Passive: Hunter's Mark** (new mechanic: **marks and reveal**). Every 3rd attack and every spell hit on a hero **marks** it for 4s: marked heroes are **seen by Kael's team through fog and brush**, and take **12% more** from Kael. Replaces Split Shot (the extra projectile moves into a talent).
- **Signature:** Piercing Shot (as now; marks every hero it passes).
- **Ultimates:** Skybreaker Arrow (also stuns 0.5s longer on a marked target) · Hawk Eye (+range, +attack speed) · Arrow Storm (shared).
- **Talents:** longer marks, more damage on marked targets, +1 projectile; ultimate upgrades as today.
- **Effects:** a green target mark floating over a marked hero, shown to Kael's team only.

### Vesh, Chronomancer: mage, control
- **Passive: Echo** (new mechanic: **delayed echoes**). **1.5s** after one of his spells hits, an echo repeats **30%** of the damage at the same spot (its slows and stuns don't repeat). Replaces Quickened Mind (the cooldown bonus moves into a talent).
- **Signature:** Chrono Bolt (as now: a hit shortens his other cooldowns by 1.5s).
- **Ultimates:** Rewind (resets Q/W/E) · Time Stop (freezes an area) · Thunderstrike (shared).
- **Talents:** stronger and sooner echoes, cooldowns; ultimate upgrades as today.
- **Effects:** a faint violet copy of the spell's hit effect when the echo lands, with a short clock-hand sweep.

### Corvin, Stormcaller: mage, sustained damage
- **Passive:** Static Charge (as now: every 4th spell chains).
- **Signature: Storm Orbs** (new, replaces Arc Bolt; new mechanic: **orbiting projectiles**). Three orbs circle him for 4s; each hits the first enemy it touches, then is gone. Counts as one cast for Static Charge.
- **Ultimates:** Thunderhead (storm cloud) · Chain Storm (chains 5 times) · Thunderstrike (shared).
- **Talents:** a 4th orb, longer orbs, sooner charges; ultimate upgrades as today.
- **Effects:** small bright orbs with a short trail circling at chest height.

### Brann, Artificer: artillery
- **Passive:** Masterwork Gear (as now: items give 10% more stats).
- **Signature: Deploy Turret** (new, replaces Blast Charge; new mechanic: **summons**). Places a turret at a point within 6m for **8s**: it shoots the nearest enemy within 6m (creeps and heroes, not towers) for Fire damage. One turret at a time; enemies and towers can attack it (it has its own health).
- **Ultimates:** Overcharged Sockets (a 4th mod socket) · Bombardment (3 blasts in a line) · Meteor (shared).
- **Talents:** longer-lived turrets, a second turret, turret damage; ultimate upgrades as today.
- **Effects:** a small orange capsule-and-barrel turret, with Brann's spell look on its shots.

### Maela, Grovekeeper: support
- **Passive:** Verdant Bond (as now: spell hits heal the nearest ally).
- **Signature:** Mending Seed (as now: heals an allied hero).
- **Ultimates:** Sanctuary (a healing grove) · **Second Bloom** (new, replaces Wild Growth; new mechanic: **death prevention**): an allied hero within 8m is blessed for 5s; if they would die in that time, they stay at 1 health and heal 30% instead · Overgrowth (shared).
- **Talents:** stronger heals, longer blessing; ultimate upgrades as today.
- **Effects:** a ring of petals round a blessed ally; a burst of leaves when it saves them.

## New shared ultimates

Two new type/range pairs, each with a shared ultimate (they take the hero's look):

| Air, melee | Frost, melee |
|---|---|
| **Tempest:** winds round the hero for 4s, hit nearby enemies and slow them 30% | **Frost Nova:** a burst all round the hero that adds 3 Chill (from any hero: a plain 35% slow) |

Cyclone (Air ranged) and Blizzard (Frost ranged) stay in the game for a future ranged hero of those types.

## Assumed for now

- **Bots** play every new mechanic (they already pick heroes at random): Bulwark, Ambush, marks, echoes and Cauterize need nothing from them; Gale Step's charges, Storm Orbs, Deploy Turret and Second Bloom get a case in `BotBrain`.
- **Game server:** each new mechanic runs on the server; clients get what they need to show it (marks, Chill stacks, silence, charges, turrets, orbs, the blessing).
- **Talents** keep the generated names ("Empowered X") unless a talent needs its own.
- **Match history** keeps the hero ids; old matches show the heroes as they were.

## Open questions

1. **Numbers:** the stats table and the mechanics' numbers are first versions; playtests set them.

## Suggested order

1. **The two conversions,** Ilsa and Thessa (melee, new signatures, new shared ultimates, Chill and charges).
2. **The passives that replace stat bonuses:** Torvald, Nyx, Kael, Vesh.
3. **The new signatures and ultimates:** Corvin's orbs, Brann's turret, Maela's Second Bloom, then Oren's Cauterize.
4. **Talents** for all ten, then **numbers** across the roster.
5. **Playtest** all ten, offline and on the game server, bots included.

Each step ships as its own PR into `dev`.

## What it touches in the game

- `Editor/GameBuilder.cs`, `GameBuilder.Kits.cs`, `GameBuilder.Ascension.cs`: stats, passives, the four new signatures, Second Bloom, the two new shared ultimates, talents.
- `Scripts/Heroes/`: a component per new passive (Bulwark, Permafrost, Cauterize, Ambush, Hunter's Mark, Echo), and statuses for Chill, Silence and the blessing in `Scripts/Statuses/`.
- `Scripts/Abilities/`: spell charges in `AbilityCaster`, orbiting orbs, the turret summon.
- `Scripts/Net/`: syncing marks, Chill, silence, charges, the blessing, orbs and turrets.
- `Scripts/Bots/BotBrain.cs`, `UI/` (charge pips, marks, silence mark), and the README's Heroes section.
