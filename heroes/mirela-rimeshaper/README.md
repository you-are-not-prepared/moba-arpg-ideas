# Mirela, Rimeshaper

**Status:** proposal, 2026-12-13, part of [ten new heroes](../ten-new-heroes/). Not scheduled. Numbers are first versions.

> An ice sculptor who reshapes the battlefield: a wall where the enemy wanted to run, a ring where they wanted to fight.

| | |
|---|---|
| Role | Ranged mage: terrain control |
| Damage type | Frost (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire -15 · Frost +25 · Nature +5 · Lightning +5 · Physical -5 · Air +10 |
| Spell colours | Ice blue / white / deep navy |
| Base stats | 560 HP · 26 damage · 5.5 range · 1.0 attacks/s · 6.4 speed · 400 mana |
| New mechanic | **Walls that block movement** |

## The new mechanic: ice walls

Mirela raises **walls of ice** that block **walking** for everyone, both teams, for a few seconds. Units in the way when a wall rises are pushed to the nearer side. Attacks, spells and sight pass over them, and dashes and leaps go across ([open question](../ten-new-heroes/#open-questions)).

The maps already have walls (designed walls, Breach's cracked walls, Tidewater's tide); this is the first time a hero makes one. It splits a team fight in two, cuts off a retreat, or closes a gap in front of a diver.

## Passive: Cold Front
Enemies within **1.5m of her ice** (walls and rings) are **slowed 20%** and take **10% more** from her spells.

## Signature (Q): Ice Wall
Raises a wall of ice **6m long**, across her aim, up to **8m** away. Enemies caught where it rises take damage and are pushed to the nearer side. It takes her damage type and look, and sells back for its full price.

| Rank | Damage | Wall lasts | Cooldown | Mana |
|---|---|---|---|---|
| 1 | 50 | 2.5s | 14s | 60 |
| 2 | 70 | 2.75s | 13s | 62 |
| 3 | 90 | 3s | 12s | 64 |
| 4 | 110 | 3.25s | 11s | 66 |
| 5 | 130 | 3.5s | 10s | 68 |

## Ultimates (R, chosen at level 6)

### A: Frozen Ring
A ring of ice (radius **4m**) rises round a spot up to **9m** away and stands for 3s, trapping whoever is inside on foot. Cold Front slows everyone next to the ring, inside and out.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 100 | 100s | 100 |
| 2 | 150 | 85s | 100 |
| 3 | 200 | 70s | 100 |

### B: Glacier
A long wall (**12m**) rises in front of her and slides **8m forward** over 2s, pushing every enemy before it and damaging them. Clears a lane, splits a fight, or shoves the enemy back under her tower.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 120 | 90s | 100 |
| 2 | 180 | 80s | 100 |
| 3 | 240 | 70s | 100 |

### C: Blizzard
*Shared by Frost, ranged heroes.* A blizzard rages over a wide area (4.5m, up to 10m away), hurting everything in it (60 per second) and **slowing it 40%**.

| Rank | Duration | Cooldown | Mana |
|---|---|---|---|
| 1 | 4s | 90s | 100 |
| 2 | 4.5s | 80s | 100 |
| 3 | 5s | 70s | 100 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **Cold Front slows 30%** (instead of 20%) or **Ice Wall 9m long**.
- Level 16: **Cold Front +20% spell damage** (instead of 10%) or **Ice Wall -2s cooldown**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Frozen Ring | +1m radius · or · -15% cooldown | +1s · or · -25% cooldown |
| B, Glacier | +4m long · or · -15% cooldown | +30% damage · or · -25% cooldown |
| C, Blizzard | +1s · or · +20% damage | +25% radius · or · +30% damage |

## Playstyle
Stands behind her team and decides where the fight happens: an Ice Wall behind a fleeing enemy, between the enemy tank and its carry, or in front of a diver coming for her. Frozen Ring locks two or three enemies in with her team. Her own damage is low; the damage comes from the enemies she traps for her team.

**Good against:** heroes who walk to their target (Torvald, Fen, Dagna's Rampage, Oren, melee bots). **Weak against:** dashes and leaps (Thessa, Nyx, Eira, Halvard's recast), and long range that doesn't care where the walls are (Sable, Brann).

## What it needs in the game
- A **wall object**: a networked box with a carving `NavMeshObstacle` (as `CrackedWall` and `Tide` already do), that pushes units out of its footprint when it rises and is gone after its time. Bots and creeps re-path round it.
- Walls for **both teams**, so her own team can be blocked too: part of the skill.
- `ColdFrontPassive` in `Scripts/Heroes/`: enemies near any of her walls get the slow and the damage bonus.
- Ice Wall: a point-targeted spell with a rotation (across the aim line). Frozen Ring: a ring of wall pieces. Glacier: a wall that moves and pushes (`Leap.Push` on everything in front of it each frame).
- Bots: a wall behind a fleeing enemy hero or in front of an enemy melee hero coming for her; Frozen Ring on 2+ enemy heroes.
