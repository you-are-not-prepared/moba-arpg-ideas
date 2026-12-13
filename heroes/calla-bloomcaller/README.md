# Calla, Bloomcaller

**Status:** proposal, 2026-12-13, part of [ten new heroes](../ten-new-heroes/). Not scheduled. Numbers are first versions.

> A spirit of early spring who keeps her allies on their feet: no stun lasts long when she's near.

| | |
|---|---|
| Role | Ranged support: enchanter |
| Damage type | Nature (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire -10 · Frost -15 · Nature +25 · Lightning 0 · Physical +5 · Air +10 |
| Spell colours | Blossom pink / fresh green / gold |
| Base stats | 570 HP · 25 damage · 5.5 range · 1.0 attacks/s · 6.6 speed · 420 mana |
| New mechanic | **Cleanse** |

## The new mechanic: cleanse

A **cleanse** removes crowd control and damage over time from an ally at once: stuns, roots, slows, taunts, silence, Chill and freezes, burns and bleeds, weaken. Damage already dealt stays dealt.

The game now has a lot of crowd control (Ilsa's freeze, Nyx's silence, Halvard's tethers, Ottar's traps, Overgrowth, Glacial Prison, Time Stop) and, until now, no way to answer it after it lands. Maela keeps allies alive by healing; Calla keeps them **in the fight**.

## Passive: Renewal
Her heals and shields on others are **15% stronger**. An ally she cleanses also **heals 4% of their max health for each effect removed**.

## Signature (Q): Purifying Bloom
Targets an allied hero within **7m** (or herself): **cleanses** them, then gives them a **shield** for 2.5s. It takes her damage type and look, and sells back for its full price.

| Rank | Shield | Cooldown | Mana |
|---|---|---|---|
| 1 | 60 | 14s | 60 |
| 2 | 80 | 13s | 62 |
| 3 | 100 | 12s | 64 |
| 4 | 120 | 11s | 66 |
| 5 | 140 | 10s | 68 |

## Ultimates (R, chosen at level 6)

### A: Garden of Dawn
A garden blooms round a spot up to 8m away (5m) for 5s: allies inside **heal every second** and are **cleansed every second**. Crowd control on the enemy's side of the fight barely works inside it.

| Rank | Heal per second | Cooldown | Mana |
|---|---|---|---|
| 1 | 30 | 100s | 100 |
| 2 | 45 | 85s | 100 |
| 3 | 60 | 70s | 100 |

### B: Petal Storm
Petals sweep out from her (10m): every allied hero in range gets a **shield** for 4s and moves **20% faster**. The team-fight opener, or the escape.

| Rank | Shield | Cooldown | Mana |
|---|---|---|---|
| 1 | 120 | 90s | 100 |
| 2 | 180 | 80s | 100 |
| 3 | 240 | 70s | 100 |

### C: Overgrowth
*Shared by Nature, ranged heroes.* Roots burst out of the ground in a wide area (3.5m, up to 10m away), holding everything in it in place for 1.25s.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 130 | 80s | 100 |
| 2 | 190 | 70s | 100 |
| 3 | 250 | 60s | 100 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **heals and shields 25% stronger** (instead of 15%) or **+100 mana**.
- Level 16: **Purifying Bloom out to 10m** or **Purifying Bloom -2s cooldown**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Garden of Dawn | +1m radius · or · -15% cooldown | +2s · or · -25% cooldown |
| B, Petal Storm | +25% shield · or · -15% cooldown | +1.5s speed · or · -25% cooldown |
| C, Overgrowth | +0.25s root · or · +20% damage | +25% radius · or · +30% damage |

## Playstyle
Stays behind her fighter and watches the enemy's crowd control. When the fighter is frozen, silenced or tethered, she cleanses them before the follow-up lands. In a team fight, Garden of Dawn makes a spot where the enemy's stuns don't count.

**Good against:** crowd-control teams (Ilsa, Nyx, Halvard, Ottar, Mirela's Cold Front). **Weak against:** pure damage with no crowd control to cleanse (Varga, Sable, Kael), and divers who reach her first (she has no escape but Petal Storm's speed).

## What it needs in the game
- **Cleanse:** one call that removes every crowd-control status and damage over time from a unit (`Stun`, `Root`, `Slow`, `Taunt`, `Silence`, `Chill`, `Burning`, bleeds, `Weaken`, the Tether from Halvard). Today each status is its own component, so this is a list in one place, kept up to date when statuses are added.
- `RenewalPassive` in `Scripts/Heroes/`: the heal and shield bonus (like Bolstering), the heal per effect removed.
- Purifying Bloom: an ally-targeted spell (as Mending Seed is). Garden of Dawn: a `ZoneSpell` that heals and cleanses every second. Petal Storm: shields and haste round her (like Rally with a shield).
- A short petal burst on a cleansed ally, so both teams see why the stun ended.
- Bots: cleanse an ally under a stun, root, silence or freeze lasting 0.75s or more, or one burning below 40% health; Garden of Dawn when 2+ allies are fighting within 5m.
