# Wren, Wind Sage

**Status:** proposal, 2026-12-13, part of [ten new heroes](../ten-new-heroes/). Not scheduled. Numbers are first versions.

> A wandering sage of the high passes who moves people where they need to be: friends out of danger, enemies into it.

| | |
|---|---|
| Role | Melee support: warden |
| Damage type | Air (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire +10 · Frost 0 · Nature +5 · Lightning -5 · Physical -15 · Air +25 |
| Spell colours | Sky white / pale teal / saffron |
| Base stats | 630 HP · 30 damage · 1 range (melee) · 1.1 attacks/s · 6.7 speed · 340 mana |
| New mechanic | **Swapping places** |

## The new mechanic: swapping places

Wren **swaps places** with another hero: both are moved to where the other one stood, at the same moment. With an ally, it pulls them out of a fight and puts Wren, the sturdier of the two, in their spot. With an enemy, it drags them into her team and puts her where they were.

Pulls and pushes already exist (Hook, Vortex, Air's push), but they move one unit a little. A swap moves two units fully, and the choice of who goes where is the whole skill.

## Passive: Still Mind
Allied heroes within **6m** of her (and Wren herself) are under crowd control **20% shorter**: stuns, roots, slows, taunts, silence and Chill all end sooner.

## Signature (Q): Changing Winds
Swaps places with a hero within **7m**, ally or enemy.
- **An enemy** takes damage and is **slowed 30%** for 1.5s after the swap.
- **An ally** gets a **shield** for 3s after the swap.

It takes her damage type and look, and sells back for its full price.

| Rank | Damage (enemy) | Shield (ally) | Cooldown | Mana |
|---|---|---|---|---|
| 1 | 50 | 60 | 12s | 50 |
| 2 | 70 | 80 | 11.5s | 52 |
| 3 | 90 | 100 | 11s | 54 |
| 4 | 110 | 120 | 10.5s | 56 |
| 5 | 130 | 140 | 10s | 58 |

## Ultimates (R, chosen at level 6)

### A: Second Wind
A gust of fresh air round her (8m): allied heroes heal for a part of their **missing** health and move **30% faster** for 3s.

| Rank | Heal (of missing health) | Cooldown | Mana |
|---|---|---|---|
| 1 | 15% | 90s | 100 |
| 2 | 20% | 80s | 100 |
| 3 | 25% | 70s | 100 |

### B: Whirling Kick
A spinning kick round her (3m): damage, and every enemy is **pushed 3m** away from her and **stunned 0.5s** where it lands. Peels divers off her carry.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 100 | 70s | 80 |
| 2 | 150 | 60s | 80 |
| 3 | 200 | 50s | 80 |

### C: Tempest
*Shared by Air, melee heroes.* Winds rage round her for 4s (3.5m), hitting everything near her **twice a second** and **slowing it 30%**.

| Rank | Damage per hit | Cooldown | Mana |
|---|---|---|---|
| 1 | 35 | 70s | 80 |
| 2 | 50 | 60s | 80 |
| 3 | 65 | 50s | 80 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **Still Mind 30% shorter** (instead of 20%) or **Still Mind out to 9m**.
- Level 16: **Changing Winds out to 9m** or **+150 max health**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Second Wind | +5% heal · or · -15% cooldown | +1.5s speed · or · -25% cooldown |
| B, Whirling Kick | +1m push · or · -15% cooldown | +0.25s stun · or · -25% cooldown |
| C, Tempest | +1s · or · +20% damage | +25% radius · or · +30% damage |

## Playstyle
Stays near her carry and shortens every stun thrown at the team. When a diver lands on the carry, she swaps the carry out and takes the hits herself, or Whirling Kicks the diver away. When the enemy carry stands too far forward, she swaps it into her own team.

**Good against:** dives and crowd control (Halvard, Dagna, Nyx, Ilsa). **Weak against:** poke from range (Sable, Mirela, Brann), where there is nothing to swap away from. A swap into the enemy team is a risk: she ends up where the enemy was.

## What it needs in the game
- **Swap:** a server-side move of two units at once (a zero-time `Leap` for each, or a direct teleport), with NavMesh checks so neither ends up inside a wall; synced positions on clients, and a short wind streak between the two spots.
- `StillMindPassive` in `Scripts/Heroes/`: an aura that sets a crowd-control duration multiplier on allies; `Stun`, `Root`, `Slow`, `Taunt`, `Silence` and `Chill` read it when they apply (a shared "tenacity" value on `Unit`).
- Second Wind: a `HealSpell` round her that heals by missing health plus a team haste. Whirling Kick: a `BurstSpell` round her with knockback and a stun on landing. Tempest exists.
- Bots: swap with an ally below 30% health who is being hit; swap with an enemy hero that is alone near her team; Whirling Kick when an enemy melee hero is on an ally.
