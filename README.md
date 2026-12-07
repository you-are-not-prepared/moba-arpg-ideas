# moba-arpg-ideas

Ideas and concepts for the MOBA (game: `moba-arpg-game`, backend: `moba-arpg-backend`): proposals, sketches, diagrams and design notes, before anything gets built. Nothing here is final; it's the place to collect and discuss ideas.

## Folders

They follow the Discord channels:

| Folder | For |
|---|---|
| [heroes](heroes/) | Hero concepts: passives, ultimates, ascension paths, identity |
| [spells-and-mods](spells-and-mods/) | Shop spells, mods, how they combine |
| [maps-and-layouts](maps-and-layouts/) | Map layouts, lanes, zones, objectives |
| [items-and-economy](items-and-economy/) | Items, prices, gold and XP |
| [game-mechanics](game-mechanics/) | Systems that span several areas (damage types, affinities, combat rules) |
| [game-performance](game-performance/) | How the game feels and runs: netcode and latency, frame rate, server load (planned after the MVP content) |

## Adding an idea

- One folder per idea inside the matching category, e.g. `game-mechanics/spell-affinity/`.
- Give it a `README.md`: what the idea is, why, open questions, and a link to the Discord discussion if there is one.
- Put images, sketches and their source files next to it.
- If an idea fits several categories, put it in `game-mechanics`.

Commits go straight to `main` here (no dev branch or PRs).

## Issues

Issues here go on the same org project board as the game and backend, **[moba-arpg](https://github.com/orgs/you-are-not-prepared/projects/1)**, with the same statuses:

| Status | For an idea, this means |
|---|---|
| **Backlog** | Proposed, not discussed yet |
| **Ready** | Agreed to write up or work out |
| **In progress** | Someone is writing it up |
| **Done** | Written up here (closed by a commit with `Closes #N`) |
| **Cancelled** | Dropped, or a duplicate (closed as "not planned") |

**Ready for QA** isn't used here: commits go straight to `main`, so the issue closes as soon as the write-up is pushed. Use the `blocked` label when an idea is waiting on another decision. The full description of the statuses is in the game repo's [CONTRIBUTING.md](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/CONTRIBUTING.md#issues-and-the-project-board).
