---
title: "Matrix: modes, lobby flow and matchmaking"
tags: [research, battlegrounds, genre, matrix, modes, matchmaking, lobby]
date: 2026-10-25
---
# Matrix: modes, lobby flow and matchmaking

**Purpose.** Compare how players get into fights and what structured modes exist, so SMASH's lobby and round flow can be checked against genre habits. Read this before changing match flow, queues or ranked.

## Matrix
| Game | Default on join | Structured modes | Ranked | Rematch / party |
|---|---|---|---|---|
| TSB | Spawn straight into the open server map | 1v1 and 2v2 challenges by clicking a player (press description) | not documented in sources read | private servers free to invite friends (press) |
| JJS | Public server map | Menu: Join a Friend, Duels (1v1, 2v2, 3v3+), Custom Servers, Roulette minigames, Creator Clash (custom movesets), Public | Elo from 0; cannot match if the gap is 50+; 1-10 Elo per match by gap; heavy loss for leaving; lives (3 in 1v1, 5 in 2v2+) | Parties up to 4; casual allows two rematch votes; region matchmaking toggle |
| HBG | Open server map | Ranked lobby with 1v1 and 2v2 areas | Needs 100 kills; 1v1 ends at 2 deaths; flawless win shows "Plus Ultra" and a badge; monthly top-3 statues | Team invite; can switch characters between lives but not pick the same as your teammate |
| UBG | Rings in a server | 1v1 boxing | ranks (wiki mentions) | not checked |
| Deepwoken | Persistent world | arenas | not checked | guilds |
| SMASH | Hall of Justice lobby, then queue a mode, vote a map (12 s), load (2 s), timed round (5:00 now), results (7 s) | Public: FFA only. Hidden: 2v2, Zombies, Duels/CLASH | none | squads (hidden mode) |

## Patterns
- **Zero-click fighting is the default.** In TSB, JJS and HBG you are in the fight the moment you load. Structured modes are opt-in side doors.
- **Structured modes use lives, not timers.** JJS duels: deplete the other team's lives, and if the timer runs out the team with more lives wins. HBG ranked: first to two deaths.
- **Ranked is gated or protected.** HBG requires 100 kills; JJS blocks large Elo gaps and punishes leaving. Both stop new players from being farmed.
- **Casual modes add variety cheaply:** JJS's "Binding Vows" (pick one random buff/debuff at the start of a casual duel) and Roulette minigames reuse the combat with new rules.

## Application to Smash Universe
- SMASH's lobby → queue → vote → load path takes at least 14 s of menus before the first punch, plus lobby walking time. The genre does it in zero. Arena bots already fight while waiting ([Arena AI](../../SMASH%20Systems/Arena%20AI.md)), which is the right instinct.
- **Proposals:** (1) let a player who presses PLAY join a running FFA at once (the bot-replacement logic already allows mid-round entry after the map handshake), so "fighting within 10 s of joining" becomes the measured goal; (2) when Duels/2v2 return, use lives (3 per player in 1v1) with a timer only as a tiebreak; (3) gate any ranked mode behind a knockout count and block large rating gaps.
- Binding Vows maps neatly onto SMASH's existing Duels mode as a casual modifier.

## Failure checklist
- [ ] A new player spends more than 20 s in menus before their first hit.
- [ ] A ranked mode lets brand-new players be matched with veterans.
- [ ] Leaving a ranked match early costs nothing.
- [ ] A structured mode ends on a timer when lives would be clearer.

## Sources
- JJS Gamemodes (Duels, Binding Vows, Ranked Elo, Custom Servers, Roulette): https://jujutsu-shenanigans.fandom.com/wiki/Gamemodes
- HBG Ranked: https://heroes-battlegrounds.fandom.com/wiki/Ranked ; update log v4.2 (ranked and statues): https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- TSB modes (press): https://www.sportskeeda.com/roblox-news/5-things-know-playing-roblox-the-strongest-battlegrounds
- SMASH: [Match flow](../../SMASH%20Systems/Match%20flow.md), [Public release](../../SMASH%20Systems/Public%20release.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)

## Evidence limits
TSB's current mode list wasn't confirmed from an official source; the press article is from 2025.

## Next exercise
Time SMASH from "join game" to "first confirmed hit" for a new player with default settings, five runs, and record the median in [Match flow](../../SMASH%20Systems/Match%20flow.md).

Related: [Track G index](INDEX.md) · [52 Ranked and duels](52%20Ranked%20duels%20and%20binding%20vows.md) · [47 Onboarding](47%20Genre%20onboarding%20and%20the%20kill-badge%20funnel.md) · [53 Custom servers](53%20Custom%20servers%20and%20user-made%20movesets.md)
