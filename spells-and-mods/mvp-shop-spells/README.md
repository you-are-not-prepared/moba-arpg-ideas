# MVP shop spells (20)

**Status:** all 20 built and in moba-arpg-game's `dev` (2026-12-11, [moba-arpg-game#65](https://github.com/you-are-not-prepared/moba-arpg-game/pull/65)), waiting for a playtest, for [moba-arpg-game#48](https://github.com/you-are-not-prepared/moba-arpg-game/issues/48) "20 complete spells" in the Version 1.0 - MVP milestone. Names, numbers and effects are first versions to rewrite and tune.

**Decided (2026-12-11), answering the open questions below:**
1. All 20 are adaptive.
2. The placeholders (Projectile, Burst, Cleave, Lunge) are removed.
3. The damage type changes the effect too, for now (subject to change).
4. Taunted heroes can only attack.
5. Stealth: a faint shimmer when an enemy is close.
6. Heals and shields stay flat (no % scaling); a flat increase may come later through items.
7. Prices don't matter yet: everything costs 1 gold for testing.
8. All 20 are built before playtesting.

## Summary

Twenty shop spells for Q/W/E that replace the four placeholders (Projectile, Burst, Cleave, Lunge). Together they cover **every common playstyle**: ranged and melee damage, poke, burst, assassins, damage over time, crowd control, tanks, healing and shields, and utility.

They stay **adaptive**, like today's shop spells: each deals the hero's base damage type and takes the hero's colours, plus a name per type (a Fire hero's *Bolt* is a *Firebolt*). So any hero can buy any spell, and the spell still looks like it belongs to them.

