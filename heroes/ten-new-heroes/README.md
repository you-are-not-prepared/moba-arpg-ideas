# Ten new heroes (11-20)

**Status:** proposal, written 2026-12-13, for [moba-arpg-game#104](https://github.com/you-are-not-prepared/moba-arpg-game/issues/104) "10 more heroes (11-20)", part of [moba-arpg-game#103](https://github.com/you-are-not-prepared/moba-arpg-game/issues/103) "Content round 2". Not scheduled. The first part of the next content round (10 heroes, 20 spells, 30 mods, 3 maps); after that round, all heroes, old and new, get reviewed together. Numbers are first versions.

## Summary

The game has ten heroes, finished for Version 1.0 in [moba-arpg-game#47](https://github.com/you-are-not-prepared/moba-arpg-game/issues/47) (see [mvp-heroes](../mvp-heroes/)). This proposal adds ten more, following the same rules: a role of its own, a passive, a signature spell (Q), three ultimates at level 6 (two unique, one shared by base type and melee/ranged), ascension talents at 6/11/16, and **one new mechanic each** that the game doesn't have yet.

**The goals:**
- **Even damage types across 20 heroes:** today Physical ×3, Fire ×2, Lightning ×2, Air, Frost, Nature. After: Physical 4, Nature 4, Fire 3, Frost 3, Lightning 3, Air 3.
- **Melee and ranged stay even:** 5 melee and 5 ranged new heroes, so 10/10.
- **Roles the game is missing:** an engage tank, a diver, a duelist, a shapeshifter, a melee support, a cleanse support, a burst mage, a sniper, a terrain mage and a trapper.
- **Ten new mechanics** that later spells and mods can reuse: Unstoppable, tethers, two forms, return to a saved position, swapping places, an alternative resource, hold-to-charge casting, walls that block movement, hidden traps and cleansing.
- **Two new shared ultimates** for the two type/range pairs no hero has yet: Lightning melee and Nature melee.

## The roster

| Hero | Role | Melee/ranged | Base type | New mechanic | Passive | Signature (Q) | Ultimates (level 6) |
|---|---|---|---|---|---|---|---|
| [**Dagna**, Ironclad](../dagna-ironclad/) | Tank: engage | melee | Physical | **Unstoppable** (immune to crowd control) | Iron Will | Rampage | Siege Breaker · Unstoppable Force · Whirlwind |
| [**Halvard**, Stormhammer](../halvard-stormhammer/) | Diver | melee | Lightning | **Tethers** that stun if they hold | Live Wire | Storm Hammer | High Voltage · Storm Anchor · **Stormbreak** (new shared) |
| [**Fen**, Wildheart](../fen-wildheart/) | Bruiser: shapeshifter | melee | Nature | **Two forms** (Bear and Wolf) | Wild Shape | Shift (Maul / Lunge Bite) | Primal Fury · Thornhide · **Bramble Ring** (new shared) |
| [**Eira**, Frostblade](../eira-frostblade/) | Duelist | melee | Frost | **Return to a saved position** | Cold Steel | Frostcut | Shatterpoint · Deep Winter · Frost Nova |
| [**Wren**, Wind Sage](../wren-wind-sage/) | Support: warden | melee | Air | **Swapping places** | Still Mind | Changing Winds | Second Wind · Whirling Kick · Tempest |
| [**Varga**, Pyromancer](../varga-pyromancer/) | Mage: burst | ranged | Fire | **A resource other than mana** (Fervor) | Burnout | Flare | Supernova · Wildfire · Meteor |
| [**Sable**, Skyhunter](../sable-skyhunter/) | Sniper | ranged | Air | **Hold to charge** a spell | Steady Aim | Long Draw | Horizon Shot · Updraft · Cyclone |
| [**Mirela**, Rimeshaper](../mirela-rimeshaper/) | Mage: terrain control | ranged | Frost | **Walls that block movement** | Cold Front | Ice Wall | Frozen Ring · Glacier · Blizzard |
| [**Ottar**, Snarewright](../ottar-snarewright/) | Trapper | ranged | Nature | **Hidden traps** | Snare Mastery | Briar Trap | Killing Field · Deadfall · Overgrowth |
| [**Calla**, Bloomcaller](../calla-bloomcaller/) | Support: enchanter | ranged | Nature | **Cleanse** (removes crowd control) | Renewal | Purifying Bloom | Garden of Dawn · Petal Storm · Overgrowth |

## All twenty by role

A team of three still builds round a frontline, a fighter and range or support, but now with a real choice in each slot.

| Slot | Heroes |
|---|---|
| Frontline | Torvald (protector), Ilsa (control), **Dagna** (engage) |
| Fighters | Oren (bruiser), **Fen** (bruiser, forms), **Halvard** (diver), **Eira** (duelist), Nyx (assassin), Thessa (skirmisher) |
| Support | Maela (healer), **Calla** (cleanse, shields), **Wren** (melee, repositioning) |
| Range | Kael (marksman), **Sable** (sniper), Vesh (control mage), **Mirela** (terrain mage), Corvin (sustained mage), **Varga** (burst mage), Brann (artillery), **Ottar** (trapper) |

## Damage types after

| Type | Melee | Ranged | Total |
|---|---|---|---|
| Physical | Torvald, Nyx, **Dagna** | Kael | 4 |
| Fire | Oren | Brann, **Varga** | 3 |
| Frost | Ilsa, **Eira** | **Mirela** | 3 |
| Nature | **Fen** | Maela, **Ottar**, **Calla** | 4 |
| Lightning | **Halvard** | Vesh, Corvin | 3 |
| Air | Thessa, **Wren** | **Sable** | 3 |

Every type/range pair now has at least one hero, so every shared ultimate is in use, including Cyclone and Blizzard (kept for a future ranged hero in [mvp-heroes](../mvp-heroes/#new-shared-ultimates)).

## Base stats and resistances

Inside the two bands from [mvp-heroes](../mvp-heroes/#base-stats-and-resistances) (melee 590-740 health, ranged 550-600 and 5.5-6.5 range).

| Hero | Health | Damage | Range | Attacks/s | Speed | Mana |
|---|---|---|---|---|---|---|
| Dagna | 720 | 31 | 1 | 0.95 | 6.5 | 300 |
| Halvard | 650 | 33 | 1 | 1.1 | 6.7 | 300 |
| Fen | 660 | 33 | 1 | 1.1 | 6.6 | 300 |
| Eira | 610 | 35 | 1 | 1.2 | 6.7 | 300 |
| Wren | 630 | 30 | 1 | 1.1 | 6.7 | 340 |
| Varga | 560 | 27 | 5.5 | 1.05 | 6.5 | none (Fervor) |
| Sable | 550 | 32 | 6.5 | 1.0 | 6.5 | 300 |
| Mirela | 560 | 26 | 5.5 | 1.0 | 6.4 | 400 |
| Ottar | 580 | 30 | 6 | 1.1 | 6.5 | 320 |
| Calla | 570 | 25 | 5.5 | 1.0 | 6.6 | 420 |

**Resistances** follow the existing pattern: **+25** on the base type, **-15** on the type that beats it in the [hexagon](../../game-mechanics/spell-affinity/) (Fire > Frost > Nature > Lightning > Physical > Air > Fire), and small pluses and minuses elsewhere, adding up to +10 to +25. Each hero page has its own line.

## New shared ultimates

| Lightning, melee: **Stormbreak** | Nature, melee: **Bramble Ring** |
|---|---|
| Slams the ground round the hero (3.5m): damage and a **0.75s stun**, then static stays on the ground for 3s and arcs to enemies inside twice a second. | A ring of thorns round the hero (radius 4m) for 4s. Enemies who **cross the ring** (in or out) take damage and are **rooted 1s**, once per enemy. |

| Rank | Stormbreak damage / arc | Bramble Ring damage | Cooldown | Mana |
|---|---|---|---|---|
| 1 | 120 / 15 | 80 | 70s | 80 |
| 2 | 180 / 22 | 120 | 60s | 80 |
| 3 | 240 / 30 | 160 | 50s | 80 |

They take the hero's look, like the other shared ultimates.

## The new mechanics as building blocks

Each mechanic is made for one hero first, then is free for the 20 new spells and 30 new mods in the same round.

| Mechanic | Hero | Could later become |
|---|---|---|
| **Unstoppable:** no stuns, roots, slows, taunts, silences, pushes or pulls; damage still lands | Dagna | a mod for dashes ("Unstoppable while dashing"), a shop spell |
| **Tether:** a line to an enemy that does something if it holds for a time, snaps beyond a range | Halvard | a shop spell (a leash that stuns), a mod on projectiles |
| **Recast:** a spell that can be cast a second time within a few seconds to do its second part | Halvard, Eira | many future spells; a general piece in `AbilityCaster` |
| **Two forms:** a passive state that changes the stats and what the signature does | Fen | future shapeshifters |
| **Return to a saved position** | Eira | a mod for dashes ("Return") |
| **Swap places** with a unit | Wren | a shop spell |
| **Fervor:** a resource that builds as you cast and locks you out at the top | Varga | other resources (rage, energy) for future heroes |
| **Hold to charge:** press to start, release to cast; longer holds hit harder and further | Sable | shop spells, a mod ("Charged") |
| **Walls** that block movement for a few seconds | Mirela | a shop spell, map objectives |
| **Hidden traps** that wait for an enemy to step on them | Ottar | a shop spell, a mod that turns ground spells into traps |
| **Cleanse:** removes crowd control and damage over time from an ally | Calla | a shop spell, a mod on heals and shields |

## How they meet each other

Several mechanics answer each other, on purpose, so the new heroes counter old ones and each other:

- **Crowd control vs. its answers:** Dagna's Unstoppable and Calla's cleanse both answer stuns, roots, Chill, silence and taunts (Ilsa, Nyx, Torvald, Halvard, Ottar). Unstoppable prevents it for a moment; cleanse removes it afterwards.
- **Halvard's tether** is broken by distance: Thessa's dashes, Sable's Updraft, Eira's return, Wren swapping an ally away. Unstoppable ignores its stun.
- **Mirela's walls** stop walking, not dashes and leaps (open question 3), so they catch Torvald, Dagna on foot and fleeing enemies, but not Thessa or Nyx.
- **Ottar's traps** are found by walking close to them; Dagna's Unstoppable ignores their root but not their damage.
- **Healing:** Calla adds a second support, so the next mods might want an anti-heal effect (wither) as an answer to Maela, Calla, Oren's Cauterize and Bloodthirst.

## Assumed for now

- **Capsules** for bodies, like the first ten; forms, afterimages, walls, traps and turrets are simple shapes in the hero's colours.
- **Bots** play every new hero; each mechanic needs a case in `BotBrain` (listed on each page).
- **Game server:** every mechanic runs on the server; clients get what they need to show it (forms, tethers, Fervor, the draw, walls, traps for their own team).
- **Talents** keep the generated names ("Empowered X") unless a talent needs its own, as with the first ten.
- **Codex:** each hero gets its Codex page like the others.

## Open questions

1. **Numbers:** everything is a first version.
2. **Fervor and mods:** Varga has no mana, so "Efficient" (35% less mana) would mean 35% less Fervor. Is that right, or should Efficient not fit her?
3. **Mirela's walls:** do they block dashes and leaps, projectiles or sight? The proposal says no to all three for now (walking only).
4. **Ottar's traps:** do creeps trigger them? The proposal says heroes and monsters only.
5. **Calla's cleanse:** does it remove ultimate stuns too (Glacial Prison, Time Stop)? The proposal says yes, everything but damage already dealt.
6. **Names:** all ten names and titles are placeholders to argue about.

## Suggested order

Grouped by the pieces they share, so each step builds what the next one needs:

1. **Statuses:** Unstoppable (Dagna), Tether (Halvard), Cleanse (Calla), and the recast piece (Halvard, Eira).
2. **Things in the world:** walls (Mirela), traps (Ottar), swapping (Wren), afterimages (Eira).
3. **Casting and resources:** hold to charge (Sable), Fervor (Varga), forms (Fen).
4. **The two new shared ultimates,** then talents for all ten.
5. **Numbers** across all twenty heroes.
6. **Playtest** offline and on the game server, bots included.

Each step its own PR into `dev`, as with [moba-arpg-game#47](https://github.com/you-are-not-prepared/moba-arpg-game/issues/47).

## What it touches in the game

- `Editor/GameBuilder.cs`, `GameBuilder.Kits.cs`, `GameBuilder.Ascension.cs`: ten heroes, their kits, two shared ultimates, talents.
- `Scripts/Statuses/`: Unstoppable, Tether, cleanse (a way to clear every crowd control status at once).
- `Scripts/Abilities/`: recast windows and hold-to-charge in `AbilityCaster`; Fervor as a second resource; wall, trap and afterimage objects; swap.
- `Scripts/Heroes/`: a component per new passive (Iron Will, Live Wire, Wild Shape, Cold Steel, Still Mind, Burnout, Steady Aim, Cold Front, Snare Mastery, Renewal).
- `Scripts/Net/`: syncing forms, tethers, Fervor, draws, walls, traps, afterimages.
- `Scripts/Bots/BotBrain.cs`, `UI/` (Fervor bar, draw bar, form icon, recast prompt), the Codex, the backoffice hero list, the README's Heroes section and the [logic diagrams](https://github.com/you-are-not-prepared/moba-arpg-game/tree/dev/docs/logic).

## Changes since the first draft

- 2026-12-13: renamed three names that clashed with shop spell names ([twenty-more-spells](../../spells-and-mods/twenty-more-spells/)): the shared Lightning melee ultimate **Thunderclap → Stormbreak** (Thunderclap is Eruption's Lightning name), Halvard's **Overcharge → High Voltage** (Rally's Lightning name), Eira's **Winter's Edge → Deep Winter** (too close to Empower's Frost Edge).
