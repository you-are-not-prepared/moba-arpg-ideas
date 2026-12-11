# Vesh, Chronomancer

**Status:** in moba-arpg-game from the start: one of the original five heroes, made before the hero proposals. Written up on 2026-12-11 from the game's `dev` branch (signature spell, three ultimates and ascension as they are after the [kit rework](../../game-mechanics/hero-kit-rework/)). Numbers are first versions to tune.

> Casts more often than anyone, then does it all again.

| | |
|---|---|
| Role | Ranged caster: spell spam |
| Damage type | Lightning (see [spell affinity](../../game-mechanics/spell-affinity/)) |
| Resistances | Fire +5% · Frost +5% · Nature -10% · Lightning +25% · Physical -5% · Air +10% |
| Spell colours | Purple / lilac / pale blue |
| Base stats | 580 HP · 27 damage · 5.5 range · 1.1 attacks/s · 6.5 speed · 400 mana |

## Passive: Quickened Mind
All his cooldowns are **20% shorter**.

## Signature (Q): Chrono Bolt
A bolt that explodes on the first enemy (1.5m); a hit **winds his other cooldowns forward by 1.5s**. It takes his damage type and look, and sells back for its full price.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 55 | 4s | 35 |
| 2 | 80 | 3.75s | 37 |
| 3 | 105 | 3.5s | 39 |
| 4 | 130 | 3s | 41 |
| 5 | 155 | 2.5s | 43 |

## Ultimates (R, chosen at level 6)

### A: Rewind
Instantly **resets the cooldowns of Q, W and E**.

| Rank | Cooldown | Mana |
|---|---|---|
| 1 | 70s | 80 |
| 2 | 60s | 80 |
| 3 | 50s | 80 |

### B: Time Stop
Marks an area (3m, up to 9m away): after 0.5s, **time stops** (a freeze) for every enemy inside.

| Rank | Freeze | Cooldown | Mana |
|---|---|---|---|
| 1 | 1.5s | 90s | 100 |
| 2 | 1.75s | 80s | 100 |
| 3 | 2s | 70s | 100 |

### C: Thunderstrike
*Shared by Lightning, ranged heroes.* Lightning hammers an area (3m, up to 10m away) after 0.8s, **stunning** everything in it for 1s.

| Rank | Damage | Cooldown | Mana |
|---|---|---|---|
| 1 | 170 | 80s | 100 |
| 2 | 250 | 70s | 100 |
| 3 | 330 | 60s | 100 |

## Ascension (levels 6 / 11 / 16)
Level 6 picks a path, which puts its ultimate in R. Levels 11 and 16 each offer two talents; each makes that path's ultimate stronger **and** builds on the passive. The passive parts are the same on every path:

- Level 11: **cooldowns another 5% shorter** or **+150 max mana**.
- Level 16: **cooldowns another 10% shorter** or **spells +15% damage**.

What each talent adds to the ultimate:

| Path | Level 11 (pick one) | Level 16 (pick one) |
|---|---|---|
| A, Rewind | -15% cooldown · or · -10% cooldown | -20% cooldown · or · -15% cooldown |
| B, Time Stop | stun +0.25s · or · +20% radius | stun +0.5s · or · -20% cooldown |
| C, Thunderstrike | stun +0.25s · or · +20% damage | +25% radius · or · +30% damage |

## Playstyle
Lives on cooldowns: buys spells with short cooldowns, lands Chrono Bolts to wind the rest forward, and with Rewind casts his whole kit twice in a row. The extra mana is his limit, not the cooldowns.

## How it's built (moba-arpg-game)
- The hero, passive and stats: `GameBuilder.Heroes()` in `Assets/_Project/Editor/GameBuilder.cs`. `CooldownMultiplier = 0.8` on the hero. Chrono Bolt is a `ProjectileSpell` with `cooldownRefund`; Rewind a `CooldownResetSpell`; Time Stop a `ZoneSpell` that only freezes.
- Signature and ultimates: `Editor/GameBuilder.Kits.cs` (and `GameBuilder.cs` for the original ultimates); ascension: `Editor/GameBuilder.Ascension.cs`.
