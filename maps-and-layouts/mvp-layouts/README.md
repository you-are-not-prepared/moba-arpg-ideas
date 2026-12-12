# MVP map layouts (3)

**Status:** agreed 2026-12-11 (see [Decided](#decided-2026-12-11)), to be built in moba-arpg-game for [moba-arpg-game#50](https://github.com/you-are-not-prepared/moba-arpg-game/issues/50) "3 complete map layouts" in the Version 1.0 - MVP milestone. Shapes, sizes, numbers and looks are first versions to change. The [assumptions](#assumed-for-now) below are there so building can start; change any of them.

## Decided (2026-12-11)

- **Art: option A** (changed from C on 2026-12-12). GameBuilder builds everything from data, the props too: low-poly trees, rocks, crystals, pillars, stalagmites and braziers made in code. No outside models for now; packs can come later.
- **Brush is in**, on Classic and Zones.
- **Jungle camps are in**: small neutral camps that give gold and XP.
- **Walls and cliffs block sight** on every map.

## Summary

The game has three layouts, **Classic**, **Zones** and **Delve**, and they already play: lanes, towers, bases, creeps and all five [map objectives](../mvp-objectives/). But they are placeholders. The ground is flat, the lanes are strips, the zones are coloured discs, and the jungle is cubes scattered at random. game#50 asks for finished designs: lanes, zones and paths, bases and spawn points, final art and lighting, room for the objectives, and tested in real matches.

**The proposal keeps the three maps and their ideas, and replaces everything placeholder:**
- **Terrain is designed, not random:** walls and cliffs placed from data, forming jungle rooms, paths and chokepoints. Every map is fair: mirrored for the two teams.
- **Every map gets its own identity:** Classic is the river map, Zones the map of four elements, Delve the cave.
- **Art and lighting** give each map its own look, with one shared standard for readability.

Each map keeps the objectives it has now, in the same places.

## How it works today

Code links point at the game repo's `dev` branch as of 2026-12-11.

| Classic | Zones | Delve |
|---|---|---|
| ![Classic today](today-classic.png) | ![Zones today](today-zones.png) | ![Delve today](today-delve.png) |

- **Built by code:** `GameBuilder.Layouts()` ([`Editor/GameBuilder.cs`](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/Assets/_Project/Editor/GameBuilder.cs)) describes each layout as data, and **Rebuild All Scenes** builds the scene from it: the ground, the lanes, the towers, the bases, the NavMesh, the objective spots.
- **Size:** every map is 140 × 140m. Lanes are 10m wide.
- **Ground:** a flat plane in one colour per map; lanes are strips; zones and objective pits are flat discs.
- **Jungle:** cubes of random size at random spots (seeded, so a rebuild puts them back in the same place), kept off the lanes, bases and objective clearings. On Delve there are so many that they form the shaft's walls.
- **Bases:** a coloured disc (13m) with the core, the shop and the fountain. Nothing marks the edge.
- **Towers:** two per lane per team, at a sixth and a third of the way along the lane. The inner ones guard the core.
- **Vision:** fog of war is sight circles around allies. Rocks don't block sight, and there is nothing to hide in.
- **Lighting:** one sun, Unity's default sky light, no post-processing. All materials are flat colours.
- **Matches:** 3v3. The minimap draws the lanes.

## What every map gets

### 1. Designed terrain
- **Walls and cliffs** placed from data in the layout, like the lanes are now: ridges that split the jungle into rooms, with gaps as the ways in. They block movement (NavMesh) and **block sight**, so a wall is somewhere to hide behind.
- **Small props** (stones, roots, crystals) only decorate: they don't block movement or sight, so they can't snag a hero.
- **Fair:** each map is designed for one team's half (or quarter) and mirrored.
- **Paths:** jungle routes are clear from above: worn ground between the rooms.

### 2. Brush
Patches of tall grass on Classic and Zones (Delve has walls and darkness instead). A unit inside brush is hidden from enemies outside it, unless an enemy is inside the same patch or close by. Brush goes at the ways into the jungle and next to the objectives, so ambushes are possible but can be expected.

### 3. Jungle camps
Small groups of neutral monsters in the jungle rooms (the dashed circles on the plans), on Classic and Zones. They give the jungle something to do when no objective is up. Delve has none: its side chambers are the objectives.

### 4. Bases
- A raised plaza with a **rim wall** and openings where the lanes (and, on Zones, the middle path) leave.
- The core at the back, the shop and the fountain inside, and the hero spawn facing out.
- Team colour on the plaza and banners, so you always know whose base it is.

### 5. Art
A stylised low-poly look, the same across the three maps, each map with its own palette and props. GameBuilder places everything and makes the props in code (see [the art options](#art-options)).

### 6. Lighting
Each map gets its own light: the sun's direction and colour, a sky and ambient colour, fog, and a post-processing profile (colour grading, a little bloom for glowing things). Shadows stay on. Delve adds local lights (torches, crystals).

### 7. Readability rules
- **Blue and red are only for teams.** No map uses them for decoration.
- **Objectives stand out:** glow and a clear silhouette, and their pits are lighter than the ground around them.
- **Walls look like walls:** taller than a hero, with a clear top edge from the game's camera angle. Floor decoration stays flat.
- **Spell warnings stay readable** on every ground colour.

### 8. Minimap
Drawn from the map's own layout: walls, river, paths and zones, not only the lanes.

## The three maps

### Classic: the river map

![Classic proposal](plan-classic.png)

| | |
|---|---|
| **Lanes** | 3 (top, mid, bottom), as now |
| **The idea** | A **river** runs corner to corner across the middle, through every objective: the two shard pits beside mid, the Guardian (top side) and the Juggernaut (bottom side), and a shrine at each end. Whoever controls the river controls the objectives. |
| **Jungle** | Four quarters, one per team on each side of mid. Each has **two rooms**: one near the base, one toward the river, with gaps in the walls as the ways in. Brush at the entrances and beside the river. |
| **Look** | Temperate forest: green grass, brown earth lanes, grey stone cliffs, trees. A clear blue river with stones. |
| **Light** | Warm afternoon sun, soft blue shadows. |
| **Objectives** | As now: shards (-10, 10) and (10, -10), shrines (-40, 40) and (40, -40), Juggernaut (24, -24), Guardian (-24, 24). |

### Zones: four elements

![Zones proposal](plan-zones.png)

| | |
|---|---|
| **Lanes** | 2 (north, south), as now |
| **The idea** | Each lane passes through two **zones**, one per team's half, and each zone has its own element, its own look and the shrine that gives its buff. A **middle path** runs from each base through the inner jungle to the Guardian in the centre arena. |
| **Zones** | **Ember** (south-west): black rock, glowing cracks, ash. **Grove** (north-west): trees, moss, flowers. **Frost** (south-east): snow, ice, pale blue light. **Storm** (north-east): dark stone pillars, purple sky light, flashes. The ground between zones blends from one to the other. |
| **Jungle** | The inner jungle between the lanes, on both sides of the middle path. The outer jungle behind each zone, with a path from the zone to the shard pit at the map's edge. |
| **Light** | Neutral daylight; each zone adds its own coloured light and particles (embers, leaves, snow, sparks). |
| **Objectives** | As now: shards (0, ±42), the four zone shrines (±28, ±32), the Guardian (0, 0). |

### Delve: the cave

![Delve proposal](plan-delve.png)

| | |
|---|---|
| **Lanes** | 1, as now: down the shaft to the deep core and back up |
| **The idea** | **Solid rock everywhere**, with the shaft, the chambers and the tunnels carved out of it. The fights happen in narrow spaces. |
| **Chambers** | The **deep core** at the bottom (the shrine), the **Juggernaut's** den below it, two **shard alcoves** off the shaft, and the **Reliquary** chamber in the middle. |
| **Tunnels** | Two short tunnels from the shaft to the Reliquary, and a **back way** from each base to it: the only way to reach the middle without walking the lane. |
| **Look** | A mine: dark stone, wooden supports, rails along the shaft, glowing crystals in the deep. |
| **Light** | Dark. A dim cold ambient light, warm torches along the shaft and tunnels, bright crystals at the deep core and the Reliquary. The deeper you go, the colder the light. |
| **Objectives** | As now: shards (±24, -14), shrine (0, -52), Juggernaut (0, -63), Reliquary (0, 8). |

## Art options

| | Option | Good | Less good |
|---|---|---|---|
| **A** | **Built by GameBuilder:** low-poly meshes made in code (cliffs, rocks, trees, crystals), as everything is now | Everything stays generated from data and rebuilds in one click; no outside assets or licences | Code-made props look simple; trees and torches take work to look good |
| **B** | **Free low-poly packs** (licence CC0, free to use in a commercial game, e.g. Kenney, Quaternius, KayKit; to check each pack) placed by hand in the scenes | The best look for the least work | Hand-placed scenes stop being rebuildable from data; mixing packs looks patchy |
| **C** | **Both: GameBuilder places everything, packs supply the props** | Terrain, walls and lanes stay generated from data; trees, rocks and torches come from a pack (imported once into `Assets/_Project/Art`, with their licence) | One pack (or one style) per kind of prop, picked with care |

**Decided: A** (2026-12-12; C was picked first, then dropped: models don't matter for now). Everything stays data and rebuilds in one click, with no licences to track. C stays open for later.

## Assumed for now

- **Map size** stays 140 × 140m, and **matches stay 3v3**.
- **Towers** stay two per lane per team, at the same spots.
- **Objective spots** stay where they are.
- **Brush:** a unit in brush is seen by enemies only from inside the same patch or within 3m of it. Attacking or casting from brush shows the attacker for 1.5s. Towers don't see into brush.
- **Camps:** two monsters per camp (300 health and 15 damage each, built 2026-12-11; 500 and 25 was too much for a hero before level 3) that fight together: hitting one provokes both. One camp in each jungle room on Classic (8); on Zones one in the outer jungle beside each zone (4). First at 1:00, back 1:30 after cleared. The hero who lands the last hit gets 35 gold and 60 XP per monster, like a creep kill. Monsters leash back to their camp like the objectives' neutrals do.
- **Bots** take camps near them when there's no enemy hero around, and treat brush like fog: they don't see into it.
- **Props** are made in code and stand on wall tops (or are small enough to walk over: grass tufts, pebbles), so they never change the NavMesh or sight. Classic: trees and rocks. Zones: each zone's own (Grove trees, Ember glowing crystals and dark rock, Frost snowy pines and ice, Storm stone pillars and violet crystals). Delve: stalagmites, braziers at the torches, glowing crystals by the deep core and the Reliquary.
- The game server runs the same scenes, so the NavMesh, sight, brush and camps all work there the same way.

## Open questions

1. **Any changes** to the shapes on the plans: lanes, rooms, the river, the middle path, Delve's back tunnels.
2. **Camp numbers** and how many camps: the [assumptions](#assumed-for-now) are a first guess.
3. **Models from packs** (option C) later, if the code-made props aren't enough.

## Suggested order

1. **Shared pieces:** walls and cliffs from data, sight blocked by walls, brush, jungle camps, bases with rim walls, per-map lighting and post-processing, the minimap drawn from the layout.
2. **Classic** terrain, then its art and light.
3. **Zones**, then **Delve**, the same way.
4. **Playtest** each map in real matches (bots and the game server): paths, chokepoints, fairness, frame rate.

## What it touches in the game

- `Editor/GameBuilder.cs`: layouts get walls, paths, brush, a river, lighting; the rocks scatter goes; the scene builder places props and sets up lighting.
- `Scripts/FogOfWar.cs`: sight blocked by walls (and brush).
- `UI/Minimap.cs`: draws the layout.
- `Scripts/Objectives/`: jungle camps (neutral monsters with `NeutralAI`, spawned and timed like the objectives).
- `Bots/BotBrain.cs`: camps, and brush hiding enemies.
- New: `Assets/_Project/Art` (props and their licences), materials and post-processing profiles per map.
