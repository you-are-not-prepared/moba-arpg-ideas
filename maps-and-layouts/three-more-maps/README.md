# Three more maps: Gloamwood, Frontier and Skyreach

**Status:** proposal, written 2026-12-13, for [moba-arpg-game#107](https://github.com/you-are-not-prepared/moba-arpg-game/issues/107) "3 more maps", part of [moba-arpg-game#103](https://github.com/you-are-not-prepared/moba-arpg-game/issues/103) "Content round 2". Not scheduled. The last part of the round (10 heroes, 20 spells, 30 mods, 3 maps); everything is reviewed together now that the round is written. Shapes, timers and numbers are first versions.

## Summary

The game has five maps: **Classic** (3 lanes, a river), **Zones** (2 lanes, four elements), **Delve** (1 lane down a cave), **Tidewater** (2 shore lanes, a tide) and **Breach** (3 lanes, a walled city with breakable walls). This proposal adds three more. Like Tidewater and Breach, **each one brings a mechanic of its own**:

| | Gloamwood | Frontier | Skyreach |
|---|---|---|---|
| **In one line** | 3 lanes through a dark forest; at **night** sight shrinks to what the lanterns light | 2 lanes round open steppe; **outposts** to capture that shoot, see, and take you there from base | 1 lane across floating islands; **wind currents** carry heroes to the islands off the lane |
| **Lanes** | 3 | 2 | 1 |
| **Feels like** | The **hidden** map: ambushes, brush, traps, wards | The **wide** map: long sightlines, map control, rotations | The **vertical** map: one narrow lane, and everything else is a jump away |
| **Changes** | On a clock, for everyone: day and night | By the players, back and forth: who holds which outpost | Never: the currents are fixed, but they decide every route |
| **Objectives** | 2 Shrines, Essence Shards (at nightfall) | Juggernaut, Essence Shards | Guardian, Reliquary |
| **Look** | Old forest: moss, huge trunks, lanterns, moonlight and wisps | Steppe: tall grass, wagon roads, timber palisades, a wide sky | Sky islands: white stone, grass tops, clouds below, high sun |

All three keep what every map has: **140 × 140m, 3v3**, two towers per lane per team, bases with a rim wall, walls from data, brush, jungle camps, code-made props. Together they use all five [objectives](../mvp-objectives/).

**After this the map pool has 8:** 1 lane (Delve, Skyreach), 2 lanes (Zones, Tidewater, Frontier), 3 lanes (Classic, Breach, Gloamwood).

## How it works today

Code links point at the game repo's `dev` branch as of 2026-12-13.

- **Maps are data:** a `LayoutSpec` per map in `GameBuilder.Layouts()` ([`Editor/GameBuilder.cs`](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/Assets/_Project/Editor/GameBuilder.cs)), plus a file per map with its own mechanic (`GameBuilder.Breach.cs`, `GameBuilder.Tidewater.cs`). **Rebuild All Scenes** builds the scenes, NavMesh included.
- **Maps that change:** Tidewater's tide (sandbars as carving NavMesh obstacles, `Scripts/Objectives/Tide.cs`) and Breach's cracked walls (`Scripts/Objectives/CrackedWall.cs`).
- **Sight:** heroes see **14.4m**, creeps 9m, towers 12m (`GameBuilder.HeroSight` and friends); walls block it (`Scripts/Vision.cs`, `FogOfWar.cs`). Shrines already reveal 12m round them for the team that holds them.
- **Shrines** are capture zones: stand in a 4m circle with no enemy inside (8s alone, 5s with three). Frontier's outposts build on that.

## Gloamwood

![Gloamwood by day and by night](plan-gloamwood.png)

| | |
|---|---|
| **Bases** | South (Blue) and north (Red) |
| **Lanes** | 3: **West** and **East** round the edge of the wood, and **Mid**, a winding road through it (the same S-bend for both teams) |
| **The wood** | Thick stands of old trees as walls (they block walking and sight), lots of brush, four jungle camps |
| **Day and night** | Day **2:30**, night **1:30**, starting with day. 10s of dusk and dawn between, with a banner. |
| **Lanterns** | 6 along each lane, 18 in all. Each lights a **6m** circle at night. |
| **Objectives** | **Two Shrines** (gold and XP) in clearings west and east of mid. **Essence Shards** appear at two spots at **each nightfall** instead of their own timer. |
| **Light** | Dappled green day; blue moonlight and warm lanterns by night; wisps drifting in the trees |

### How the night plays

- **At night every unit sees 60% as far** (heroes 14.4m → 8.6m). Towers and cores keep their full sight, so lanes near towers stay safe.
- **Lantern light:** a unit standing in a lantern's light can be seen from full day distance. Lanes are lit; the wood between them is dark. Walking the lane at night is safe and visible; walking the wood is hidden and risky.
- **Dousing:** a hero can put a lantern out with **3 attacks**; it stays dark for 60s, then relights. Dousing the lanterns near the enemy's jungle entrance sets up an ambush.
- **Night camps:** jungle camps give **50% more gold and XP** at night, and hit 25% harder.
- **Shards at nightfall** make the start of the night the moment to move.

### Why

Every map so far shows the same amount of the world all match. Gloamwood has a rhythm like Tidewater's, but about **information** instead of ground: by day it plays like a normal three-lane map; at night it belongs to the heroes who like the dark (Nyx's Ambush, Ottar's traps, Vanish) and to teams who placed Sentry wards (which keep their full sight at night).

## Frontier

![Frontier at the start and mid-match](plan-frontier.png)

| | |
|---|---|
| **Bases** | South-west (Blue) and north-east (Red), as on Classic |
| **Lanes** | 2: **Top** and **Bottom** round the edge. No mid lane: the middle is open steppe. |
| **The steppe** | Low rock ridges, tall grass (brush), four jungle camps. Wide open: long sightlines, few walls. |
| **Outposts** | **Four** timber forts: two on the anti-diagonal (as far from both bases) and one forward of each base. Neutral at the start, open from **2:00**. |
| **Objectives** | **Juggernaut** in the centre. **Essence Shards** in the two far corners. |
| **Light** | Late afternoon, long golden light, a big sky |

### How outposts play

- **Capturing** works like a Shrine: stand in its 4m ring with no enemy hero inside (8s alone, 6s with two, 5s with three; twice as long to take one the enemy holds).
- **A held outpost:**
  - **shoots** enemy heroes and creeps within 6m (about half a tower's shot), including enemies trying to capture it, so taking one back needs a team or a tank;
  - **sees** 12m round it;
  - is a **waygate**: a hero standing in their own base can channel **3s** to **teleport** to an outpost their team holds (20s cooldown per hero).
- Outposts **can't be destroyed** and give **no gold**; their value is position.
- **Shown:** outposts in the owner's colour on the minimap, with a capture bar.

### Why

Lanes decide most of a MOBA's map. Frontier makes **the space between the lanes** the prize: with no mid lane, the team that holds outposts gets back to fights faster, sees more and fights under its own guns. It's a map about rotating, splitting up and regrouping, and it pulls fights to five fixed places (four outposts and the Juggernaut).

## Skyreach

![Skyreach on foot and with the wind currents](plan-skyreach.png)

| | |
|---|---|
| **Bases** | West (Blue) and east (Red), each on its own big island |
| **Lane** | 1: a chain of **bridges and small islands** from base to base |
| **Islands** | Off the lane: **two jungle islands** per team (with a camp each), joined to their base by a walkway; the **Guardian's island** north of mid and the **Reliquary's island** south of mid, joined to nothing |
| **Open sky** | Between the islands. **Nobody walks, falls or is pushed into it**: it blocks movement like a wall, but not sight, spells or attacks. |
| **Wind currents** | **Ten**, both ways: mid ↔ Guardian, mid ↔ Reliquary, the lane islands ↔ the jungle islands, each jungle island ↔ the Guardian's or the Reliquary's island |
| **Objectives** | **Guardian** on the north island, **Reliquary** on the south island |
| **Brush** | **Cloud banks** on the lane and the objective islands |
| **Light** | High bright sun, clouds drifting below, wind streaks |

### How the currents play

- **Riding:** step into a current's ring (2m); after **0.3s** the wind carries you along a fixed arc to the ring on the other island in **1.2s**. In flight you can't act, but you can be hit.
- **Landing is shown:** the landing ring glows for **0.5s** before you arrive, for anyone who can see it. Waiting at a landing ring is a real ambush, and riding into one is a real risk.
- **No falling:** forced movement (pushes, pulls, Hook, Latch, knockbacks) stops at the edge of an island. Leaps and blinks can't cross the open sky either (the shortest gap is 12m).
- **The lane** is the only way between the bases on foot, so it's narrow and fights there are head-on. Everything else (jungle, Guardian, Reliquary) is **a ride away**, and every ride is a commitment.
- **Bots** use the currents as NavMesh links.

### Why

Delve is the one-lane map in a closed cave. Skyreach is a one-lane map that's **open**: you can see everything across the gaps, but getting there takes a decision. It makes **position and timing** the skill: who takes the current first, who waits at the landing, who's left on the lane when the Guardian fight starts.

## How the maps meet this round's heroes, spells and mods

- **Gloamwood:** Sentry wards keep full sight at night and are worth most here; Nyx's Ambush, Ottar's traps and Vanish are strongest in the dark wood; Marking (a mod) and Kael's marks reveal through the night; Varga, Mirela and other casters standing in lantern light are easy to see.
- **Frontier:** Mirela's walls across an outpost's ring stop a capture; Wren swaps an enemy out of the ring; Unstoppable doesn't help against the outpost's shots (they're damage), so capturing under fire wants Spiked Guard, shields or Soul Link; Sable and Kael love the long sightlines; Rigged traps in a ring catch the next capturer.
- **Skyreach:** Halvard's tether snaps when the target rides a current (more than 6m away); Eira's snap-back and the Return mod do cross the sky (they go back to a saved spot), the one quick way back from a bad ride; Ottar's traps and Rigged areas on landing rings; Mirela's walls on the lane block the only path; Blink and Leap Slam can't cross gaps.

## Assumed for now

- **Sizes:** 140 × 140m, lanes 10m wide, bases 13m, two towers per lane per team, as on the other maps.
- **Objective timers** as on the other maps, except Gloamwood's shards (at nightfall) and Frontier's outposts (2:00, like Shrines).
- **Gloamwood:** day 2:30, night 1:30, 60% sight at night, towers and cores keep full sight, lanterns 6m, 3 attacks to douse, 60s dark; camps +50% at night.
- **Frontier:** outposts capture like Shrines, shoot for about half a tower, see 12m, teleport after a 3s channel with a 20s cooldown.
- **Skyreach:** 10 currents, 0.3s to start, 1.2s in the air, 0.5s landing warning; gaps at least 12m.
- **Bots:** follow the day (stay on lit lanes at night unless chasing), capture outposts when their lane is quiet, use currents as NavMesh links.
- The game server builds the same scenes; night, lanterns, outposts and riders sync to clients like the tide and the walls do.

## Open questions

1. **All three, or one first?** Skyreach is the least new code (currents are leaps along a fixed path); Gloamwood touches vision everywhere; Frontier needs capture, a turret and teleports.
2. **Gloamwood: how dark?** 60% sight at night, and should Sentry wards really keep full sight?
3. **Gloamwood: dousing lanterns.** Fun, or one thing too many?
4. **Frontier: teleport.** Is a teleport from base too much map control, or the point of the map? A version without it: outposts only shoot and see.
5. **Frontier: no mid lane.** Two lanes round a big open middle: does it leave too much empty space at 3v3?
6. **Skyreach: one lane.** Should there be a second, narrow walkway between the jungle islands of the two teams, for a way round?
7. **Names:** Gloamwood, Frontier and Skyreach are working names.

## Suggested order

1. **Skyreach:** layout first (islands, lane bridges, walkways, open sky as a movement blocker that doesn't block sight), then the **currents** (a ride along a fixed arc on `Leap`, NavMesh links for bots, landing warnings).
2. **Frontier:** layout first (steppe, two lanes, rocks, grass), then **outposts** (the Shrine's capture, a turret like Brann's on a fixed spot, sight, the base teleport with a channel and the minimap click).
3. **Gloamwood:** layout first (the wood, three lanes, lanterns), then **day and night** (a match clock, a sight multiplier in `Vision`, light sources that change it, lantern dousing, night camps, shards at nightfall, the lighting change).
4. **Props, art and light** for all three (code-made): huge trunks, lanterns and wisps; palisades and wagons; white stone, arches and clouds.
5. **Playtest** with bots and on the game server.

## What it touches in the game

- `Editor/GameBuilder.cs`: three new `LayoutSpec`s; a file per map for its mechanic (`GameBuilder.Gloamwood.cs`, `GameBuilder.Frontier.cs`, `GameBuilder.Skyreach.cs`).
- `Editor/GameBuilder.Terrain.cs` and `GameBuilder.Props.cs`: forest, steppe and sky islands; three new prop themes; a sky backdrop for Skyreach.
- New: a **day and night** component (match clock, sight multiplier, lantern light sources, dousing), a **sight multiplier** and **light sources** in `Vision.cs` / `FogOfWar.cs`.
- New: **outposts** (capture from `Shrine`, a fixed turret from `Turret`, a waygate teleport channel), synced to clients; a minimap click to teleport.
- New: **wind currents** (a ride along a fixed path, a landing warning, NavMesh links), and "open sky" as a new kind of strip that blocks movement but not sight (like Tidewater's water).
- `Scripts/Objectives/`: shards at nightfall on Gloamwood.
- `Bots/BotBrain.cs`: night behaviour, outposts, currents.
- `UI/Minimap.cs`: night, outposts, currents. The map list in the menu, the backoffice's map filter ([backoffice#27](https://github.com/you-are-not-prepared/moba-arpg-backoffice/issues/27) did the same for Breach and Tidewater), match history, the Codex, the game repo's map skill.

## Pictures

[`make.py`](make.py) draws the three plans with the helpers from [`../mvp-layouts/make.py`](../mvp-layouts/make.py), so they look like the other maps' plans. Change the data in `gloamwood()`, `frontier()` or `skyreach()` and run it again.
