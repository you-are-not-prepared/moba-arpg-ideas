# Sable, Skyhunter

**Status:** proposal, 2026-12-13, part of [ten new heroes](../ten-new-heroes/). Not scheduled. Numbers are first versions.

> A patient hunter of the cliffs who draws the bow until it hums, then lets go from out of sight.

| | |
|---|---|
| Role | Ranged sniper |
| Damage type | Air (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire -5 · Frost +5 · Nature 0 · Lightning +10 · Physical -15 · Air +25 |
| Spell colours | Pale grey / slate blue / sunset gold |
| Base stats | 550 HP · 32 damage · 6.5 range · 1.0 attacks/s · 6.5 speed · 300 mana |
| New mechanic | **Hold to charge** |

## The new mechanic: hold to charge

Every spell in the game today fires when its key is pressed. Sable's signature is **held**: pressing the key starts drawing, and **releasing** it fires. The longer the draw (up to 1.5s), the further and harder the shot. While drawing she moves slower and a bar under her capsule fills.

It turns a spell into a decision about time: a quick half-draw to finish a fleeing enemy, or a full draw from the fog that takes a third of someone's health.

Kael is a marksman who fights at attack range; Sable is a **sniper** who hits from far beyond it and is weak up close.

## Passive: Steady Aim
After standing still for **1s**, she gets **+2m attack range** and **+15% attack damage** until she moves.

## Signature (Q): Long Draw
Hold to draw (up to 1.5s), release to fire an arrow in a line. Range grows from **8m to 16m** and damage from **40% to 100%** with the draw. She moves 40% slower while drawing. A full draw **passes through** enemy creeps and the first hero, hitting a second one behind for half. Pressing a different spell or moving away doesn't cancel it; being stunned does (the cooldown still starts, at half). It takes her damage type and look, and sells back for its full price.

| Rank | Damage (full draw) | Cooldown | Mana |
|---|---|---|---|
| 1 | 120 | 9s | 50 |
| 2 | 165 | 8.5s | 52 |
| 3 | 210 | 8s | 54 |
| 4 | 255 | 7.5s | 56 |
| 5 | 300 | 7s | 58 |

## Ultimates (R, chosen at level 6)

### A: Horizon Shot
Aims for **1.5s** (a thin red line on the ground that **both teams** see), then fires a shot **30m** long that hits the first enemy hero for heavy damage plus **20% of its missing health**. The enemy sees it coming; the question is whether they can step out.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 200 | 90s | 100 |
| 2 | 300 | 75s | 100 |
| 3 | 400 | 60s | 100 |

### B: Updraft
A gust lifts her **6m backwards** (away from where she aims), and her next Long Draw within 4s is **fully drawn** as soon as she presses it. Her way out, and her way to punish whoever chased her.

| Rank | Cooldown | Mana |
|---|---|---|
| 1 | 40s | 60 |
| 2 | 35s | 60 |
| 3 | 30s | 60 |

### C: Cyclone
*Shared by Air, ranged heroes.* A cyclone tears through a wide area (4m, up to 10m away) after a moment and leaves everything in it **slowed 50%** for 2.5s.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 150 | 80s | 100 |
| 2 | 220 | 70s | 100 |
| 3 | 290 | 60s | 100 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **Steady Aim +3m range** (instead of +2m) or **+10% attack speed**.
- Level 16: **Steady Aim after 0.5s** (instead of 1s) or **+15 attack damage**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Horizon Shot | +20% damage · or · -15% cooldown | aims in 1s · or · -25% cooldown |
| B, Updraft | +2m · or · -15% cooldown | the drawn Long Draw +20% damage · or · -25% cooldown |
| C, Cyclone | +1s slow · or · +20% damage | +25% radius · or · +30% damage |

## Playstyle
Stands still behind her frontline, picks at heroes with long Steady Aim attacks, and lands full Long Draws on anyone who stands in a line. Horizon Shot finishes a fleeing hero across half the map. She has nothing up close but Updraft.

**Good against:** slow heroes and anyone who stands still to cast (Varga, Mirela, Brann, Torvald). **Weak against:** anyone who reaches her (Dagna, Halvard, Eira, Nyx, Thessa), and brush and walls that block her lines.

## What it needs in the game
- **Hold to charge** in `HeroController` and `AbilityCaster`: press starts a draw (a state like a channel that she can move during), release fires with the draw fraction; the spell reads it for range and damage. Two messages to the server (start, release) instead of one, and the [spell prediction](../../game-performance/spell-prediction/) cast keys must know about it.
- A **draw bar** under her capsule; the aim line grows with the draw.
- `SteadyAimPassive` in `Scripts/Heroes/`: a timer since her last move; range and damage bonus on `Attacker`.
- Horizon Shot: a channel with a ground line shown to both teams, then a long `ProjectileSpell` with a missing-health part. Updraft: a backwards `LeapSpell` that marks the next Long Draw.
- Bots: draw for a fixed 1-1.5s at a hero in range, release when the line is clear; Updraft when an enemy melee hero is within 3m.
