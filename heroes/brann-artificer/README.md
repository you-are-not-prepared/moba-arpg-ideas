# Brann, Artificer

**Status:** in moba-arpg-game from the start: one of the original five heroes, made before the hero proposals. Written up on 2026-12-11 from the game's `dev` branch (signature spell, three ultimates and ascension as they are after the [kit rework](../../game-mechanics/hero-kit-rework/)). Numbers are first versions to tune.

> Gets more out of every item and every mod.

| | |
|---|---|
| Role | Ranged caster: items and mods |
| Damage type | Fire (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire +25% · Frost -20% · Nature 0% · Lightning +10% · Physical +5% · Air -10% |
| Spell colours | Orange / brass / dark red |
| Base stats | 660 HP · 30 damage · 5 range · 1.15 attacks/s · 6.4 speed · 300 mana |

## Passive: Masterwork Gear
Items give **10% more stats**.

## Signature (Q): Blast Charge
Lobs a charge (up to 8m) that blows up after 0.5s (2.2m) and **sets everything near it alight** (a burn of 30% more over time). It takes his damage type and look, and sells back for its full price.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 70 | 6s | 45 |
| 2 | 95 | 5.5s | 48 |
| 3 | 120 | 5s | 51 |
| 4 | 145 | 4.5s | 54 |
| 5 | 170 | 4s | 57 |

## Ultimates (R, chosen at level 6)

### A: Overcharged Sockets
**Passive** once learned: Q, W and E each get a **4th mod socket**.

No cooldown or mana; its ranks come from the path's talents (better gear).

### B: Bombardment
Three charges blow up one after another in a line toward the point (up to 10m, 3m apart, 2.2m each), **setting everything alight**.

| Rank | Damage per blast | Cooldown | Mana |
|---|---|---|---|
| 1 | 110 | 80s | 100 |
| 2 | 160 | 70s | 100 |
| 3 | 210 | 60s | 100 |

### C: Meteor
*Shared by Fire, ranged heroes.* A meteor crashes down on a wide area (3.5m, up to 11m away) after 1s and **leaves it burning** (40%).

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 200 | 80s | 100 |
| 2 | 290 | 70s | 100 |
| 3 | 380 | 60s | 100 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **items another 5% better** or **+10 attack damage**.
- Level 16: **items another 10% better** or **+200 max health**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Overcharged Sockets | items +5% · or · items +5% | items +10% · or · items +10% |
| B, Bombardment | +20% damage · or · +20% radius | +30% damage · or · -25% cooldown |
| C, Meteor | +20% radius · or · +20% damage | +30% damage · or · -25% cooldown |

## Playstyle
The build hero: every item and every mod counts for more, and Overcharged Sockets gives him a fourth mod on each spell. Sturdier than the other casters, with area damage that burns.

## How it's built (moba-arpg-game)
- The hero, passive and stats: `GameBuilder.Heroes()` in `Assets/_Project/Editor/GameBuilder.cs`. `ItemStatMultiplier = 1.1` on the hero. Blast Charge and Bombardment are `BurstSpell`s (Bombardment with `count = 3`); Overcharged Sockets is an `ExtraSocketUltimate`.
- Signature and ultimates: `Editor/GameBuilder.Kits.cs` (and `GameBuilder.cs` for the original ultimates); ascension: `Editor/GameBuilder.Ascension.cs`.