**Rough split:** 8 ranged, 7 melee, 5 that work at any range (heals, shields, buffs, stealth). About half reuse building blocks the game already has; the rest need new effects (root, pull, taunt, shield, stealth...), listed under [Building blocks](#building-blocks).

## How it works today

Code links point at the game repo's `dev` branch as of 2026-12-11.

- The shop sells four adaptive spells, built in `GameBuilder.cs` (`Projectile()`, `Burst()`, `Cleave()`, `Lunge()`):

  | Spell | Damage (ranks 1-5) | Cooldown | Mana | Cost |
  |---|---|---|---|---|
  | Projectile | 60 → 160 | 1.5 → 1s | 30 → 38 | 450 |
  | Burst | 80 → 200 | 6 → 4s | 50 → 70 | 500 |
  | Cleave | 70 → 190 | 4 → 3s | 30 → 42 | 400 |
  | Lunge | 60 → 160 | 8 → 6s | 40 → 56 | 450 |

- Spells have 5 ranks and scale only with rank (no spell power stat; items give attack damage only).
- Heroes have 540-720 health and 300-420 mana at level 1.
- Effects that exist: damage, **stun**, **slow**, **burn** (fire damage over time), ground zones, leaps, chain hits, timed buffs (attack speed, move speed, range, damage reduction), self auras, heals, cooldown refunds, execute (% of missing health).
- Mods check the spell's tags: `Projectile`, `AreaOfEffect`, `Melee`.

The numbers below are pitched against these: a cheap spammable spell does about Projectile's damage, a big cooldown spell about Burst's or more, and crowd control costs damage.

## Coverage

| # | Spell | Range | Damage | Assassin | Over time | Control | Tank | Heal / shield | Utility |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [Bolt](#1-bolt) | ranged | ● | | | | | | |
| 2 | [Lance](#2-lance) | ranged | ● | ● | | | | | |
| 3 | [Eruption](#3-eruption) | ranged | ● | | | stun, slow | | | |
| 4 | [Blight](#4-blight) | ranged | | | ● | | | | |
| 5 | [Miasma](#5-miasma) | ranged | | | ● | slow | | | zone |
| 6 | [Snare](#6-snare) | ranged | | | | root | | | |
| 7 | [Vortex](#7-vortex) | ranged | | | | pull | | | |
| 8 | [Hook](#8-hook) | ranged | | ● | | pull | ● | | |
| 9 | [Rend](#9-rend) | melee | ● | | ● | | | | |
| 10 | [Sunder](#10-sunder) | melee | ● | | | stun, weaken | | | |
| 11 | [Charge](#11-charge) | melee | | | | stun | ● | | engage |
| 12 | [Challenge](#12-challenge) | melee | | | | taunt | ● | | |
| 13 | [Shadowstep](#13-shadowstep) | melee | ● | ● | | | | | mobility |
| 14 | [Riposte](#14-riposte) | melee | ● | | | stun | ● | | |
| 15 | [Drain Strike](#15-drain-strike) | melee | ● | | | | | self-heal | |
| 16 | [Mending Wave](#16-mending-wave) | any | ● | | | | | heal | |
| 17 | [Ward](#17-ward) | any | | | | | ● | shield | |
| 18 | [Rally](#18-rally) | any | | | | | | | team speed |
| 19 | [Empower](#19-empower) | any | ● | | | | | | attack build |
| 20 | [Vanish](#20-vanish) | any | | ● | | slow | | | stealth |

**Example builds** (Q is the signature spell):
- **Ranged mage:** Eruption + Miasma, or Blight + Vortex.
- **Sniper / ranged assassin:** Lance + Snare, or Lance + Vanish.
- **Melee assassin:** Shadowstep + Rend, or Vanish + Drain Strike.
- **Tank / engage:** Charge + Challenge, or Hook + Ward.
- **Bruiser / duelist:** Sunder + Drain Strike, or Riposte + Rend.
- **Support:** Mending Wave + Ward, or Rally + Snare.
- **Attack-based hero** (Kael, Oren, Nyx): Empower + anything.

## The spells

Each spell lists its shape, what it does, its numbers by rank (1 → 5), its tags (for mods) and its name per damage type (Fire / Frost / Nature / Lightning / Physical / Air). "Type damage" means the hero's base damage type.

### Ranged

#### 1. Bolt
*Poke. The plain, cheap ranged spell that mods build on.*
A fast, narrow projectile that hits the first enemy in its path. No explosion, so it hits harder than today's Projectile.
- **Numbers:** damage 70 / 100 / 130 / 160 / 190 · cooldown 3 → 2s · mana 25 → 33 · 13m, speed 24 · **400 gold**
- **Tags:** Projectile
- **Names:** Firebolt / Frostbolt / Thorn Dart / Spark / Arrow / Wind Dart
- **Built from:** `ProjectileSpell` (Projectile with `explosionRadius = 0`).

#### 2. Lance
*Sniper. Long range, rewards landing it from far away.*
A 0.35s wind-up (you stand still), then a very fast piercing line. Deals more damage the further it has travelled: up to **+40%** at full range.
- **Numbers:** damage 90 / 130 / 170 / 210 / 250 (up to 126 → 350 at max range) · cooldown 10 → 8s · mana 60 → 80 · 18m, speed 40 · **550 gold**
- **Tags:** Projectile
- **Names:** Solar Lance / Glacial Spear / Briar Spear / Lightning Lance / Ballista Bolt / Piercing Gale
- **Built from:** `ProjectileSpell` with `pierce`. New: a cast wind-up and damage by distance.

#### 3. Eruption
*Area burst with a bullseye.*
Marks a 3m circle up to 10m away. After 0.8s it erupts: everything inside takes damage and is slowed 30% for 1.5s. Enemies in the **inner 1.2m are stunned for 1s** instead.
- **Numbers:** damage 90 / 125 / 160 / 195 / 230 · cooldown 9 → 7s · mana 60 → 80 · **500 gold**
- **Tags:** AreaOfEffect
- **Names:** Eruption / Ice Burst / Root Burst / Thunderclap / Boulder Drop / Downdraft
- **Built from:** `BurstSpell` (already stuns and slows). New: a second, inner radius.

#### 4. Blight
*Damage over time that spreads.*
A projectile that curses the first enemy hit: a small hit, then heavy damage over 5s. If the target dies while cursed, the curse jumps to the nearest enemy within 5m with its remaining time. Casting again refreshes it.
- **Numbers:** 20 on hit + 120 / 165 / 210 / 255 / 300 over 5s · cooldown 7 → 5s · mana 45 → 65 · 12m · **450 gold**
- **Tags:** Projectile, Duration
- **Names:** Immolate / Frostbite / Venom / Overload / Barbed Shot / Suffocate
- **Built from:** `ProjectileSpell` + `Burning`. New: a damage-over-time status that takes any type (today's burn is Fire only) and jumps on death.

#### 5. Miasma
*Zone control over time.*
Covers a 3m circle up to 9m away for 4s. Enemies inside take damage every second and are slowed 20%.
- **Numbers:** 30 / 40 / 50 / 60 / 70 per second (120 → 280 if they stay) · cooldown 12 → 10s · mana 70 → 90 · **500 gold**
- **Tags:** AreaOfEffect, Duration
- **Names:** Scorched Earth / Hoarfrost / Miasma / Static Field / Caltrops / Dust Storm
- **Built from:** `ZoneSpell` (`enemyDamagePerSecond`, `enemySlow`), numbers only.

#### 6. Snare
*Single-target lockdown.*
A slower projectile that **roots** the first enemy hit: they can't move, but can still attack and cast.
- **Numbers:** damage 50 / 75 / 100 / 125 / 150 · root 1.2 / 1.3 / 1.4 / 1.5 / 1.6s · cooldown 13 → 10s · mana 70 · 12m, speed 16 · **550 gold**
- **Tags:** Projectile
- **Names:** Cinder Chain / Frost Shackle / Entangle / Static Bind / Bola / Air Shackle
- **Built from:** `ProjectileSpell`. New: a **root** status.

#### 7. Vortex
*Group up the enemy team for your allies.*
Marks a 3.5m circle up to 9m away. After 0.6s every enemy inside is **pulled to the centre**, takes damage and is slowed 40% for 1s. Pairs with Eruption, Miasma and area ultimates.
- **Numbers:** damage 60 / 90 / 120 / 150 / 180 · cooldown 16 → 12s · mana 90 · **600 gold**
- **Tags:** AreaOfEffect
- **Names:** Firewhirl / Maelstrom / Grasping Vines / Magnetize / Gravity Well / Vortex
- **Built from:** `BurstSpell`. New: **forced movement** (pull/push), shared with Hook and Charge.

#### 8. Hook
*Playmaker. Drag one enemy into your team.*
A narrow projectile; the first enemy hit is **pulled to you** and takes damage. Ranged to cast, but best on a melee hero or tank who wants the target close.
- **Numbers:** damage 60 / 85 / 110 / 135 / 160 · cooldown 16 → 12s · mana 80 · 12m, speed 22 · **600 gold**
- **Tags:** Projectile
- **Names:** Ember Chain / Ice Hook / Vine Lash / Arc Tether / Grappling Hook / Downwind
- **Built from:** `ProjectileSpell`. New: forced movement (as Vortex).

### Melee

#### 9. Rend
*Melee damage over time, built by staying on target.*
A quick strike in a 3m, 60° cone. Hit enemies **bleed** over 4s. Bleeds stack up to 3 times on the same target, each with its own timer.
- **Numbers:** 40 / 55 / 70 / 85 / 100 on hit + 60 / 80 / 100 / 120 / 140 per stack over 4s · cooldown 3 → 2s · mana 20 → 30 · **400 gold**
- **Tags:** Melee, AreaOfEffect, Duration
- **Names:** Searing Cut / Rime Cut / Thorn Rake / Shock Slash / Rend / Razor Wind
- **Built from:** `MeleeSpell`. New: the typed damage-over-time status (as Blight), stacking.

#### 10. Sunder
*Bruiser opener: stun and break their defences.*
A 0.4s wind-up, then a slam along a 5m line in front of you (1.5m wide). Enemies hit take damage, are stunned 0.75s and are **weakened**: they take 15% more damage of every type for 4s.
- **Numbers:** damage 100 / 140 / 180 / 220 / 260 · cooldown 11 → 8s · mana 60 → 80 · **550 gold**
- **Tags:** Melee, AreaOfEffect
- **Names:** Magma Slam / Glacier Slam / Earthsplitter / Thunder Slam / Sunder / Sky Hammer
- **Built from:** `MeleeSpell` (stun). New: a line shape and a **weaken** status (a temporary change to `Unit.incomingDamageMultiplier`).

#### 11. Charge
*Tank engage.*
Rush forward up to 8m. You stop at the first enemy hero you hit: they take damage and are stunned 1s. Creeps in the way are pushed aside and take the same damage. You take 30% less damage while charging.
- **Numbers:** damage 70 / 95 / 120 / 145 / 170 · cooldown 16 → 12s · mana 70 · **550 gold**
- **Tags:** Melee, Movement
- **Names:** Blazing Charge / Frost Rush / Stampede / Thunder Rush / Charge / Gale Rush
- **Built from:** `MeleeSpell` lunge. New: a dash that stops on the first hero, and forced movement for the creeps.

#### 12. Challenge
*Tank: make them hit you.*
A roar that **taunts** enemies within 4m: for the duration they can only attack you (no moving away, no spells). You take 30% less damage for 4s.
- **Numbers:** taunt 1.25 / 1.4 / 1.5 / 1.6 / 1.75s · cooldown 18 → 14s · mana 80 · **600 gold**
- **Tags:** Melee, AreaOfEffect, Duration
- **Names:** Ember Roar / Frost Roar / Wild Roar / Thunder Roar / Challenge / Howling Gale
- **Built from:** `BuffSpell` (damage reduction). New: a **taunt** status, which overrides player orders and bot decisions.

#### 13. Shadowstep
*Assassin: appear behind them, finish them.*
Teleport behind an enemy within 7m (click the enemy). Your next attack within 3s deals bonus type damage plus **10% of the target's missing health**.
- **Numbers:** bonus 60 / 90 / 120 / 150 / 180 (+10% missing health) · cooldown 14 → 10s · mana 60 · **550 gold**
- **Tags:** Melee, Movement
- **Names:** Flame Step / Frost Step / Thicket Step / Blink Strike / Shadowstep / Wind Step
- **Built from:** execute from `MeleeSpell` (Nyx's Shadow Execute). New: teleport to a target, and an empowered next attack.

#### 14. Riposte
*Duelist: punish whoever hits you.*
A 1s stance: you **block all damage** and move at half speed. When it ends, if an enemy hero hit you during it, you slash around you (3m): damage plus 25% of what you blocked, and a 1s stun. If nothing hit you, half the cooldown comes back.
- **Numbers:** damage 80 / 120 / 160 / 200 / 240 (+25% of blocked) · cooldown 14 → 10s · mana 50 · **500 gold**
- **Tags:** Melee, AreaOfEffect
- **Names:** Ember Parry / Ice Parry / Bark Parry / Static Parry / Riposte / Wind Parry
- **Built from:** `incomingDamageMultiplier` (set to 0), `MeleeSpell`, cooldown refund. New: counting blocked damage.

#### 15. Drain Strike
*Melee sustain.*
Strike an enemy within 2.5m (click the enemy). You heal for **50% of the damage against heroes**, 25% against creeps.
- **Numbers:** damage 80 / 120 / 160 / 200 / 240 · cooldown 8 → 6s · mana 40 → 60 · **450 gold**
- **Tags:** Melee
- **Names:** Cinder Drain / Frost Siphon / Life Drain / Siphon Strike / Bloodletting / Breath Thief
- **Built from:** `MeleeSpell` + `Unit.Heal`. New: unit targeting for a melee spell (small).

### Any range

#### 16. Mending Wave
*Support: heal allies, hurt enemies, in one line.*
A wide wave (2m) that travels 12m through everything: allied heroes it passes are healed, enemies take damage.
- **Numbers:** heal 60 / 85 / 110 / 135 / 160 · damage 50 / 75 / 100 / 125 / 150 · cooldown 10 → 8s · mana 70 → 90 · **500 gold**
- **Tags:** Projectile, Ally
- **Names:** Phoenix Wave / Tidal Mend / Verdant Wave / Galvanic Wave / Mending Wave / Zephyr
- **Built from:** `ProjectileSpell` (pierce) + `Unit.Heal`. New: a projectile that also hits allies.

#### 17. Ward
*Protect a carry, or yourself.*
Shields an allied hero within 8m (or you) for 3s. When the shield breaks or runs out, it bursts on enemies within 2.5m for 50% of the shield's size.
- **Numbers:** shield 80 / 120 / 160 / 200 / 240 · cooldown 12 → 9s · mana 60 → 80 · **500 gold**
- **Tags:** Ally, Duration
- **Names:** Flame Ward / Ice Barrier / Barkskin / Static Shield / Iron Ward / Wind Ward
- **Built from:** `HealSpell` targeting. New: a **shield** (absorbs damage before health), with a bar on the health bar.

#### 18. Rally
*Team engage or escape.*
You and allied heroes within 7m gain 30% move speed (fading over 2.5s) and attack speed for 4s.
- **Numbers:** attack speed +20 / 25 / 30 / 35 / 40% · cooldown 20 → 16s · mana 80 · **450 gold**
- **Tags:** Ally, Duration
- **Names:** Battle Fervor / Cold Resolve / Wild Call / Overcharge / Rally / Fair Winds
- **Built from:** `BuffSpell` / `Buff`. New: applying the buff to allies around you.

#### 19. Empower
*For heroes who win with auto attacks.*
For 5s your attacks gain +20% attack speed and deal **bonus type damage**, and every 3rd attack also hits enemies within 2m of the target. Gives auto-attack heroes a spell that scales with how much they attack.
- **Numbers:** bonus 20 / 30 / 40 / 50 / 60 per attack · cooldown 14 → 10s · mana 50 · **500 gold**
- **Tags:** Duration
- **Names:** Flaming Edge / Frost Edge / Venom Edge / Charged Edge / Keen Edge / Wind Edge
- **Built from:** `BurningBlades` / `Buff`. The bonus is typed even though the attack itself stays untyped.

#### 20. Vanish
*Ambush and escape.*
Become **invisible** to enemies with +25% move speed. Attacking or casting ends it; the first attack or spell out of stealth deals +30% damage and slows 40% for 1.5s. Enemy towers within 7m reveal you.
- **Numbers:** stealth 3 / 3.25 / 3.5 / 3.75 / 4s · cooldown 24 → 18s · mana 70 · **600 gold**
- **Tags:** Movement, Duration
- **Names:** Smokescreen / Frost Mist / Camouflage / Flicker / Vanish / Fade
- **Built from:** `Buff` (speed). New: **stealth**, which touches fog of war, the game server (hide from the other team's clients) and bots.

## Reserve ideas

Spells that didn't make the 20 but could swap in:
- **Rampart:** raise a wall that blocks movement for 3s (needs walls on the navmesh).
- **Repulse:** knock every enemy around you back 4m, to peel for a ranged hero (forced movement).
- **Blink:** teleport 6m, no damage; pure mobility.
- **Purify:** remove stuns, roots and slows from you, and 1s immunity to them.
- **Null Field:** an area that **silences** (no spells) for 1.5s.
- **Whirl:** spin for 1.5s while moving, hitting around you 3 times (close to the Whirlwind ultimate).

## Building blocks

What the 20 spells need that the game doesn't have yet, roughly smallest first:

| New piece | Used by | Notes |
|---|---|---|
| Inner radius, line shape, wind-up, damage by distance | Eruption, Sunder, Lance | Small changes to existing spell types |
| Unit-targeted melee spell | Drain Strike, Shadowstep | `AbilityTargeting` already has unit targets |
| Typed damage over time (stacking, jumps on death) | Blight, Rend | Generalises `Burning` to any type |
| Buffs on allies around you | Rally | `Buff` exists; needs a radius |
| Projectile that hits allies | Mending Wave | |
| Root | Snare | Like `Slow`/`Stun`, blocks movement only |
| Weaken (take more damage) | Sunder | Temporary `incomingDamageMultiplier` |
| Shield (absorb) | Ward | Plus a health-bar overlay, synced to clients |
| Forced movement (pull/push) | Vortex, Hook, Charge | Needs care on the game server (server moves, clients follow) |
| Taunt | Challenge | Overrides player input and bot decisions |
| Teleport to target + empowered attack | Shadowstep | |
| Block stance | Riposte | |
| Stealth | Vanish | Fog of war, per-team visibility on the server, bots |

The [spell prediction writing rules](../../game-performance/spell-prediction/README.md#rules-for-writing-spells) 1-3 should apply to every new spell: outcomes only in `Execute`, the shape from client-known state, no `Random` in gameplay.

**New tags for mods** ([game#49](https://github.com/you-are-not-prepared/moba-arpg-game/issues/49)): `Duration` (damage over time, zones, buffs; for mods like "lasts longer"), `Movement` (dashes, teleports, stealth) and `Ally` (heals, shields, buffs on allies; so damage mods like Searing don't apply to a heal).

## Suggested order

1. **Existing blocks, mostly numbers:** Bolt, Lance, Eruption, Miasma, Drain Strike, Empower, Rally. Replaces the four placeholders early.
2. **New statuses:** Blight and Rend (typed damage over time), Snare (root), Sunder (weaken), Ward (shield), Mending Wave.
3. **Forced movement:** Vortex, Hook, Charge.
4. **The big ones:** Challenge (taunt), Shadowstep, Riposte, Vanish (stealth).

Each step: the spells, bot use (`BotBrain`), tooltips, looks per type, and a test offline and on the game server.

## Open questions

1. **All adaptive?** Should every spell take the hero's type, or should a few have a fixed type (a Frost-only spell a Fire hero can still buy)?
2. **The placeholders:** remove Projectile, Burst, Cleave and Lunge (Bolt, Eruption, Rend and Charge cover them), or keep some?
3. **Status effects per type:** should the type change the effect too (Frost versions slow a little, Fire versions burn)? The spell-affinity decision put this "maybe later".
4. **Taunt on players:** can taunted heroes still cast spells, or only attack? (Proposed: only attack.)
5. **Stealth:** fully invisible, or a faint shimmer when an enemy is close?
6. **Scaling:** spells scale only with rank. Do heals and shields need a scaling stat later (e.g. items with spell power), or stay flat?
7. **Prices:** 400-600 gold today, pricier for stronger control. Is that the right spread?
8. **How many to build before playtesting:** all 20, or step 1 first?

## What it touches in the game

- **`GameBuilder.cs`:** the 20 spell definitions and the shop catalog; the four placeholders removed.
- **Spell types** (`Scripts/Abilities/`): extended for the small changes; new ones for taunt, block stance, stealth.
- **Statuses** (`Stun`, `Slow`, `Burning`): root, weaken, shield, typed damage over time, taunt, stealth.
- **`Unit`:** shield and forced movement.
- **Game server** (`NetworkUnit`/`NetworkMatch`): shields, forced movement and stealth reaching clients.
- **`BotBrain`:** when to cast each spell (heals on low allies, taunt in fights, stealth to escape).
- **Mods:** new tags; check every existing mod against every spell.
- **Tooltips, shop, match history:** new spells and the per-type names.
