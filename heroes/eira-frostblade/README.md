# Eira, Frostblade

**Status:** proposal, 2026-12-13, part of [ten new heroes](../ten-new-heroes/). Not scheduled. Numbers are first versions.

> A swordswoman of the far north who dives in, cuts, and is back where she started before anyone can answer.

| | |
|---|---|
| Role | Melee duelist |
| Damage type | Frost (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire -15 · Frost +25 · Nature +5 · Lightning 0 · Physical +5 · Air -5 |
| Spell colours | Glacier white / steel blue / pale cyan |
| Base stats | 610 HP · 35 damage · 1 range (melee) · 1.2 attacks/s · 6.7 speed · 300 mana |
| New mechanic | **Return to a saved position** (uses the **recast** from [Halvard](../halvard-stormhammer/)) |

## The new mechanic: the afterimage

When Eira dashes, she leaves an **afterimage**, a pale ice copy of her capsule, where she started. For 3s she can **recast** the spell to **snap back** to it, instantly. Both teams see the afterimage, so the enemy knows where she might go; they just don't know when.

Every other dash in the game is a commitment. Hers isn't: she can go in, trade, and be gone, which makes her the hero who wins one-on-one fights by picking when they start and end.

## Passive: Cold Steel
Her attacks on a **slowed** enemy deal **15% more** and make the slow last 0.5s longer.

## Signature (Q): Frostcut
Dashes **5m** through enemies: everything she passes takes damage and is **slowed 25%** for 1.5s. She leaves an afterimage where she started. **Recast** within 3s to snap back to it; enemies within 2m of the afterimage when she arrives take 50% of the damage. The recast costs no mana. It takes her damage type and look, and sells back for its full price.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 60 | 9s | 40 |
| 2 | 85 | 8.5s | 42 |
| 3 | 110 | 8s | 44 |
| 4 | 135 | 7.5s | 46 |
| 5 | 160 | 7s | 48 |

## Ultimates (R, chosen at level 6)

### A: Shatterpoint
Lunges up to **6m** onto an enemy hero and cuts it **3 times** over 0.6s; each cut deals 30% more to a slowed target. She leaves an afterimage where she started, and can recast within 3s to snap back.

| Rank | Damage per cut | Cooldown | Mana |
|---|---|---|---|
| 1 | 60 | 70s | 80 |
| 2 | 90 | 60s | 80 |
| 3 | 120 | 50s | 80 |

### B: Winter's Edge
For 6s her attacks are **30% faster**, each one **slows 20%**, and every 3rd attack cuts in a circle round her (2.5m) for the attack's damage.

| Rank | Duration | Cooldown | Mana |
|---|---|---|---|
| 1 | 6s | 80s | 75 |
| 2 | 6s | 70s | 75 |
| 3 | 6s | 60s | 75 |

### C: Frost Nova
*Shared by Frost, melee heroes.* Ice bursts out all around her (4m): heavy damage and a **35% slow** for 2s (from Ilsa it adds 3 Chill instead).

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 160 | 70s | 90 |
| 2 | 240 | 60s | 90 |
| 3 | 320 | 50s | 90 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **Cold Steel +25%** (instead of 15%) or **+10% attack speed**.
- Level 16: **afterimages last 5s** (instead of 3s) or **+15 attack damage**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Shatterpoint | +1 cut · or · -15% cooldown | +30% damage · or · -25% cooldown |
| B, Winter's Edge | +1.5s · or · -15% cooldown | +2s · or · every 2nd attack cuts round her |
| C, Frost Nova | +1s slow · or · +20% damage | +25% radius · or · +30% damage |

## Playstyle
Frostcuts through the enemy to slow them, wins the trade with Cold Steel, and snaps back before the enemy's team arrives. In a team fight she waits for the enemy's crowd control to be spent, then Shatterpoints the carry and returns.

**Good against:** single fighters and squishy ranged heroes (Kael, Sable, Varga, Nyx). **Weak against:** crowd control while she's in (Ilsa, Ottar's traps, Halvard's tether, if she hasn't returned yet), and Mirela's walls on her way back.

## What it needs in the game
- The **recast** in `AbilityCaster` (shared with Halvard's Storm Hammer).
- An `Afterimage` object: a translucent copy of her capsule, server-owned and synced to both teams, gone after 3s; the snap back is a zero-time `Leap` to it.
- `ColdSteelPassive` in `Scripts/Heroes/`: attack bonus against slowed targets, extending `Slow`.
- Frostcut: a dash that hits along its path (like Shadowstep, which already passes through). Shatterpoint: a lunging multi-hit `MeleeSpell`. Winter's Edge: a `BuffSpell` with on-attack slow and an every-3rd-attack cleave.
- Bots: Frostcut onto a hero within 5m and snap back when below half health or when two enemies are near her; Shatterpoint on a low hero.
