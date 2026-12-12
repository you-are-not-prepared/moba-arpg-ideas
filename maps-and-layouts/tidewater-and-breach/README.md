# Two new maps: Tidewater and Breach

**Status:** idea, not scheduled. Proposed 2026-12-12, after the three Version 1.0 layouts ([mvp-layouts](../mvp-layouts/), game#50). Shapes, timers and numbers are first versions to change.

## Summary

The game has three maps, each with its own shape: **Classic** (3 lanes and a river), **Zones** (2 lanes through four elements) and **Delve** (1 lane down a cave). This proposal adds two more, and **each one brings a map mechanic that changes the map during the match**:

| | Tidewater | Breach |
|---|---|---|
| **In one line** | Two shore lanes round a lagoon; at low tide sandbars rise across it | Three lanes; mid runs through a walled ruined city whose cracked walls heroes can break |
| **Lanes** | 2 | 3 |
| **Feels like** | The **open** map: water blocks walking but not sight, so you see (and poke) across it | The **closed** map: tight streets and alleys, then holes in the walls where the team chose to make them |
| **Changes** | Back and forth, on a timer: the tide | Once and for good, by the players: broken walls stay broken |
| **Objectives** | Guardian, 2 Shrines, Essence Shards (only at low tide) | Reliquary, Juggernaut, Essence Shards |
| **Look** | Tropical lagoon: sand, palms, turquoise water, driftwood bridges, noon sun | Sandstone ruin: dust, terracotta roofs, broken arches, a warm dusk |

Both keep what every map has now: **140 × 140m, 3v3**, two towers per lane per team, bases with a rim wall, walls from data that block sight, brush, jungle camps, the five [objectives](../mvp-objectives/) and code-made props. Together the two use all five objectives.

## How it works today

Code links point at the game repo's `dev` branch as of 2026-12-12.

- **Maps are data:** each map is a `LayoutSpec` in `GameBuilder.Layouts()` ([`Editor/GameBuilder.cs`](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/Assets/_Project/Editor/GameBuilder.cs)): lanes, walls, strips (river, paths), brush, camps, lighting, props, objective spots. **Rebuild All Scenes** builds the scene from it, NavMesh included.
- **Nothing on a map changes during a match:** walls, water and paths are fixed when the scene is built. The objectives come and go, but the ground stays the same.
- **Teams:** Blue and Red, plus `Team.Neutral` for monsters (`Scripts/Unit.cs`). Matches are 3v3 (`MatchSettings.TeamSize`).

So most of both maps is new data in the same shape as the three maps today. **The new code is the two mechanics:** the tide and breakable walls.

## Tidewater

![Tidewater at high and low tide](plan-tidewater.png)

| | |
|---|---|
| **Bases** | South (Blue) and north (Red) |
| **Lanes** | 2: **West** and **East**, along the shores round the lagoon |
| **The lagoon** | Fills the middle. **Deep water blocks walking but not sight, spells or attacks**: from the shore you can see the other side and hit what's in range, but not walk there. |
| **Bridges** | Up all match: one from each base straight to the **Guardian's** islet in the centre (the "mid"), and one from each lane to its **Shrine** islet |
| **The tide** | Low tide every **2:00**, for **40s**, first at **1:00**. Four **sandbars** rise: one across each corner of the lagoon (shore to bridge), and one from each shrine islet to the centre. |
| **Jungle** | The shore between the lanes and the lagoon: one camp near each base corner (4), rocks and brush along the beach |
| **Objectives** | **Guardian** on the centre islet. **Two Shrines** (gold and XP) on islets off the West and East lanes. **Essence Shards** wash up on two sandbars at each low tide. |
| **Light** | Bright noon sun, short shadows, light blue sky; water sparkle (a little bloom) |

### How the tide plays

- **High tide** (most of the match): the centre is reached only by the two bridges, and each shrine only by its bridge. **Bridges are chokepoints**: 6m wide, with brush at the base end.
- **A warning 10s before** low tide (banner, sound, the water starts pulling back), like the shard warning today.
- **Low tide:** the sandbars open new routes. You can cut from your lane to the centre, from a shrine to the Guardian, or flank a fight on the bridge. Shards appear on the two corner sandbars, so **low tide is the moment to move**.
- **The water comes back in 3s:** heroes still on a sandbar are **washed to the nearest dry ground** (pushed, not hurt), and shards nobody picked up are gone. Getting caught means losing your position, not your life.
- Creeps never use sandbars; they stay on their lanes.

### Why

Today the map never changes, so routes are learned once. The tide gives Tidewater a **rhythm**: quiet poking across the water, then a 40s window where everything opens. Teams plan around the clock, and it rewards map awareness, like the shards already do.

## Breach

![Breach at the start and late in a match](plan-breach.png)

| | |
|---|---|
| **Bases** | West (Blue) and east (Red), as on Zones |
| **Lanes** | 3: **North** and **South** round the outskirts, and **Mid** straight through the city's main street |
| **The city** | A walled square in the centre (60 × 60m). **Gates** where the mid street enters (west and east); the north and south walls are solid. Inside: the plaza, ruined houses with alleys between them, the **vault** (north) and the **armoury** (south). |
| **Cracked walls** | **Six**: three in the north wall, three in the south wall (marked orange). Heroes can break them; once broken they stay open all match. |
| **The outskirts** | Between the city wall and the outer lanes: a camp in each corner (4), rocks, and brush outside each cracked wall |
| **Objectives** | **Reliquary** in the vault. **Juggernaut** in the armoury (an old siege golem). **Essence Shards** in the outskirts, north and south. |
| **Light** | Low warm dusk sun from the west, long shadows; braziers in the city |

### How breaking walls plays

- **At the start the city is sealed:** the only ways in are the mid street's gates. The Reliquary and the Juggernaut are reached from the plaza, so **whoever holds mid holds both**.
- **A cracked wall** has **1200 health** and takes damage only from heroes and their summons (attacks and spells, like a tower). Creeps and towers ignore it. It doesn't regenerate.
- **When it breaks** (after a short rumble and dust), it becomes rubble: the gap is walkable and lets sight through, **for the rest of the match**.
- **Which walls to break is the team's choice:** the side ones open a shortcut from an outer lane into the city's alleys; the middle ones open the vault or the armoury **straight from the outskirts**, so the Reliquary or the Juggernaut can be taken without going through mid. Breaking one helps both teams, so where (and when) matters.
- **Shown** on the minimap: cracked walls, and the gap once broken.

### Why

Every map today is the same at minute 20 as at minute 1. On Breach **the players reshape the map**: an early game about holding the mid street, a late game with paths the teams made themselves. It also gives heroes with strong single-target damage something to do between fights.

## Assumed for now

- **Sizes:** 140 × 140m, lanes 10m wide, bases 13m, as on the three maps today. Two towers per lane per team at the usual spots (on Breach the inner mid tower stands just inside the city gate).
- **Objective timers** as on the other maps, except Tidewater's shards, which follow the tide instead of their own timer.
- **Tide:** first low tide 1:00, then every 2:00; 40s low; 10s warning; 3s for the water to come back.
- **Cracked walls:** 1200 health, about what a tower has (1500) minus a bit; hero damage only.
- **Bots:** on Tidewater they use sandbars only when they will be off before the water returns; on Breach they don't break walls on their own at first (a later improvement).
- **Camps:** 4 per map, the same camp as on Classic and Zones (two monsters, 300 health and 15 damage each).
- The game server builds the same scenes, and the tide and the walls sync to clients like units do.

## Open questions

1. **Both maps, or one first?** Breach is less new code (a wall is close to a unit with health); Tidewater needs moving ground.
2. **Tidewater: timing.** Is 40s every 2:00 the right rhythm, and should shards follow the tide or keep their own timer?
3. **Tidewater: water and sight.** Seeing (and hitting) across the water is the map's identity. Too strong for ranged heroes?
4. **Breach: how many cracked walls,** and should the middle ones (vault and armoury) need more health than the side ones?
5. **Breach: do walls ever repair?** The proposal says no; a repair after a few minutes is an option if late games get too open.
6. **Names:** Tidewater and Breach are working names.
7. **Where they go:** in the map pool with the three maps, or in a rotation (some maps each week)?

## Suggested order

1. **Breach**, layout first: the city, walls, houses, lanes and objectives as data (no new code), then **breakable walls** (a neutral unit with health whose NavMesh obstacle and sight blocker go when it dies).
2. **Tidewater**, layout first: water as a new kind of strip that blocks walking but not sight, bridges, islets. Then **the tide**: sandbars that switch on and off (NavMesh obstacles that carve while the tide is in), the warning, washing heroes ashore, shards tied to the tide.
3. **Props, art and light** for both (code-made, as on the three maps): palms, driftwood and shells on Tidewater; sandstone, terracotta and broken arches on Breach.
4. **Playtest** with bots and on the game server: the bridges, the tide's timing, which walls teams break and when.

## What it touches in the game

- `Editor/GameBuilder.cs`: two new `LayoutSpec`s; water strips that block walking but not sight; cracked walls in the layout data.
- `Editor/GameBuilder.Terrain.cs` and `GameBuilder.Props.cs`: water, bridges, islets, the city walls and houses; two new prop themes.
- New: a **tide** component (timer, sandbar obstacles on and off, the warning banner, washing heroes ashore), synced over the network.
- New: a **breakable wall** (a neutral unit with health, `UnitKind` for structures or reuse `Monster`; removes its obstacle and its sight blocker when it dies).
- `Scripts/FogOfWar.cs`: sandbars and broken walls change what blocks sight during the match.
- `Scripts/Objectives/`: shards on Tidewater spawn with the tide.
- `Bots/BotBrain.cs`: the tide (get off the sandbar in time), bridges, and later breaking walls.
- `UI/Minimap.cs`: the tide and broken walls drawn as they change.

## Pictures

[`make.py`](make.py) draws both plans with the helpers from [`../mvp-layouts/make.py`](../mvp-layouts/make.py), so they look like the three maps' plans. Change the data at the top of `tidewater()` or `breach()` and run it again.
