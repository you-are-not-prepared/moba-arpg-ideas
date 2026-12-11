# MVP map objectives (5)

**Status:** agreed 2026-12-11 (see [Decided](#decided-2026-12-11)), to be built in moba-arpg-game for [moba-arpg-game#51](https://github.com/you-are-not-prepared/moba-arpg-game/issues/51) "5 map objective types" in the Version 1.0 - MVP milestone. Numbers and placements are first versions to tune. The [assumptions](#assumed-for-now) below are there so building can start; change any of them.

## Decided (2026-12-11)

- **These five objectives.**
- **Shrines on Zones give the zone's own buff** instead of gold and XP: four shrines, one in each zone. This gives the Zones layout its zone modifiers. Shrines on the other maps give gold and XP.
- **The Reliquary offers each hero a pick of 1 of 3 mods**, free, instead of a token for the next mod.
- **Matches last about 25 minutes**; the timers below are set for that.

## Summary

Five kinds of objective that give teams something to fight over besides lanes and towers. **Each one asks a different question of the team:**

| # | Objective | Kind | The question it asks | Reward |
|---|---|---|---|---|
| 1 | **Essence Shards** | Pickups | Who rotates to the spot first? | A 30s personal buff |
| 2 | **Shrines** | Capture zones | Can you stand your ground? | Gold and XP for as long as you hold it (on Zones: the zone's buff) |
| 3 | **Juggernaut** | Neutral, then an ally | Do you take it now or keep farming? | It fights for you, pushing a lane |
| 4 | **Reliquary** | Guarded vault | Can you clear it before they collapse on you? | Gold and a free mod of their choice for each hero |
| 5 | **Guardian** | Neutral boss | Is the enemy team weak enough to risk it? | A strong 2-minute team buff |

They come in that order during a match: shards from the first minute, shrines soon after, the Juggernaut and Reliquary in the mid game, and the Guardian as the late-game prize. **Not every map has all five:** each layout gets three or four that suit its shape, so the maps play differently.

**The Reliquary is the ARPG one:** its reward feeds buildcrafting (a free mod) rather than raw stats.

## How it works today

Code links point at the game repo's `dev` branch as of 2026-12-11.

- **No objectives yet.** The map has lanes, towers (1500 health, 85 damage), cores, creep waves every 25s and fountains. The only neutral-looking things are the rocks.
- **Two teams only:** `Team { Blue, Red }` and `UnitKind { Hero, Creep, Tower, Core }` in `Scripts/Unit.cs`. Anything that fights both teams needs a third side.
- **Rewards:** a kill pays its `goldBounty` and `xpBounty` to the hero who lands the last hit (heroes 300 gold / 200 XP, towers 150 / 100, creeps 14-21 / 30-60). Everyone also earns 1 gold per second. Heroes start with about 720 health.
- **Maps** are 140 × 140m, built by `GameBuilder.Layouts()`:
  - **Classic:** 3 lanes, jungle of rocks between them, cores in opposite corners.
  - **Zones:** 2 lanes bending through four zones around an open centre.
  - **Delve:** 1 lane down a mine shaft to the "deep core" and back up, rock walls everywhere.
- **Pieces to reuse:** `TimedBuff` (stat buffs), `Shield`, `GroundZone` and the spell warning materials (for telegraphed attacks), `FogOfWar`, the minimap, and `NetworkUnit` (any unit with it syncs to game-server clients).

## The objectives

### 1. Essence Shards (pickups)

Glowing shards appear at two spots. Walk over one to pick it up.

| | |
|---|---|
| **First spawn** | 1:00, then every 1:30 (a shard that isn't picked up stays) |
| **Kinds** | In a fixed rotation, both spots the same kind: **Haste** (+30% movement speed), **Might** (+20% damage), **Renewal** (35% of health and mana back over 5s), **Aegis** (a 150 + 15 per level shield) |
| **Duration** | 30s (Renewal: 5s) |
| **Shown** | Minimap icon and a 10s warning before each spawn |

Small and frequent: they reward map awareness and give the early game something to move for.

### 2. Shrines (capture zones)

A stone circle (4m radius). Stand in it with no enemy hero inside to capture it.

| | |
|---|---|
| **Unlocks** | 2:00 |
| **Capture time** | 8s with one hero, 6s with two, 5s with three. Taking a shrine the enemy holds takes twice as long (it has to be neutralised first). |
| **Contested** | Heroes of both teams inside: progress pauses |
| **While held** | Each hero on the team: +1 gold and +2 XP per second. The shrine reveals 12m around it. |
| **Shown** | Shrine coloured by owner, a capture bar above it, minimap icon in the owner's colour |

A slow, steady income that pulls fights to fixed places. Shrines never respawn or reset; they change hands.

**On Zones,** the four shrines stand in the four zones, and each gives every hero on the team that holds it the zone's buff instead of gold and XP. A team holding several gets all of their buffs.

| Zone | Where | Buff while held |
|---|---|---|
| **Ember** (Fire) | (-28, -32), Blue's side | +8% damage |
| **Grove** (Nature) | (-28, 32), Blue's side | +4 health per second |
| **Frost** | (28, -32), Red's side | +8% damage reduction |
| **Storm** (Lightning) | (28, 32), Red's side | +8% movement speed |

Each team starts next to two shrines and has to take the other two from the enemy's side. (Two of the zones are called Fork and Volley in the game today; they become Grove and Storm.)

### 3. Juggernaut (neutral, then an ally)

A huge stone brute in a pit. Killing it wakes it up on your side.

| | |
|---|---|
| **First spawn** | 4:00, then 5:00 after it falls (as an ally or a neutral) |
| **As a neutral** | 3500 health, 90 Physical damage per hit (1 per second), and every 6s a **Slam**: 1s warning circle (3m), then 120 damage and a 0.75s stun |
| **Reward** | 100 gold and 100 XP to every hero on the killing team |
| **Then** | It rises as the team's ally and walks the nearest lane: 3000 health, 60 damage to units, **180 to towers and the core**. It ignores heroes unless they hit it. It stays until it's killed. |

A tempo objective: taking it buys a strong push, but it costs the team time and health.

### 4. Reliquary (guarded vault)

A sealed vault watched by three **Vault Keepers**.

| | |
|---|---|
| **First spawn** | 5:00, then 6:00 after it's opened |
| **Keepers** | 3 × 900 health, 45 damage (two melee, one ranged). They fight together: hit one and all three come. |
| **Opening** | When the keepers are dead, a hero channels 3s at the vault (damage interrupts it) |
| **Reward** | Every hero on the team: 150 gold and a **pick of 1 of 3 mods**, free |
| **Shown** | Minimap icon; the vault glows while it can be opened |

**The pick:** each hero gets their own three, drawn at random from the mods that fit at least one of the spells they have equipped (all mods if none fit), no duplicates. A small panel in the HUD shows them; the hero picks one whenever they like, and it goes into the inventory (the pick waits while the inventory is full). Bots pick the first. This is the only random thing in the objectives.

### 5. Guardian (neutral boss)

The strongest thing on the map, meant for a team that has the upper hand.

| | |
|---|---|
| **First spawn** | 8:00, then 6:00 after it dies |
| **Stats** | 7000 health, 140 Physical damage per hit (0.8 per second) |
| **Abilities** | **Cleave:** 1.2s warning cone (6m, 90°), then 200 damage. **Shockwave:** when 2+ heroes are within 8m, every 10s: 120 damage and a 2m push. **Enrage** below 30% health: 25% faster attacks. |
| **Reward** | 150 gold and 200 XP to every hero on the killing team, and **Guardian's Blessing** for 2:00: +15% damage, +15% damage reduction, +5 health per second. The blessing is lost on death. |
| **Shown** | Minimap icon, a timer in the HUD, and a match-wide announcement when it dies |

A comeback is still possible: the blessing ends on death, so a good fight against a blessed team takes it away.

## Where they go

Positions are first guesses on today's layouts and get fixed in the scenes. Every spot is fair: the same distance from both cores, or in mirrored pairs. Changes to the layouts themselves (pits, side chambers) go with [moba-arpg-game#50](https://github.com/you-are-not-prepared/moba-arpg-game/issues/50).

![Objective placement on the three maps](placement.png)

| Map | Shards | Shrines | Juggernaut | Reliquary | Guardian |
|---|---|---|---|---|---|
| **Classic** | (-10, 10), (10, -10), by the mid lane | (-40, 40), (40, -40), in the jungle near the side lanes' corners | (24, -24), bottom jungle | — | (-24, 24), top jungle |
| **Zones** | (0, 42), (0, -42), off the two lanes | One in each zone: (-28, ±32), (28, ±32), with the zone's buff | — | — | (0, 0), the open centre |
| **Delve** | (-24, -14), (24, -14), alcoves off the shaft | (0, -52), the deep core | (0, -64), a pit below the deep core | (0, 8), a chamber between the arms | — |

Every objective is on at least two maps except the Reliquary, which suits Delve's chambers best.

## Assumed for now

1. **A third side, Neutral.** Neutrals fight whoever hits them. They don't attack first, towers and creeps ignore them, and they don't count toward the win.
2. **Leash and reset:** a neutral pulled more than 12m from home, or left without a target for 4s, walks back and heals to full.
3. **Team rewards go to the team that lands the last hit** (or captures, or opens). Every hero on that team gets the full amount, dead or alive, wherever they are.
4. **No randomness** except the Reliquary's mod pick: shard kinds rotate in a fixed order, and the Juggernaut walks the nearest lane.
5. **Timers are set for matches of about 25 minutes** (decided). A `TestObjectiveTimers` switch (like `TestPrices`) spawns everything within the first minute for testing.
6. **Bots take part with simple rules:** they pick up shards and capture shrines near their lane, and take the Juggernaut, Reliquary and Guardian only when two or more of them are there and no enemy hero is close.
7. **Neutrals have no damage type affinity:** they take every type normally, and they deal Physical.
8. **Match history** records objective takes (who, what, when) the same way it records kills, so the end screen and the backoffice can show them.

## Building blocks

What the game needs before the objectives themselves:

1. **The Neutral team** in `Unit.cs`: `IsEnemyOf`, targeting (towers and creeps skip neutrals), fog of war (neutrals show like other units), and bounties that pay a whole team.
2. **Neutral AI:** a home spot, leash, reset with regen, group aggro (the Keepers), and telegraphed attacks drawn with the warning materials.
3. **Objective spawner:** timers per map, announcements in the HUD ("Blue took the Guardian"), minimap icons with a countdown.
4. **Capture zone:** progress, contesting and ownership, decided on the server and synced to clients.
5. **Pickups:** a spawn spot that gives a buff on touch.
6. **The mod pick:** a HUD panel with three choices, decided on the server.
7. **Network:** neutrals use `NetworkUnit`; shrine progress, pickups and announcements go through `NetworkMatch`.
8. **Bots:** `BotBrain` goals for objectives.

## Open questions

- **Juggernaut's lane:** the nearest one, or the one the killing team picks?
- **Should the Guardian get a damage type** (and with it a weakness), changing every time it respawns?
- **Should every map have all five** instead of three or four each?

## Suggested order

1. Building blocks 1-3 (neutral team, neutral AI, spawner), with the **Juggernaut** as the first objective, since it tests all three.
2. **Guardian** and **Reliquary** (more neutral AI: abilities, group aggro, channel).
3. **Shrines** (capture zone) and **Essence Shards** (pickups).
4. Placement on the three layouts, bots, match history, the game server.

## What it touches in the game

- `Scripts/Unit.cs` (the Neutral team), `TowerAI`, `CreepAI`, `HeroController` targeting, `FogOfWar`.
- New: neutral AI, objective spawner, capture zone and pickup components (likely `Scripts/Objectives/`).
- `GameBuilder.Layouts()`: objective spots per layout, prefabs for the neutrals, shrines and shards.
- `UI/Hud` and `UI/Minimap`: timers, announcements, icons.
- `Net/NetworkMatch`, `NetworkUnit`: syncing.
- `Bots/BotBrain`, match recording (`Online/MatchReporter`), and the backend and backoffice if objective takes are recorded.
- The game README's map section.
