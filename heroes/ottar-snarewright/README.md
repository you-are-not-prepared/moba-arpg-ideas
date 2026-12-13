# Ottar, Snarewright

**Status:** proposal, 2026-12-13, part of [ten new heroes](../ten-new-heroes/). Not scheduled. Numbers are first versions.

> An old woodsman who seeds the ground with hidden snares, then waits for the enemy to walk into them.

| | |
|---|---|
| Role | Ranged trapper |
| Damage type | Nature (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire -5 · Frost -15 · Nature +25 · Lightning +5 · Physical 0 · Air +10 |
| Spell colours | Dark green / thorn brown / bone white |
| Base stats | 580 HP · 30 damage · 6 range · 1.1 attacks/s · 6.5 speed · 320 mana |
| New mechanic | **Hidden traps** |

## The new mechanic: hidden traps

Ottar places **traps** on the ground. A trap **arms** after 1s and then becomes **invisible to the enemy**; it waits up to 60s for an enemy hero or monster to step on it. An enemy within **1.5m** of an armed trap sees it shimmer (like stealth), so careful players can spot and walk round them. His own team always sees them.

Zones on the ground already exist, but they are visible and they work at once. A trap is a promise about the future: it guards a brush, a chokepoint or a retreat path while Ottar is somewhere else, and it makes the enemy slower and more careful everywhere he has been.

## Passive: Snare Mastery
Enemies caught in his traps are **revealed** to his team for 4s and take **15% more damage** from him for that time.

## Signature (Q): Briar Trap
Places a trap within **7m**. The first enemy hero or monster to step on it is **rooted 1.25s** and takes damage over 2s. Up to **3** of his traps at once; a fourth removes the oldest. Creeps walk over them ([open question](../ten-new-heroes/#open-questions)). It takes his damage type and look, and sells back for its full price.

| Rank | Damage (over 2s) | Cooldown | Mana |
|---|---|---|---|
| 1 | 70 | 10s | 45 |
| 2 | 100 | 9.5s | 47 |
| 3 | 130 | 9s | 49 |
| 4 | 160 | 8.5s | 51 |
| 5 | 190 | 8s | 53 |

## Ultimates (R, chosen at level 6)

### A: Killing Field
Throws **6 traps** round a spot (5m) up to 9m away, **armed at once**, lasting 10s. They don't count against Briar Trap's 3. Dropped on a fight, it turns every step into a risk; dropped behind a fleeing team, it catches somebody.

| Rank | Damage per trap | Cooldown | Mana |
|---|---|---|---|
| 1 | 70 | 80s | 100 |
| 2 | 100 | 70s | 100 |
| 3 | 130 | 60s | 100 |

### B: Deadfall
Places one big hidden trap. When an enemy hero steps on it, logs crash down on everything within **2.5m**: heavy damage and a **1.5s stun**. Lasts 60s; one at a time.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 150 | 60s | 80 |
| 2 | 225 | 50s | 80 |
| 3 | 300 | 40s | 80 |

### C: Overgrowth
*Shared by Nature, ranged heroes.* Roots burst out of the ground in a wide area (3.5m, up to 10m away), holding everything in it in place for 1.25s.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 130 | 80s | 100 |
| 2 | 190 | 70s | 100 |
| 3 | 250 | 60s | 100 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **reveal lasts 6s** (instead of 4s) or **4 Briar Traps at once**.
- Level 16: **+25% damage on trapped enemies** (instead of 15%) or **Briar Traps arm at once**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Killing Field | +2 traps · or · -15% cooldown | +5s · or · -25% cooldown |
| B, Deadfall | +0.5m radius · or · -15% cooldown | +0.5s stun · or · -25% cooldown |
| C, Overgrowth | +0.25s root · or · +20% damage | +25% radius · or · +30% damage |

## Playstyle
Spends the quiet moments seeding brush, objectives and the paths back to the enemy base. In a fight he fights from range, but the real damage comes from enemies who walk into a trap and get revealed and rooted for his team. Strongest round the map's objectives, where the enemy has to come.

**Good against:** heroes who walk into fights and through brush (Nyx's ambushes, Fen, Halvard, bots). **Weak against:** Dagna's Unstoppable (no root, still damage), heroes who never touch the ground (Thessa's dashes jump over them, Eira), and enemies who simply walk round the shimmer.

## What it needs in the game
- A **trap object**: a networked marker hidden from enemy clients (like `Stealth`, using `Vision`/`FogOfWar` rules) except within 1.5m; triggered by the first enemy hero or monster that enters it; uses `Root` and damage over time. A cap per owner.
- `SnareMasteryPassive` in `Scripts/Heroes/`: reveal (like Hunter's Mark's reveal) and the damage bonus.
- Briar Trap: a point-targeted spell placing a trap. Killing Field: six at once, armed. Deadfall: a trap with a stun burst.
- **Bots** on the server know everything, so their pathing must ignore traps they shouldn't see: only "see" a trap within 1.5m. Ottar's bot places traps in brush and at chokepoints near objectives.
