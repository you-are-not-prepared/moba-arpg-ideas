# Torvald, Bulwark

**Status:** in moba-arpg-game from the start: one of the original five heroes, made before the hero proposals. Written up on 2026-12-11 from the game's `dev` branch (signature spell, three ultimates and ascension as they are after the [kit rework](../../game-mechanics/hero-kit-rework/)). Numbers are first versions to tune.

> A slow, unbreakable melee tank who walls off enemy projectiles.

| | |
|---|---|
| Role | Melee tank |
| Damage type | Physical (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire -10% · Frost +10% · Nature +5% · Lightning -10% · Physical +25% · Air -5% |
| Spell colours | Steel blue / silver / gold |
| Base stats | 720 HP · 30 damage · 1 range (melee) · 1 attack/s · 6.5 speed (×0.85) · 300 mana |

## Passive: Iron Hide
**+50 max health per level**, but he moves **15% slower**.

## Signature (Q): Shield Bash
Slams the shield into everything in front of him (a 90° cone, 2.5m), **stunning them for 0.75s**. It takes his damage type and look, and sells back for its full price.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 55 | 8s | 40 |
| 2 | 75 | 7.5s | 42 |
| 3 | 95 | 7s | 44 |
| 4 | 115 | 6.5s | 46 |
| 5 | 135 | 6s | 48 |

## Ultimates (R, chosen at level 6)

### A: Aegis Wall
Raises a shield wall in front of him for 5s (150°, 2.4m) that **destroys every enemy projectile** flying into it. He can move and turn; the wall stays with him. Tower shots pass through.

| Rank | Cooldown | Mana |
|---|---|---|
| 1 | 60s | 100 |
| 2 | 50s | 100 |
| 3 | 40s | 100 |

### B: Unbreakable
For 5s he **takes far less damage** and moves 10% faster.

| Rank | Damage taken | Cooldown | Mana |
|---|---|---|---|
| 1 | -40% | 80s | 80 |
| 2 | -50% | 70s | 80 |
| 3 | -60% | 60s | 80 |

### C: Whirlwind
*Shared by Physical, melee heroes.* Spins for 3s, hitting everything around him (3m) **twice a second** while moving 15% faster.

| Rank | Damage per hit | Cooldown | Mana |
|---|---|---|---|
| 1 | 40 | 70s | 80 |
| 2 | 60 | 60s | 80 |
| 3 | 80 | 50s | 80 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **+15 more max health per level** or **+150 max health**.
- Level 16: **+25 more max health per level** or **8% faster**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Aegis Wall | +1s · or · -15% cooldown | +2s · or · -25% cooldown |
| B, Unbreakable | +1s · or · -15% cooldown | +2s · or · -25% cooldown |
| C, Whirlwind | +1s · or · +20% damage | +25% radius · or · +30% damage |

## Playstyle
Walks in front, takes the hits and stuns whoever comes close. Aegis Wall shuts down ranged teams (and Kael) for five seconds; Unbreakable lets him hold a tower dive; Whirlwind makes him a threat in a crowd.

## How it's built (moba-arpg-game)
- The hero, passive and stats: `GameBuilder.Heroes()` in `Assets/_Project/Editor/GameBuilder.cs`. `HealthPerLevelBonus = 50`, `MoveSpeedMultiplier = 0.85` on the hero. Shield Bash is a `MeleeSpell` cone with a stun; Aegis Wall a `ShieldWallSpell`; Unbreakable a `BuffSpell` with damage reduction.
- Signature and ultimates: `Editor/GameBuilder.Kits.cs` (and `GameBuilder.cs` for the original ultimates); ascension: `Editor/GameBuilder.Ascension.cs`.
