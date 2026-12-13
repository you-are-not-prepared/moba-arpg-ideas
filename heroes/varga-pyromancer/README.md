# Varga, Pyromancer

**Status:** proposal, 2026-12-13, part of [ten new heroes](../ten-new-heroes/). Not scheduled. Numbers are first versions.

> A fire-witch who runs hot: the more she casts, the harder she hits, until she burns herself out.

| | |
|---|---|
| Role | Ranged mage: burst |
| Damage type | Fire (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire +25 · Frost -5 · Nature +5 · Lightning +5 · Physical -5 · Air -15 |
| Spell colours | Crimson / bright orange / charcoal |
| Base stats | 560 HP · 27 damage · 5.5 range · 1.05 attacks/s · 6.5 speed · **no mana** (Fervor) |
| New mechanic | **A resource other than mana** |

## The new mechanic: Fervor

Varga has **no mana**. Her spells, hero spells and shop spells alike, cost **Fervor** instead: a bar from 0 to 100 that **fills** as she casts and **cools down** when she stops.

- Each cast adds Fervor equal to **half the spell's mana cost** (Flare 20, most shop spells 20-30, ultimates 40-50).
- Fervor cools **10 per second** once she hasn't cast for 1.5s.
- At **100** she **burns out** (see the passive).

So she is never out of mana, but she can't cast forever either: she manages heat, not a pool. It's the first hero whose bar works differently, and a pattern for later heroes (rage, energy).

## Passive: Burnout
Her spells deal **0.3% more damage per point of Fervor** (up to +30% at 100). When she reaches 100 she **burns out**: she can't cast for **2.5s** and takes 5% of her max health as Fire damage, then her Fervor drops to 50.

Playing her well is staying near the top without going over.

## Signature (Q): Flare
A fast fireball (**9m**) that explodes on the first hit (2m). At **60+ Fervor**, it also leaves the ground burning for 2s. Short cooldown: the spell she uses to build Fervor. It takes her damage type and look, and sells back for its full price.

| Rank | Damage | Cooldown | Fervor |
|---|---|---|---|
| 1 | 60 | 5s | +20 |
| 2 | 85 | 4.75s | +20 |
| 3 | 110 | 4.5s | +20 |
| 4 | 135 | 4.25s | +20 |
| 5 | 160 | 4s | +20 |

## Ultimates (R, chosen at level 6)

### A: Supernova
After 1s, releases **all her Fervor** in a blast round her (4m): damage, **+1% per point of Fervor**, then her Fervor drops to 0 without burning out. The payoff for running hot.

| Rank | Damage (at 0 Fervor) | Cooldown | Fervor |
|---|---|---|---|
| 1 | 150 | 70s | none |
| 2 | 225 | 60s | none |
| 3 | 300 | 50s | none |

### B: Wildfire
For 6s she **can't burn out** and her Burnout bonus is **doubled** (up to +60%). When it ends, if she's at 100, she burns out as usual.

| Rank | Duration | Cooldown | Fervor |
|---|---|---|---|
| 1 | 6s | 90s | +40 |
| 2 | 6s | 80s | +40 |
| 3 | 6s | 70s | +40 |

### C: Meteor
*Shared by Fire, ranged heroes.* A meteor crashes down on a wide area (3.5m, up to 11m away) after a second and leaves it burning.

| Rank | Damage | Cooldown | Fervor |
|---|---|---|---|
| 1 | 200 | 80s | +50 |
| 2 | 290 | 70s | +50 |
| 3 | 380 | 60s | +50 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **0.4% per Fervor** (instead of 0.3%) or **Fervor cools 30% faster**.
- Level 16: **burning out lasts 1.5s** (instead of 2.5s) or **+100 max health**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Supernova | +1m radius · or · -15% cooldown | +30% damage · or · -25% cooldown |
| B, Wildfire | +1.5s · or · -15% cooldown | +2s · or · -25% cooldown |
| C, Meteor | +20% radius · or · +20% damage | +30% damage · or · -25% cooldown |

## Playstyle
Pokes with Flare to build Fervor, then dumps her shop spells at 70-90 Fervor for big damage, and backs off to cool down. Supernova turns a hot Varga diving into a crowd into a team-fight win; Wildfire is a few seconds of spells at full power with no brakes.

**Good against:** slow, sturdy frontlines that can't reach her (Torvald, Fen as a Bear). **Weak against:** divers who arrive while she's burnt out (Halvard, Eira, Nyx, Dagna), and long fights where she has to cool down.

## What it needs in the game
- **A second resource** in `AbilityCaster` and `Unit`: a hero either pays mana or adds Fervor; the cost check, the cooling, and the burn-out lockout (like a silence that only she gets, so it shows as its own status). Fervor synced to clients.
- The HUD's mana bar turns into an orange **Fervor bar** for her, with a mark at 60 (Flare's ground fire) and at 100.
- `BurnoutPassive` in `Scripts/Heroes/`: the damage bonus per Fervor and the burn out.
- Flare: a `ProjectileSpell` with an explosion and a conditional `GroundZone`. Supernova: a delayed `BurstSpell` round her scaled by Fervor. Wildfire: a `BuffSpell`.
- **Mods:** Efficient (35% less mana) becomes 35% less Fervor for her (open question in the [overview](../ten-new-heroes/#open-questions)).
- Bots: cast freely below 70 Fervor, only finishing blows above 85; Supernova when 2+ enemies are within 4m and Fervor is above 60.
