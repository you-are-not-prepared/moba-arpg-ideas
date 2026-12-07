# Bot simulations

**Status:** idea, not scheduled. Part of the game-performance work after the MVP content ([Version 1.0 - MVP](https://github.com/you-are-not-prepared/moba-arpg-game/issues/46)). Some groundwork (step 0 below) would already help while the MVP content is being balanced.

## Summary

Run **thousands of bot-only matches** headless, as fast as the CPU allows, with lineups, builds and balance numbers taken from a config file. Every match writes its stats to a file, and a report turns them into answers:

- Which heroes, spells, mods and builds win too often or too rarely?
- Which spell or mod does far more damage than the others at the same price?
- How long do matches last, and can a team that's behind come back?
- What would happen if Fireball did 70 damage instead of 60, **before** anyone plays it?

The same runs are also a free **soak test** (errors, stuck units, matches that never end) and measure how much **server CPU** one match costs, which is why it sits under game-performance.

It doesn't replace playtests. Simulations find **numbers that are broken**; only people can say whether something is **fun**. See "Limits".

## What exists today

Code links point at the game repo's `dev` branch as of 2026-12-07.

- **The game server** ([GameServer.cs](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/Assets/_Project/Scripts/Net/GameServer.cs)) is a headless Linux build in Docker. It runs one networked match per process (queue → champion select → match) and fills free seats with bots (`MOBA_BOTS`). A match only starts once a player is connected, and matches are only recorded when someone in them was logged in.
- **Bots** ([BotBrain.cs](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/Assets/_Project/Scripts/Bots/BotBrain.cs)) lane, last-hit, trade, retreat, cast spells and pick ascensions at random. For now they only buy Fireball (`fullShopping` is off), because with full shopping they ended matches in 1–3 minutes. That's exactly the kind of thing simulations should catch and explain.
- **Bot aim:** bots cast skillshots at the target's current position (no leading) and don't dodge.
- **Match stats** ([MatchReporter.cs](https://github.com/you-are-not-prepared/moba-arpg-game/blob/dev/Assets/_Project/Scripts/Online/MatchReporter.cs)) already make a snapshot at the end: winner, map, duration, and per player hero, level, K/D/A, creep score, hero damage, total damage, damage taken and build (spells, ranks, mods).
- **Missing:** damage isn't tagged with its source. `Unit.TakeDamage(amount, source, type)` knows **who** hit, but not with **which** spell, mod, burn or auto-attack. Without that, "which spell is too strong" can't be answered.
- **Speed:** `GameManager.SetGameSpeed` scales `Time.timeScale`, but a high time scale means big time steps: projectiles skip past targets and bots think less often per game second, which changes the results.

## The idea

### 1. A simulation mode in the same server build

A new `-sim <config>` flag (or `MOBA_SIM`) makes the server build skip networking completely:

- no NGO, no queue, no champion select, no clients;
- loads the map with **all seats filled by bots**, like an offline PvE match with no player;
- runs matches **back to back in one process** (reloading the scene between them), then quits.

The networked path adds nothing to balance answers; it only adds cost. The game code under test (spells, mods, damage, bots) is exactly the same.

### 2. Fast and stable: fixed time steps

Instead of raising `Time.timeScale`, use **`Time.captureDeltaTime = 1/30f`** with `-batchmode -nographics` and no frame-rate cap. Every frame then advances the game by exactly 1/30 s, however fast the CPU runs it:

- the game plays out **the same as at normal speed** (same step size as the real server's 30 fps), only faster;
- the speed-up is "as fast as the CPU allows", to be measured. A headless match frame should take a few milliseconds, which would make one match take **about a minute of real time per CPU core**;
- several processes (Docker containers) run side by side, one per core.

### 3. Reproducible: a seed per match

Each match gets a seed (`Random.InitState(seed)` plus every place bots use `Random`). A strange match, like one that never ends or a 2-minute win, can be **replayed with the same seed** and watched in the Editor. Unity's NavMesh and physics aren't perfectly deterministic, so a replay is "close", not identical, which is enough for debugging.

### 4. Experiments in a config file

```yaml
# sims/projectile-damage.yml
name: projectile-damage-60-vs-70
matches: 400            # per variant
map: classic            # classic | zones | delve | random
timeout_minutes: 40     # game time; longer = recorded as a draw (and flagged)
mirror: true            # every lineup is also played with teams swapped

lineups:
  mode: random          # random heroes per seat | fixed (list them) | round-robin (every hero vs every hero)

builds:
  policy: pool          # bot default | fixed (per seat) | pool (random from a list)
  pool: [fireball-volley, frost-fork, lightning-chain]   # named builds in sims/builds.yml

bots:
  full_shopping: true
  aim_error: 0.5        # metres of random aim offset, to act more like a person
  dodge_chance: 0.2     # chance to sidestep a skillshot it can see

variants:               # balance changes without a rebuild: asset field overrides
  base: {}
  stronger:
    ProjectileSpell/Fireball.baseDamage: 70
```

- **Variants** are the key feature: an A/B test of a balance change. The same lineups and seeds run once per variant, so the only difference is the change itself.
- **Overrides** set fields on the ScriptableObject assets (spells, mods, heroes, items) at load time. Nothing is rebuilt; numbers are tried in minutes.
- **Named builds** (`sims/builds.yml`) describe a hero's spells, mods and items, so a build can be tested on purpose instead of hoping bots stumble on it.

### 5. Two scales: full matches and the combat lab

| | Full matches (3v3) | Combat lab (duels) |
|---|---|---|
| **Answers** | win rates, match length, comebacks, snowballing, economy | damage per second, time to kill, burst, spell and mod value per gold |
| **Setup** | the real map, creeps, towers, bots | a flat arena: hero vs hero, or hero vs training dummy, at a set level and gold |
| **Speed** | about a minute per match per core | seconds per fight: thousands per run |
| **Noise** | high: needs hundreds of matches per answer | low: few runs per answer |

The combat lab is the quick way to compare **spells and mods against each other**, without the noise of a full match. For example: "every spell at rank 3 with 1500 gold of mods, against a training dummy for 10 s". Full matches answer the **macro** questions only full matches can.

### 6. What every match writes

One JSON line per match into `results/<run>/<variant>.jsonl`:

- everything the MatchReporter snapshot has already;
- the run name, variant, seed, map, game version (commit);
- **damage by source** per player: each spell, mod effect (burn, chain, fork), auto-attacks, towers. Needs the source tag from step 0;
- per spell: casts, hits, kills;
- a **timeline**: gold and XP per team every minute, first blood, every tower and core kill with time;
- **flags:** timeout, a bot standing still for 60 s, errors in the log, the slowest frame (server performance).

### 7. The report

A script (Python) reads the result files and makes a Markdown or HTML report:

- **Win rates** per hero, spell, mod and build, with a **95 % confidence interval**. A rough guide: ±10 % after 100 matches, ±5 % after 400, ±2 % after 2500. A 54 % win rate after 100 matches is noise.
- **Strength scores** that take teammates into account: in a 3v3 a hero's win rate also depends on who it was paired with, so a simple model (logistic regression over the lineups) scores each hero, spell and mod separately.
- **Variant comparison:** "Fireball 70: its team's win rate +3.1 % (± 1.5 %), its damage share 18 % → 22 %".
- **Outliers:** anything more than 2 standard deviations from the rest in win rate, damage per gold or damage share.
- **Health of the game:** match length (median and spread), how often the team ahead in gold at 10 minutes wins, how often matches time out.
- **Server cost:** average and worst frame time per match, which feeds the hosting plan.

Later, the same results can go into the backend (its own tables, never the real match history) and get a **Simulations** page in the backoffice, next to Matches, Heroes and Builds.

### 8. Running it

- **On your PC:** `docker compose -f docker-compose.sim.yml up --scale sim=6` (one container per free core), results in a mounted folder.
- **A balance smoke test:** a short run (50 matches + the combat lab) before each dev → main release. It fails loudly if a hero passes 65 %, the median match drops under 8 minutes, or a spell's damage share doubles compared to the last release.
- **Later in CI:** Unity builds in GitHub Actions need a Unity license (GameCI), and free runners are slow, so the PC or a cheap server comes first.

## Steps

| Step | What | Size | Useful on its own? |
|---|---|---|---|
| 0 | **Damage source tags**: `TakeDamage` gets the spell, mod or attack that caused it; the match snapshot stores damage per source | small–medium | yes: the backoffice and the post-match screen can show damage per spell for real players too |
| 1 | `-sim` mode: all-bot match, fixed time steps, one JSON line per match, back-to-back matches, seed | medium | yes: first match length and win-rate numbers |
| 2 | Config file: lineups, builds, bot settings, mirror, timeout | medium | yes |
| 3 | Report script: win rates with confidence intervals, damage by source, match health | medium | yes |
| 4 | Variants with asset overrides: A/B tests of balance changes | small–medium | yes, the biggest win for balancing |
| 5 | Combat lab arena scene | medium | yes |
| 6 | Smarter bots for simulations: build policies, aim error, dodging | medium, ongoing | improves every result |
| 7 | Smoke test before releases; later a Simulations page in the backoffice | small / medium | yes |

Step 0 could already be done during the MVP content work: damage per spell is useful while balancing the 20 new spells (game#48), and the post-match screen and backoffice can show it to real players too.

## Limits

- **Results are only as good as the bots.** Bots don't lead their shots, don't dodge, don't coordinate and don't play mind games. A spell that's hard for people to land is easy for bots, so skillshots look stronger in sims than in real play. Aim error and dodge chance (step 6) narrow the gap but don't close it.
- **Bots don't build like people.** That's why builds come from the config, not from bot shopping logic.
- **Sims find broken numbers, not fun.** "Balanced but boring" passes every test. Playtests decide fun; sims make sure playtests aren't wasted on a broken combo.
- **Human data wins.** Once real matches pile up in the backend, the backoffice numbers are the truth. Sims are for checking changes **before** they reach players, and for content nobody has played yet.

## Open questions

1. **Start step 0 during the MVP content work?** Damage per spell helps balance the new spells right away, and real players' matches get it too.
2. **Where do the results live:** only files and a report on the PC, or also the backend and a backoffice page?
3. **How human should sim bots be?** Settle for fixed aim error and dodge chance, or measure real players' hit rates from recorded matches and copy them?
4. **What counts as "broken"?** The thresholds for the smoke test (win rate, match length, damage share) need your call.
5. **Where does it run?** Your PC is free but busy while it runs; a small server costs money but runs every night.
6. **Bot ascension choices:** keep them random, or let the config pick them so every ultimate gets tested equally?
