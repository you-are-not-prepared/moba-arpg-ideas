# Fen, Wildheart

**Status:** proposal, 2026-12-13, part of [ten new heroes](../ten-new-heroes/). Not scheduled. Numbers are first versions.

> A wild warrior of the deep woods who fights as a bear or a wolf, and changes when the fight turns.

| | |
|---|---|
| Role | Melee bruiser: shapeshifter |
| Damage type | Nature (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire -10 · Frost -15 · Nature +25 · Lightning +10 · Physical +5 · Air 0 |
| Spell colours | Moss green / bark brown / amber |
| Base stats | 660 HP · 33 damage · 1 range (melee) · 1.1 attacks/s · 6.6 speed · 300 mana |
| New mechanic | **Two forms** |

## The new mechanic: two forms

Fen is always in one of two **forms**, and his signature spell does something different in each. Casting it **switches** him to the other form. The form changes his stats and his look, not his shop spells: W and E work the same in both.

It gives one hero two rhythms: the Bear soaks and slows, the Wolf chases and bites, and the switch itself is part of every combo.

## Passive: Wild Shape

| | Bear | Wolf |
|---|---|---|
| Look | Wider capsule, bark brown | Slimmer capsule, moss green, lower |
| Bonus | Takes **15% less damage**, heals **1% of max health per second** in a fight | **+25% attack speed**, **+10% speed** |
| Cost | 10% slower | Takes 10% more damage |

He starts the match as a Bear. Changing form is free, but he can't change again for 4s (the Shift cooldown already covers this at low ranks).

## Signature (Q): Shift
What it does depends on his form, and it always switches him to the other one afterwards. It takes his damage type and look, and sells back for its full price.

- **Bear: Maul.** Slams the ground in front of him (a 2.5m cone): damage and a **30% slow** for 1.5s. Then he becomes a Wolf.
- **Wolf: Lunge Bite.** Dashes up to 4m to an enemy and bites: damage and a **0.75s root**. Then he becomes a Bear.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 55 | 7s | 35 |
| 2 | 80 | 6.5s | 37 |
| 3 | 105 | 6s | 39 |
| 4 | 130 | 5.5s | 41 |
| 5 | 155 | 5s | 43 |

## Ultimates (R, chosen at level 6)

### A: Primal Fury
For 8s he is **both** forms at once (both bonuses, neither cost), and Shift costs no mana, has a 2s cooldown and does both parts: Lunge Bite, then Maul where he lands.

| Rank | Duration | Cooldown | Mana |
|---|---|---|---|
| 1 | 8s | 90s | 80 |
| 2 | 8s | 80s | 80 |
| 3 | 8s | 70s | 80 |

### B: Thornhide
Thorns burst from his hide for 5s: every enemy attack on him deals Nature damage **back to the attacker**, and he heals for what the thorns deal. Turns him into a wall the enemy carry can't hit.

| Rank | Damage back per attack | Cooldown | Mana |
|---|---|---|---|
| 1 | 25 | 70s | 80 |
| 2 | 35 | 60s | 80 |
| 3 | 45 | 50s | 80 |

### C: Bramble Ring
*New, shared by Nature, melee heroes.* A ring of thorns round the hero (radius 4m) for 4s. Enemies who **cross the ring** (in or out) take damage and are **rooted 1s**, once per enemy.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 80 | 70s | 80 |
| 2 | 120 | 60s | 80 |
| 3 | 160 | 50s | 80 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **Bear takes 20% less damage** (instead of 15%) or **Wolf +35% attack speed** (instead of 25%).
- Level 16: **change form again after 2s** (instead of 4s) or **+150 max health**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Primal Fury | +2s · or · -15% cooldown | +3s · or · -25% cooldown |
| B, Thornhide | +1s · or · +30% thorn damage | +2s · or · +50% thorn damage |
| C, Bramble Ring | +0.25s root · or · +20% damage | +25% radius · or · +30% damage |

## Playstyle
Walks into the lane as a Bear, Mauls to slow, turns Wolf and chews through the slowed target, then Lunge Bites to root it and is a Bear again just as the enemy hits back. The loop is the hero: a good Fen is always in the form the moment needs.

**Good against:** melee fighters who trade up close (Oren, Nyx, Eira). **Weak against:** range and kiting (Kael, Sable, Mirela's walls between him and his target), and getting caught as a Wolf.

## What it needs in the game
- `WildShapePassive` in `Scripts/Heroes/`: the form state, its stat changes (damage taken, regeneration, attack speed, speed), synced to clients for the look and the HUD form icon.
- A **form-dependent spell**: one slot holding two definitions (Maul: a `MeleeSpell` cone with a slow; Lunge Bite: a lunging `MeleeSpell` with a root) and switching form after the cast. `AbilityCaster` already swaps definitions in some places; this needs a clean "variant by state" piece.
- Primal Fury: a `BuffSpell` that sets both forms. Thornhide: a `BuffSpell` with damage back on attacks (new: thorns, a small on-attacked hook). Bramble Ring: a ring `GroundZone` that triggers on crossing the edge.
- The capsule's look per form (scale and colour), like Ambush's dim.
- Bots: Maul when an enemy is in the cone, Lunge Bite on a hero within 4m, Thornhide when focused by an attacker.
