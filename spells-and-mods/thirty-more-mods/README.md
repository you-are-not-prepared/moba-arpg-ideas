# Thirty more mods (31-60)

**Status:** proposal, written 2026-12-13, for [moba-arpg-game#106](https://github.com/you-are-not-prepared/moba-arpg-game/issues/106) "30 more mods (31-60)", part of [moba-arpg-game#103](https://github.com/you-are-not-prepared/moba-arpg-game/issues/103) "Content round 2". Not scheduled. The third part of the round (10 heroes, 20 spells, 30 mods, 3 maps); everything is reviewed together once the round is written. Names and numbers are first versions.

## Summary

The shop has 30 mods ([mvp-mods](../mvp-mods/), built for [moba-arpg-game#49](https://github.com/you-are-not-prepared/moba-arpg-game/issues/49)). This proposal adds **30 more**, so there are 60. They're made for the **40 shop spells** (the first 20 plus [the 20 new ones](../twenty-more-spells/)) and the **ten new heroes** ([ten-new-heroes](../../heroes/ten-new-heroes/)).

The first 30 are mostly about **how much**: more damage, more area, more projectiles, less cooldown. The new 30 are mostly about **what else**: a projectile that comes back, an area that waits as a trap, a dash you can undo, a heal that cleanses, a hit that cuts healing or lowers a resistance. **They turn the round's new mechanics into build choices.**

**What they add:**
- **Projectiles** that come back, home in, explode, or hit harder the further they fly.
- **Areas** that hit harder in the middle, wait longer for more damage, leave slowing ground, or **lie hidden as a trap**.
- **Melee** wider swings, an empowered attack after the spell, a refund on kills.
- **A new tag, `Channel`,** for spells you channel or hold (Barrage, Surge, Sable's Long Draw and Horizon Shot): move while channelling, charge faster, can't be interrupted.
- **Answers and combos for any damaging spell:** anti-heal, reveal, a kill threshold, mana back, root on slowed targets, bonus on crowd-controlled targets, shield breaking, and **lowering the target's resistance** to your type (the first mod that plays with the [hexagon](../../game-mechanics/spell-affinity/)).
- **Crowd control and damage over time** that last longer or spread.
- **Movement** that's Unstoppable, can be undone, or has two charges.
- **Ally spells** that cleanse, speed up, or overheal into a shield.

**Split:** 4 projectile, 4 area, 3 melee, 3 channel, 8 any damaging spell, 2 crowd control and damage over time, 3 movement, 3 ally.

## How it works today

Code links point at the game repo's `dev` branch as of 2026-12-13.

- Mods are built in [`Editor/GameBuilder.Mods.cs`](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/Assets/_Project/Editor/GameBuilder.Mods.cs). A [`ModDefinition`](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/Assets/_Project/Scripts/Abilities/ModDefinition.cs) is data: its fields add up into the cast's `SpellModifiers`.
- A mod works on a spell if the spell has every `requiredTags` and none of the `excludedTags`, and, where the mod asks for it, the spell **deals damage**, is **cast at a point**, or makes **direct hits**.
- 3 sockets per slot (more with Brann's Overcharged Sockets); no mod twice in one slot.
- **Rules the first 30 set** (still apply): on-hit effects come from **direct hits only** (not damage over time, zones, chains or other mods' extra hits), **no mod triggers another mod**, **no randomness**.
- Everything costs **1 gold** while testing.

## The mods

"Hits" means direct hits. "Damaging spell" means a spell that deals damage. "Crowd control" means stun, root, slow, taunt, silence, Chill and freeze, hex, fear, blind and the tether's stun.

### Projectile (4)

| # | Mod | Does | Works with |
|---|---|---|---|
| 31 | **Rebound** | At the end of its range a projectile **flies back** to you, hitting again for 50% on the way | Bolt, Lance, Blight, Snare, Hook, Mending Wave, Barrage, Hex, Leash (not Seeker or Glaive, which already follow or return) |
| 32 | **Guided** | Projectiles **curve** gently toward the nearest enemy in front of them (up to 60° a second) | same, plus Glaive (not Seeker) |
| 33 | **Detonate** | On its first hit, a projectile also **explodes** (2m) for 40% to everything else around | damaging projectiles; not with Pierce |
| 34 | **Farshot** | Up to **30% more damage** the further the projectile has flown (full at max range) | damaging projectiles (Lance already has +40%; they add up) |

- Rebound flies back to where you are when it turns, so you can move to aim the return.
- Guided and Seeker use the same homing piece; Rebound and Glaive the same returning piece ([twenty-more-spells](../twenty-more-spells/#building-blocks)).

### Area (4)

| # | Mod | Does | Works with |
|---|---|---|---|
| 35 | **Epicentre** | Enemies in the **inner 40%** of the area take **30% more** | damaging area spells |
| 36 | **Primed** | The area goes off **0.5s later**, for **35% more** damage | damaging area spells cast at a point: Eruption, Vortex, Wither, Null Field, Blinding Flash |
| 37 | **Aftermath** | The ground the spell hit stays **slowing** (25%) for 2s | damaging area spells |
| 38 | **Rigged** | Instead of going off, the area lies **hidden as a trap** for 20s and goes off when an enemy hero steps into it (one trap per spell; casting again moves it) | area spells cast at a point: Eruption, Vortex, Wither, Null Field, Blinding Flash |

- Rigged turns any ground spell into one of Ottar's traps: same hiding rules (enemies within 1.5m see it shimmer, Sentry reveals it). The spell's cooldown starts when it's placed.
- Epicentre on Eruption: the stun centre takes 30% more too.

### Melee (3)

| # | Mod | Does | Works with |
|---|---|---|---|
| 39 | **Wide Arc** | Cones are **40° wider** | cone spells: Rend, Reap, Surge, heroes' cones (Shield Bash, Searing Strike, Maul) |
| 40 | **Follow-through** | Your next attack within 3s deals **25% of the spell's damage** as bonus type damage | damaging melee spells |
| 41 | **Relentless** | If the spell **kills an enemy hero**, half its cooldown comes back (10% for a creep) | damaging melee spells, not Reap (it already resets) |

- Wide Arc and Reach (from the first 30) stack: a wider, longer cone.

### Channel (3)

A new tag, **`Channel`**, for spells you channel or hold: Barrage, Surge, Sable's Long Draw and Horizon Shot, and any hero spell that channels.

| # | Mod | Does | Works with |
|---|---|---|---|
| 42 | **Nimble** | You can **move at 60% speed** while channelling or holding | Channel spells |
| 43 | **Quickdraw** | Channels and holds are **30% faster** (Barrage fires its 6 bolts in 0.85s, Surge charges in 0.85s) | Channel spells |
| 44 | **Focused** | Crowd control and damage **can't cancel** the channel or hold, and you take 15% less damage while channelling | Channel spells |

### Any damaging spell (8)

| # | Mod | Does | Works with |
|---|---|---|---|
| 45 | **Withering** | Hits **wither** the enemy (30% less healing, shields and lifesteal) for 3s | damaging spells with direct hits |
| 46 | **Marking** | Hits on heroes **mark** them for 3s: your team sees them through fog and brush | same |
| 47 | **Culling** | A hit that leaves an enemy hero below **6% of its max health** kills it | same |
| 48 | **Mana Leech** | Hitting a hero gives back **4% of your max mana** (once per cast) | same |
| 49 | **Pinning** | Hits on an enemy that's **already slowed** root it for 0.75s (once per enemy every 5s) | same |
| 50 | **Exploit** | **25% more damage** to enemies under crowd control | damaging spells |
| 51 | **Shieldbreaker** | Hits deal **double damage to shields** | damaging spells with direct hits |
| 52 | **Shred** | Hits lower the enemy's **resistance to your damage type** by 10 for 4s (stacks twice, to -20) | damaging spells with direct hits |

- **Shred** is the first mod about the [hexagon](../../game-mechanics/spell-affinity/): a Fire mage with Shred makes a Frost tank's -20 Fire resistance -40 for a few seconds, and makes a +25 Fire hero only +5.
- **Marking** uses Kael's mark (the reveal only, not his +12% damage).
- **Withering** is a lighter, any-spell version of the Wither spell; they don't add up (the stronger one counts).
- **Culling** counts after the hit's damage, Finisher and Physical's type effect, so it pairs with them.
- **Pinning** pairs with Crippling, Frost heroes, Aftermath and Ilsa's Chill; the 5s lock stops a permanent root.

### Crowd control and damage over time (2)

| # | Mod | Does | Works with |
|---|---|---|---|
| 53 | **Binding** | The spell's crowd control lasts **25% longer**; 10% longer cooldown | spells with crowd control: Eruption, Snare, Vortex, Sunder, Charge, Challenge, Riposte, Null Field, Hex, Leash, Latch, Leap Slam, Dread, Blinding Flash |
| 54 | **Contagion** | When an enemy dies with the spell's **damage over time** on it, the rest **jumps** to the nearest enemy within 4m | spells with damage over time: Blight (already spreads; with Contagion it jumps up to 8m), Rend, Barrage and any spell of a Fire hero (its burns), any spell with Rupture |

- Binding doesn't make Leash's tether hold longer, only its stun.

### Movement (3)

| # | Mod | Does | Works with |
|---|---|---|---|
| 55 | **Unstoppable** | You're **Unstoppable** while the spell moves you, and 0.5s after | dashes and leaps: Charge, Shadowstep, Leap Slam, Latch, Blink, and heroes' dashes (Pounce, Gale Step, Frostcut, Rampage already is) |
| 56 | **Return** | **Recast** within 2.5s to snap back to where you started (an ice-pale afterimage shows the spot) | Charge, Shadowstep, Leap Slam, Latch, Blink |
| 57 | **Twin** | The spell holds **2 charges**; each recharges on its own, 30% slower | Movement spells: Charge, Shadowstep, Leap Slam, Latch, Blink, Vanish, Purify |

- Unstoppable is Dagna's status, Return is Eira's afterimage with Halvard's recast, Twin is Thessa's spell charges.
- Return and Twin together: dash, dash again, then snap back to the first spot? The proposal says **Return takes you to where the last cast started**.

### Ally (3)

| # | Mod | Does | Works with |
|---|---|---|---|
| 58 | **Cleansing** | Heals and shields also **remove slows, roots, Chill and damage over time** (not stuns, silence, hex or fear) | Mending Wave, Ward, Lifeline, Soul Link |
| 59 | **Hastening** | Allies you heal, shield or buff move **25% faster** for 2s | Ally spells |
| 60 | **Overflow** | Healing past full health becomes a **shield** (up to 30% of the heal) for 3s | heals: Mending Wave, Lifeline, Soul Link |

- Cleansing is the light version of Calla's cleanse, so she stays the hero who removes stuns.

## The first 30 on the new spells

The first 30 mods also work on the 20 new spells where the tags fit, with these exceptions:

| Mod | On the new spells |
|---|---|
| Volley, Fork | Seeker (each extra orb homes on the same target), Glaive, Barrage (per bolt), Hex, Leash, Latch (only the first line to hit pulls you) |
| Pierce | not on Seeker (it only follows one target); Glaive already pierces |
| Chain | on Barrage, each bolt chains; Lightning's arc still doesn't chain further |
| Echo | ground spells: Wither, Null Field, Blinding Flash; not on Leap Slam (you'd have to leap again) |
| Shockwave, Implosion | Dread already moves enemies, so not on Dread |
| Prolonged | Barrage (a longer channel, same rate), Wither, Blinding Flash, Lifeline, Soul Link, Spiked Guard, Sentry, Whirl |
| Evasive | Leap Slam, Latch, Blink, Purify |
| Bolstering, Sanctuary | Lifeline, Soul Link |
| Concussive | not on Barrage (6 stuns in a row) or Whirl |

## Prices

1 gold while testing. Proposed for later, on the first 30's scale: **350** for simple trades (Epicentre, Primed, Wide Arc, Nimble, Quickdraw, Mana Leech, Hastening), **450** for most, **550** for strong ones (Rebound, Detonate, Rigged, Culling, Shred, Binding, Unstoppable, Return, Twin), **650** for Focused.

## Building blocks

| New piece | Used by | From |
|---|---|---|
| Returning projectile | Rebound | Glaive ([game#105](https://github.com/you-are-not-prepared/moba-arpg-game/issues/105)) |
| Homing | Guided | Seeker (game#105) |
| Explosion on a projectile's first hit | Detonate | `SpellExplosion` exists |
| Damage by distance | Farshot | Lance (exists) |
| Inner radius bonus, extra delay | Epicentre, Primed | Eruption's inner radius (exists) |
| A slowing zone left behind | Aftermath | `GroundZone` (exists) |
| A spell placed as a hidden trap | Rigged | Ottar's traps ([game#104](https://github.com/you-are-not-prepared/moba-arpg-game/issues/104)) |
| Cone angle multiplier | Wide Arc | small |
| Empowered next attack | Follow-through | Shadowstep (exists) |
| Kill reported to the spell | Relentless | Reap (game#105) |
| `Channel` tag, channel speed, move while channelling, uninterruptible | Nimble, Quickdraw, Focused | `Channel` (exists) and hold to charge (Sable, game#104) |
| Wither | Withering | Wither (game#105) |
| Mark from any hit | Marking | Kael's Hunter's Mark (exists) |
| Kill threshold | Culling | new, small |
| Mana on hit | Mana Leech | new, small |
| "Is slowed" and "is under crowd control" checks | Pinning, Exploit | the shared crowd-control list (game#104) |
| Shield damage multiplier | Shieldbreaker | `Shield` (exists) |
| Resistance changes over time | Shred | new: a timed modifier on `Unit` resistances |
| Crowd-control duration multiplier | Binding | every crowd-control status reads it |
| Spread on death | Contagion | Blight's spread (exists) |
| Unstoppable, recast and afterimage, charges | Unstoppable, Return, Twin | Dagna, Halvard, Eira (game#104); Thessa's charges (exist) |
| Partial cleanse, overheal shield | Cleansing, Overflow | cleanse (game#104), `Shield` |

A **"has crowd control"** property on spells (like "deals damage") is needed for Binding.

## Open questions

1. **Culling at 6%:** is a kill threshold too strong on area spells? (It only counts heroes.)
2. **Shred:** is a resistance change the right size? It's -10 per hit, -20 at most, and only for your type.
3. **Rigged:** one trap per spell, 20s. Does it make Ottar less special, or is it fine as a ground-spell-only version?
4. **Focused at 650:** uninterruptible Barrage or Long Draw might be too safe. Should it only stop damage interrupting, not stuns?
5. **Return with Twin:** back to the last start (proposed) or the first?
6. **Prices:** the same 350-650 spread as the first 30?

## Suggested order

1. **Small pieces on what exists:** Detonate, Farshot, Epicentre, Primed, Aftermath, Wide Arc, Follow-through, Marking, Culling, Mana Leech, Shieldbreaker, Hastening, Overflow.
2. **After the 20 spells** (game#105): Rebound, Guided, Relentless, Withering, Contagion, the `Channel` tag with Nimble, Quickdraw, Focused.
3. **After the ten heroes** (game#104): Rigged, Pinning, Exploit, Binding, Shred, Unstoppable, Return, Twin, Cleansing.

Each step: the mods, tooltips (`StatsText`), the "works with" checks against all 40 spells and the heroes' spells, a test offline and on the game server, and the [logic diagrams](https://github.com/you-are-not-prepared/moba-arpg-game/tree/dev/docs/logic) for mods.

## What it touches in the game

- **`Editor/GameBuilder.Mods.cs`:** the 30 mods, after the first 30 in the shop.
- **`ModDefinition` and `SpellModifiers`:** new fields (return, homing, explode, inner bonus, delay, aftermath, trap, cone angle, follow-through, kill refund, channel speed and movement, uninterruptible, wither, mark, cull, mana, pin, exploit, shield damage, shred, crowd-control length, spread, unstoppable, return, charges, cleanse, ally haste, overheal), and their tooltips.
- **`SpellTags`:** `Channel`; a "has crowd control" property on spells.
- **Spells:** every spell reads the modifiers it supports.
- **`Unit`:** timed resistance changes (Shred).
- **`AbilityCaster`:** charges and recasts from mods (Twin, Return), channel speed.
- **Game server:** traps and afterimages from mods reach clients the same way as Ottar's and Eira's.
- **Bots:** they don't buy mods yet (`BotBrain.fullShopping` is off); nothing to do until they do.
