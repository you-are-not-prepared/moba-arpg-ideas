# Game performance

How the game feels and runs, not what's in it: netcode and latency, frame rate, server load, loading times and build size. This work is planned **after the MVP content** ([Version 1.0 - MVP](https://github.com/you-are-not-prepared/moba-arpg-game/issues/46)), so ideas here are collected and thought through now and built later.

| Idea | Summary |
|---|---|
| [spell-prediction](spell-prediction/) | Spells react the moment you press the key, instead of a full round trip to the game server later. Each spell is split into shape, outcome and visuals |
| [bot-simulations](bot-simulations/) | Thousands of headless bot-only matches and duels, driven by a config file, to find broken heroes, spells, mods and builds and to A/B test balance changes before anyone plays them |
