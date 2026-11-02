---
title: "Matchmaking signals and server scoring"
tags: [research, design, matchmaking, roblox]
date: 2026-10-25
status: research-complete-implementation-false
---
# Matchmaking signals and server scoring

**Purpose.** Explain how Roblox chooses which server a joining player lands in, and which knobs SMASH could turn without writing its own matchmaker.

## Mechanism
Roblox matchmaking, per the Creator docs:
1. A player asks to join a place.
2. Roblox filters servers that are full, private, reserved or shutting down.
3. It scores every eligible server with a **weighted sum**: each **signal** turns an **attribute** into a score between 0 and 1, each signal has a non-negative **weight**, and server score = sum of weight x signal score.
4. The player joins the highest-scoring server.

Attributes are numerical (age, skill level, occupancy: the closer the player is to the server's aggregate, or the fuller the server, the higher the score) or categorical (language, has-friends: higher when more of the server matches). Roblox provides default signals (location, age group, latency, friends, occupancy). Custom signals use **custom attributes** read from data stores. Weights can be previewed on mock servers. **Matchmaking experiments** can A/B test configurations; Roblox recommends 100% rollout for them and allows one at a time.

## Application to Smash Universe
SMASH's server is a lobby plus arena with six fighter slots and bots filling the rest ([Arena AI](../../SMASH%20Systems/Arena%20AI.md)). Relevant knobs:
- **Occupancy**: favour servers with humans so players meet players instead of bots. Bots then cover only genuinely quiet times.
- **Friends**: keep high, because co-play days are a recommendation signal ([36](36%20How%20Roblox%20recommendations%20rank%20a%20game.md), [47](47%20Social%20features%20and%20co-play%20days.md)).
- **Latency**: matters more for a melee fighter than for most genres; parry windows depend on it.
- **Language and age group**: helps chat and community fit.
- **Custom skill attribute** (from the hidden rating in [23](23%20Hidden%20skill%20rating%20with%20Elo%20and%20Glicko-2.md)) only once enough players exist; at low population, skill matching splits the player base and leaves more bot-only servers.

## Failure checklist
- [ ] Skill matching turned on at low population, so new players face only bots.
- [ ] Friends split across servers because occupancy outweighs friends.
- [ ] Latency weight so low that cross-region players land together and parries feel broken.
- [ ] A matchmaking experiment run at partial rollout, isolating players.
- [ ] Matchmaking changed during a balance experiment.

## Sources
- Roblox, Matchmaking: https://create.roblox.com/docs/matchmaking. Read in full.
- Roblox, Server scoring (attributes, signals, weights, worked examples): https://create.roblox.com/docs/matchmaking/scoring. Read in full.
- Roblox, Experiments (matchmaking experiments): https://create.roblox.com/docs/production/experiments. Read in full.
- Local: [Arena AI](../../SMASH%20Systems/Arena%20AI.md), [Mode populations and queue fragmentation](../../Development%20Studies/Game%20design/Mode%20populations%20and%20queue%20fragmentation.md).

## Evidence limits
The list of existing Roblox signals and attributes (attributes-and-signals page) was not read; signal names above follow the overview pages. SMASH's current matchmaking configuration is unknown.

## Next exercise
Read https://create.roblox.com/docs/matchmaking/attributes-and-signals and record which default signals exist and their default weights.

Related: [Track L index](INDEX.md) · [34 Protecting new players](34%20Protecting%20new%20players%20in%20FFA%20lobbies.md) · [44 Experiments](44%20Experiments%20and%20configs%20for%20safe%20tuning.md) · [Late join expectations and fair starts](../../Development%20Studies/Game%20design/Late%20join%20expectations%20and%20fair%20starts.md)
