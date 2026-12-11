# Nyx, Stalker

**Status:** in moba-arpg-game from the start: one of the original five heroes, made before the hero proposals. Written up on 2026-12-11 from the game's `dev` branch (signature spell, three ultimates and ascension as they are after the [kit rework](../../game-mechanics/hero-kit-rework/)). Numbers are first versions to tune.

> A melee hunter who picks off lone targets and snowballs from kill to kill.

| | |
|---|---|
| Role | Melee assassin |
| Damage type | Physical (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire 0% · Frost -5% · Nature +10% · Lightning -10% · Physical +25% · Air +10% |
| Spell colours | Crimson / dark plum / pink |
| Base stats | 590 HP · 34 damage · 1 range (melee) · 1.2 attacks/s · 6.7 speed · 300 mana |

## Passive: Lone Prey
Deals **15% more damage** to targets with **no allied hero within 7m** of them.

## Signature (Q): Pounce
**Leaps** onto a spot (up to 5m) and rakes everything where she lands (1.8m). It takes her damage type and look, and sells back for its full price.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 65 | 7s | 40 |
| 2 | 90 | 6.5s | 42 |
| 3 | 115 | 6s | 44 |
| 4 | 140 | 5.5s | 46 |
| 5 | 165 | 5s | 48 |

## Ultimates (R, chosen at level 6)

### A: Bloodrush
For 7s: **+60% movement speed** and **+20% attack speed**. Killing an enemy hero **refreshes the duration**.

| Rank | Cooldown | Mana |
|---|---|---|
| 1 | 80s | 75 |
| 2 | 70s | 75 |
| 3 | 60s | 75 |

### B: Shadow Execute
Dashes onto her prey (up to 7m) and cuts into it (2m): it also deals **15% of the target's missing health**.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 120 | 60s | 80 |
| 2 | 170 | 50s | 80 |
| 3 | 220 | 40s | 80 |

### C: Whirlwind
*Shared by Physical, melee heroes.* Spins for 3s, hitting everything around her (3m) **twice a second** while moving 15% faster.

| Rank | Damage per hit | Cooldown | Mana |
|---|---|---|---|
| 1 | 40 | 70s | 80 |
| 2 | 60 | 60s | 80 |
| 3 | 80 | 50s | 80 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **another +5% damage to isolated targets** or **+10% attack speed**.
- Level 16: **another +10% damage to isolated targets** or **+15 attack damage**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Bloodrush | +1.5s · or · -15% cooldown | +2s · or · -25% cooldown |
| B, Shadow Execute | +20% damage · or · -15% cooldown | +30% damage · or · -25% cooldown |
| C, Whirlwind | +1s · or · +20% damage | +25% radius · or · +30% damage |

## Playstyle
Waits for someone to wander off alone, pounces, and finishes them. Bloodrush chains kills in a team fight; Shadow Execute finishes a target that is already low. Fragile when she dives into a group.

## How it's built (moba-arpg-game)
- The hero, passive and stats: `GameBuilder.Heroes()` in `Assets/_Project/Editor/GameBuilder.cs`. `IsolationDamageBonus = 0.15`, `IsolationRadius = 7` on the hero. Pounce and Shadow Execute are lunging `MeleeSpell`s (Shadow Execute with `executeFraction`); Bloodrush a `HasteSpell` with `refreshOnHeroKill`.
- Signature and ultimates: `Editor/GameBuilder.Kits.cs` (and `GameBuilder.cs` for the original ultimates); ascension: `Editor/GameBuilder.Ascension.cs`.
