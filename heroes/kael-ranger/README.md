# Kael, Ranger

**Status:** in moba-arpg-game from the start: one of the original five heroes, made before the hero proposals. Written up on 2026-12-11 from the game's `dev` branch (signature spell, three ultimates and ascension as they are after the [kit rework](../../game-mechanics/hero-kit-rework/)). Numbers are first versions to tune.

> Floods the lane with projectiles and pins enemies down from long range.

| | |
|---|---|
| Role | Ranged marksman: poke and pick |
| Damage type | Physical (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire -5% · Frost -5% · Nature +15% · Lightning -10% · Physical +25% · Air +5% |
| Spell colours | Green / light green / grey |
| Base stats | 560 HP · 32 damage · 6.5 range · 1.25 attacks/s · 6.6 speed · 300 mana |

## Passive: Split Shot
Every **projectile spell** he casts fires **1 extra projectile**. It works with any projectile spell from the shop (Bolt, Lance...), not only his own.

## Signature (Q): Piercing Shot
A long arrow that flies **through every enemy** in its path (16m). It takes his damage type and look, and sells back for its full price.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 60 | 5s | 30 |
| 2 | 85 | 4.5s | 32 |
| 3 | 110 | 4s | 34 |
| 4 | 135 | 3.5s | 36 |
| 5 | 160 | 3s | 38 |

## Ultimates (R, chosen at level 6)

### A: Skybreaker Arrow
A huge arrow that flies 32m across the map, **piercing and stunning (1.5s)** every enemy it passes.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 200 | 60s | 100 |
| 2 | 300 | 50s | 100 |
| 3 | 400 | 40s | 100 |

### B: Hawk Eye
For a few seconds he sees further and shoots faster: **+2 attack range** and **+40% attack speed**.

| Rank | Duration | Cooldown | Mana |
|---|---|---|---|
| 1 | 6s | 70s | 80 |
| 2 | 7s | 60s | 80 |
| 3 | 8s | 50s | 80 |

### C: Arrow Storm
*Shared by Physical, ranged heroes.* A storm of arrows falls on a wide area (4m, up to 11m away) after 0.8s: heavy damage and a **25% slow** for 1.5s.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 180 | 80s | 100 |
| 2 | 260 | 70s | 100 |
| 3 | 340 | 60s | 100 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **spells +10% damage** or **+15% attack speed**.
- Level 16: **+1 more projectile on every projectile spell** or **spells +20% damage**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Skybreaker Arrow | stun +0.5s · or · +20% damage | +30% damage · or · -25% cooldown |
| B, Hawk Eye | +1s · or · -15% cooldown | +2s · or · -25% cooldown |
| C, Arrow Storm | +20% radius · or · +20% damage | +25% radius · or · +30% damage |

## Playstyle
Stays at the back and wins the lane with arrows: every shop projectile spell is worth more to him than to anyone else. Weak when caught; Hawk Eye turns him into a sustained-damage carry, Skybreaker Arrow into a long-range catcher.

## How it's built (moba-arpg-game)
- The hero, passive and stats: `GameBuilder.Heroes()` in `Assets/_Project/Editor/GameBuilder.cs`. `ExtraProjectiles = 1` on the hero (the projectile spells read it). Piercing Shot is a `ProjectileSpell` with `pierce`; Skybreaker Arrow too, with a stun; Hawk Eye is a `BuffSpell`.
- Signature and ultimates: `Editor/GameBuilder.Kits.cs` (and `GameBuilder.cs` for the original ultimates); ascension: `Editor/GameBuilder.Ascension.cs`.
