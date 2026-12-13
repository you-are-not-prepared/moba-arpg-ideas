# Dagna, Ironclad

**Status:** proposal, 2026-12-13, part of [ten new heroes](../ten-new-heroes/). Not scheduled. Numbers are first versions.

> A siege-breaker in heavy plate who starts the fight, and can't be stopped once she does.

| | |
|---|---|
| Role | Melee tank: engage |
| Damage type | Physical (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire +5 · Frost 0 · Nature -5 · Lightning -15 · Physical +25 · Air +10 |
| Spell colours | Iron grey / ember orange / bronze |
| Base stats | 720 HP · 31 damage · 1 range (melee) · 0.95 attacks/s · 6.5 speed · 300 mana |
| New mechanic | **Unstoppable** |

## The new mechanic: Unstoppable

A status. While a unit is **Unstoppable** it can't be stunned, rooted, slowed, taunted, silenced, chilled, pushed or pulled, and any of those already on it end when it starts. Damage, burns and weaken still land. It shows as a bright bronze outline round the capsule.

Torvald walks in front and holds the line; Dagna is the one who **starts** the fight: she picks the moment, charges in, and the enemy can't stop her until she arrives.

## Passive: Iron Will
When a stun, root or taunt on her ends, she is **Unstoppable for 2s** (once every 12s). She also takes **10% less damage** while Unstoppable.

## Signature (Q): Rampage
Charges **6m** in a straight line, **Unstoppable** for the charge. Enemies in her path are knocked **2m to the side** and take damage; the first enemy hero she reaches is **stunned 0.75s**, and she stops there. It takes her damage type and look, and sells back for its full price.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 60 | 10s | 45 |
| 2 | 85 | 9.5s | 47 |
| 3 | 110 | 9s | 49 |
| 4 | 135 | 8.5s | 51 |
| 5 | 160 | 8s | 53 |

## Ultimates (R, chosen at level 6)

### A: Siege Breaker
Leaps to a spot up to **8m** away, Unstoppable in the air, and slams down: everything within 3m takes damage and is **stunned 1s**. The engage from out of sight: over a wall, into the back line.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 150 | 90s | 100 |
| 2 | 225 | 75s | 100 |
| 3 | 300 | 60s | 100 |

### B: Unstoppable Force
For 4-6s she is **Unstoppable**, moves **20% faster**, and her attacks **push** enemies 1.5m away from her. The engage that lasts: she walks through the whole enemy team's crowd control.

| Rank | Duration | Cooldown | Mana |
|---|---|---|---|
| 1 | 4s | 80s | 80 |
| 2 | 5s | 70s | 80 |
| 3 | 6s | 60s | 80 |

### C: Whirlwind
*Shared by Physical, melee heroes.* Spins for 3s, hitting everything around her (3m) **twice a second** while moving 15% faster.

| Rank | Damage per hit | Cooldown | Mana |
|---|---|---|---|
| 1 | 40 | 70s | 80 |
| 2 | 60 | 60s | 80 |
| 3 | 80 | 50s | 80 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **Iron Will lasts 1s longer** or **+120 max health**.
- Level 16: **Iron Will every 8s** or **15% less damage while Unstoppable** (instead of 10%).

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Siege Breaker | +2m leap · or · -15% cooldown | +0.5s stun · or · -25% cooldown |
| B, Unstoppable Force | +1s · or · -15% cooldown | +2s · or · -25% cooldown |
| C, Whirlwind | +1s · or · +20% damage | +25% radius · or · +30% damage |

## Playstyle
Waits at the edge of the fight for the right target, then Rampages or Siege Breaks onto it and stuns it for her team. Hard to peel off: the stun that should stop her only starts Iron Will. Weak when she has used her engage: she has no way out, and she is slow to attack.

**Good against:** heroes who rely on crowd control to stay safe (Ilsa, Mirela, Ottar, Halvard). **Weak against:** kiting and damage (Kael, Sable, Varga), and walls: Mirela's Ice Wall stops a Rampage on foot.

## What it needs in the game
- An `Unstoppable` status in `Scripts/Statuses/`; `Stun`, `Root`, `Slow`, `Taunt`, `Silence`, `Chill` and `Leap.Push` check it before applying, and it clears them when it starts. A status bit for clients, and the outline in `StatusRing`.
- `IronWillPassive` in `Scripts/Heroes/`: listens for a stun, root or taunt ending.
- Rampage: `ChargeSpell` with an `unstoppable` flag and a sideways push instead of stopping on creeps. Siege Breaker: `LeapSpell` with the flag. Unstoppable Force: a `BuffSpell` with the status and on-hit push.
- Bots: Rampage at an enemy hero in range when allies are close; Unstoppable Force when stunned or slowed in a fight.
