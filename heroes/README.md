# Heroes

Hero concepts: passive, ultimate, ascension paths, playstyle and visual identity. One folder per hero idea.

The hero proposal template from Discord is a good starting point for a hero's README.

## MVP heroes (game#47)

[**mvp-heroes**](mvp-heroes/): the plan to finish all ten heroes for Version 1.0: a role and one new mechanic each, Thessa and Ilsa to melee, final numbers (agreed 2026-12-12).

## Ten new heroes (proposal, 2026-12-13)

[**ten-new-heroes**](ten-new-heroes/): heroes 11-20, one new mechanic each, even damage types across twenty heroes, two new shared ultimates (Thunderclap, Bramble Ring). For [game#104](https://github.com/you-are-not-prepared/moba-arpg-game/issues/104), not scheduled.

| Hero | Role | Damage type | New mechanic | Signature (Q) | Ultimates (level 6) |
|---|---|---|---|---|---|
| [Dagna, Ironclad](dagna-ironclad/) | Melee tank: engage | Physical | Unstoppable | Rampage | Siege Breaker · Unstoppable Force · Whirlwind |
| [Halvard, Stormhammer](halvard-stormhammer/) | Melee diver | Lightning | Tethers | Storm Hammer | Overcharge · Storm Anchor · Thunderclap |
| [Fen, Wildheart](fen-wildheart/) | Melee bruiser: shapeshifter | Nature | Two forms | Shift | Primal Fury · Thornhide · Bramble Ring |
| [Eira, Frostblade](eira-frostblade/) | Melee duelist | Frost | Return to a saved position | Frostcut | Shatterpoint · Winter's Edge · Frost Nova |
| [Wren, Wind Sage](wren-wind-sage/) | Melee support | Air | Swapping places | Changing Winds | Second Wind · Whirling Kick · Tempest |
| [Varga, Pyromancer](varga-pyromancer/) | Ranged burst mage | Fire | Fervor (no mana) | Flare | Supernova · Wildfire · Meteor |
| [Sable, Skyhunter](sable-skyhunter/) | Ranged sniper | Air | Hold to charge | Long Draw | Horizon Shot · Updraft · Cyclone |
| [Mirela, Rimeshaper](mirela-rimeshaper/) | Ranged terrain mage | Frost | Walls | Ice Wall | Frozen Ring · Glacier · Blizzard |
| [Ottar, Snarewright](ottar-snarewright/) | Ranged trapper | Nature | Hidden traps | Briar Trap | Killing Field · Deadfall · Overgrowth |
| [Calla, Bloomcaller](calla-bloomcaller/) | Ranged support | Nature | Cleanse | Purifying Bloom | Garden of Dawn · Petal Storm · Overgrowth |

## Proposals (all five implemented in moba-arpg-game, 2026-10-24)

| Hero | Role | Damage type | Passive | Ultimate |
|---|---|---|---|---|
| [Ilsa, Frostwarden](ilsa-frostwarden/) | Ranged mage: control | Frost | Spell hits slow; slowed enemies take more spell damage | Glacial Prison: delayed freeze, then a slowing field |
| [Corvin, Stormcaller](corvin-stormcaller/) | Ranged caster: sustained damage | Lightning | Every 4th spell chains to another enemy | Thunderhead: a storm cloud strikes nearby enemies |
| [Maela, Grovekeeper](maela-grovekeeper/) | Support: healing | Nature | Spell damage heals the nearest ally | Sanctuary: a grove that heals and speeds up allies |
| [Oren, Ember Duelist](oren-ember-duelist/) | Melee bruiser | Fire | Attacks build Heat; at 5 stacks, a burning burst | Blazing Leap: leap in, then burning attacks |
| [Thessa, Windrunner](thessa-windrunner/) | Ranged skirmisher | Air | Casting gives move speed | Eye of the Storm: no mana costs, shorter cooldowns |

## The original five (in the game from the start)

Made before the hero proposals; written up on 2026-12-11 from the game as it is.

| Hero | Role | Damage type | Passive | Signature (Q) | Ultimates (level 6) |
|---|---|---|---|---|---|
| [Kael, Ranger](kael-ranger/) | Ranged marksman | Physical | Projectile spells fire +1 projectile | Piercing Shot | Skybreaker Arrow · Hawk Eye · Arrow Storm |
| [Vesh, Chronomancer](vesh-chronomancer/) | Ranged caster | Lightning | 20% shorter cooldowns | Chrono Bolt | Rewind · Time Stop · Thunderstrike |
| [Brann, Artificer](brann-artificer/) | Ranged caster: items | Fire | Items give 10% more stats | Blast Charge | Overcharged Sockets · Bombardment · Meteor |
| [Torvald, Bulwark](torvald-bulwark/) | Melee tank | Physical | +50 max health per level, 15% slower | Shield Bash | Aegis Wall · Unbreakable · Whirlwind |
| [Nyx, Stalker](nyx-stalker/) | Melee assassin | Physical | +15% damage to isolated targets | Pounce | Bloodrush · Shadow Execute · Whirlwind |

Each new hero covers one damage type from the [spell affinity](../game-mechanics/spell-affinity/) hexagon; the current five (Kael, Vesh, Brann, Torvald, Nyx) are mostly Physical.

**Mechanics they'd add**, which also serve as building blocks for new spells and mods: slows (Ilsa, Maela), healing allies and areas on the ground (Maela, Ilsa), chain hits and an effect that follows the hero (Corvin), a leap/dash (Oren), and temporary cooldown/mana changes (Thessa).

**Built in this order:** Thessa, Oren, Ilsa, Maela, Corvin. Each page lists the talents as built and what changed from the proposal.

**Kit rework (2026-11-02):** every hero now starts with a signature spell and chooses one of three ultimates at level 6 (see [hero-kit-rework](../game-mechanics/hero-kit-rework/)). The ultimates described on these pages are one of the three options; the ascension talents listed here were replaced.
