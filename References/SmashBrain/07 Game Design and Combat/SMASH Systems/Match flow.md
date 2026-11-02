---
title: Match flow
tags: [match, rounds, server]
date: 2026-10-11
---
# Match flow

## For players
Players wait in the Hall of Justice lobby, queue for a mode, vote on a map, fight a timed round and see results. They earn Credits for playing, knockouts and wins.

## Where
- `ServerScriptService.UniverseRounds` (Script, about 1030 lines). It also contains the embedded SkinService and Economy (see [Economy shop and skins](Economy%20shop%20and%20skins.md)).
- `ServerScriptService.TeamMatches091`: teams, queues and the 2v2 score.
- `ServerScriptService.Survival153`: the Zombies mode.
- `ServerStorage.UniverseMaps`: map templates. `ReplicatedStorage.UniverseRound`: remotes `Request` and `Economy`, plus the `Previews` folder.
- `StarterPlayerScripts.MapLoadClient179`: client side of the map handshake.

## How it works
- Phases: Waiting, Voting (12s), Loading (2s), Round (240s; Zombies 21600s), Results (7s). The server sets workspace attributes `RoundPhase` and `RoundEndsAt`.
- Players pick a mode with `Request` action `Mode091` (FFA, 2v2, Zombies). `TeamMatches.ReadyMode` decides which queued mode starts. The workspace attribute `VotingMode091` holds the mode being voted on, and `Votes_<mapId>` holds the vote counts. A tied vote is broken at random.
- `loadMap`: every map stays placed in the world at its own `MapOffset` attribute (build 188), so there is no destroy/clone wait. The server then waits up to 60s until every queued client fires `ReplicatedStorage.MapLoaded179` with the current `MapGeneration`.
- The arena boundary check subtracts the active map's `MapOffset`.
- At round start, queued players get `InMatch = true` and `RoundKOs = 0` and respawn with a 2.5s hidden ForceField (`SpawnProtection`).
- Kill feed: `Request:FireAllClients("Feed", ...)`. Results: `FireAllClients("Results", ...)` and the workspace attribute `RoundResult`.
- Other `Request` actions: `Hero`, `TestSpawn` (only when `TestingModeEnabled` is set and `MapReady`; blocked during squad rounds), `Queue`, `Vote`, `Leave`, `MapVote`.
- Lobby statues: for each hero, a preview copy is placed at `DisplaySlots/<Hero>` in the lobby and posed with the RosterMotion idle. `solveJoints188` places welded hats, hair and faces. The statue stands on the plinth top (slot position minus 3). The `StatueScale188` attribute on the lobby (default 1) scales it.

## Rewards (Credits, server-only)
- Player knockout: 25, at most once per 20s per killer/victim pair.
- Round complete: 75, if the player was in the match for at least 45s.
- Round winner: 125. In FFA it needs 2+ entrants and a score above 0. Either way the round must have run 45s.
- Training AI knockout: 100.
- Zombie wave: 20 + 2 x wave, plus 60 every 10th wave.

## Key tunables
Voting 12, Loading 2, Round 240 (Zombies 21600), Results 7, minimum time for a reward 45s, map-load wait 60s, 2v2 goal 10 KOs (TeamMatches091 `Goal`), `StatueScale188`.

## Known issues and history
- 091: team modes. 153: Zombies. 179: map handshake; maps never stream out.
- 188: pre-placed maps, the `MapOffset` boundary fix, statue joints and plinths.

## FFA arena bots and late entry (2026-10-11)

[Arena AI](Arena%20AI.md) fills six total slots based on connected humans. Bots leave when humans join and refill on departure, keeping all player identity/progression separate. Bots participate in FFA kill feeds and results, including winner comparison. A queued human may enter an ongoing FFA once the map handshake completes, starting at zero KOs. RoundJoinedAt enforces each entrant's own 45-second reward threshold. Spawn selection also avoids nearby bots. Team/survival modes keep their existing rules.

## Automatic cycle (2026-10-12)
Waiting 15 s (PLAY = ready up; only ready players enter) -> Voting 10 s (MapVote208 overlay slides up; everyone votes; Metropolis vs Kahndaq) -> Loading -> Round -> Results 7 s -> repeat. No test spawning. Figma design: SmashUniverse-Hero-Cards-191, node 49:106.

Related: [Zombies survival](Zombies%20survival.md), [Economy shop and skins](Economy%20shop%20and%20skins.md), [Remotes and events](../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md), [Ultimates and cutscenes system](../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md), [Game overview](INDEX.md)

- 2026-10-24: bot-only rounds pick a random released map (Metropolis or Kahndaq); a different pick loads that map first. Code: UniverseRounds (bot-only branch).

- 2026-10-24: round length is 5:00 (was 4:00).
