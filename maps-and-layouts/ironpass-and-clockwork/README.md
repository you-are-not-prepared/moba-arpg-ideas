# Two more maps: Ironpass and Clockwork

**Status:** built 2026-12-17 for [moba-arpg-game#121](https://github.com/you-are-not-prepared/moba-arpg-game/issues/121) and in the game's `dev` branch ([#122](https://github.com/you-are-not-prepared/moba-arpg-game/pull/122)); not in a release yet. Shapes, timers and numbers are first versions. These two bring the map pool to 10.

## Summary

| | Ironpass | Clockwork |
|---|---|---|
| **In one line** | 2 lanes round a mountain pass; push a **War Cart** along the railway to shell the enemy's towers | 1 lane through a brass machine; **levers** swap which **gates** are open |
| **Lanes** | 2 | 1 |
| **Feels like** | A tug of war in the middle, while the lanes go on without you | A fight over the doors: is the boss open to mid, or is there a way round? |
| **Changes** | By the players, back and forth: where the cart is | By the players, back and forth: which set of gates is open |
| **Objectives** | War Cart, 2 Shrines, Essence Shards | Guardian, Reliquary, Essence Shards |
| **Look** | Snow, slate, conifers, falling snow, cold morning light | Brass walls, gears, boilers, steam, warm lamplight |

Both are 140 × 140m, 3v3, with two towers per lane per team, like every map. The game had no snow map and no indoor map besides Delve.

**The pool after this:** 1 lane (Delve, Skyreach, Clockwork), 2 lanes (Zones, Tidewater, Frontier, Ironpass), 3 lanes (Classic, Breach, Gloamwood).

## Ironpass

![Ironpass from above](ironpass.png)

| | |
|---|---|
| **Bases** | West (Blue) and east (Red) |
| **Lanes** | North and south, round the pass, closest to the middle at the centre |
| **The railway** | Straight between the bases through a rocky cutting, with gaps at the middle and on each side of it |
| **Shrines** | North and south of the middle, beside the cutting |
| **Essence Shards** | Behind the lanes, at the north and south edges |
| **Camps** | 4, between the cutting and the lanes |

### The War Cart

- On the rails from **3:00**. Stand within **5m** with no enemy hero there to push it toward the enemy's end: **1.2 / 1.5 / 1.8m a second** with one, two or three heroes.
- **Both teams there:** it stands still. **Nobody for 8s:** it rolls back to the middle at 0.6m a second.
- **At the enemy's end** (34m from the middle): 35% off the first standing tower of **each** lane, or 15% off the core once no tower is left. 75 gold and 75 XP for every hero on the team. The next cart comes 3:00 later.

**Why:** the other objectives are won in one fight at one place. The cart moves, so the fight for it moves too, and it ends in front of somebody's base. Pushing it alone takes about 28 seconds from the middle, which is long enough for the other team to see it on the minimap and come.

## Clockwork

![Clockwork from above](clockwork.png)

| | |
|---|---|
| **Bases** | South (Blue) and north (Red) |
| **Lane** | One, straight through the great hall, with a rotunda at mid |
| **Chambers** | The Guardian's to the west, the Reliquary's to the east |
| **Galleries** | From each base round the back to both chambers |
| **Essence Shards** | Between mid and each hall gate |
| **Camps** | 8: in the workshops between lane and gallery, and in the boiler rooms at the corners |

### Gates and levers

| | Gallery gates open (the start) | Hall gates open |
|---|---|---|
| **The chambers open to** | the galleries | the middle of the lane |
| **The way round the lane** | open: gallery to gallery in 44m | shut: 118m, through the lane |
| **Mid to the Guardian** | 77m | 36m |

- **Levers** at mid from **1:30**, one on each side of the lane. Stand still for **2.5s**, not attacking, with no enemy hero there. The gates turn **3s** later, and both levers lock for **40s**.
- **Shut gates** block walking and sight. Nobody is ever shut in: every room has a way out in both states, and whoever stands in a closing gate is pushed clear.

**Why:** Breach's walls open once, for good. Clockwork's gates are a decision the teams keep taking back from each other. Opening the hall makes the bosses easy to reach, for both teams, and takes away the flank.

## As built

Two rules were added during testing, both so a player who stops playing can't win an objective by standing there:

- **Heroes walk through the War Cart.** It first pushed heroes out of its way, so a hero standing in front was pushed along and kept the cart moving all the way to the enemy's end. Now a hero who stops is left behind, and the cart stops 5m past them.
- **One pull per stay at a lever.** Whoever was at a lever when it swapped the gates has to step off before they can pull it again. Otherwise a hero left at it would swap the gates every time they unlock.

## Open questions

1. **War Cart: 35% off two towers.** Two deliveries take 70% off both outer towers. Too much, or worth the effort?
2. **War Cart: three pushers leave both lanes empty.** Is that the trade it should be?
3. **Levers: 40s locked.** Is that long enough to take the Reliquary or the Guardian before the other team can shut the hall?
4. **Clockwork: eight camps** next to one lane is a lot of gold and XP. Four?
5. **Names:** Ironpass and Clockwork are working names. The ids are stored in match history, so a rename is easiest before the maps are released.

## Pictures

[`make.py`](make.py) draws both on top of the game's own map pictures (`map-ironpass.png`, `map-clockwork.png`). Blue's base is blue and Red's is red; the green (Ironpass) and white (Clockwork) patches are brush. After a map changes, copy its picture over again and run the script.
