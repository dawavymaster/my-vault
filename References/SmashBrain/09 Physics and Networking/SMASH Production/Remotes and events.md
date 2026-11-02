---
title: Remotes and events
tags: [remotes, network]
---
# Remotes and events

## RemoteEvents

| Instance | Created by | Purpose |
|---|---|---|
| `ReplicatedStorage.SpiderCombat.Request` | (pre-existing) | Arena combat intent, handled by SpiderCombatServer. Remotes carry intent, never damage or positions. |
| `ReplicatedStorage.SpiderCombat.FX` | (pre-existing) | Server-to-client effect cues (FX135Client, the camera's HeavyImpact and SniperRecoil). |
| `ReplicatedStorage.SpiderCombat.Ultimate101` | UltimateService101 | Ultimate requests and cinematic payloads. |
| `ReplicatedStorage.SpiderCombat.FlightInput097` | Flight097 | Flight toggle and input. |
| `ReplicatedStorage.UniverseRound.Request` | (pre-existing) | Menu and match: Hero, Mode091, Queue, Vote, Leave, TestSpawn, MapVote. Server sends Feed, Results, Notice, Open. |
| `ReplicatedStorage.UniverseRound.Economy` | UniverseRounds | Shop: State, Purchase, Equip. Server sends State, Result, Reward. |
| `ReplicatedStorage.MapLoaded179` | UniverseRounds | Client reports that the map generation has loaded. |
| `ReplicatedStorage.CityCharacterSystem.MovementRequest` | (pre-existing) | Movement intent (sprint, crouch and similar). |
| `ReplicatedStorage.OwnerAdmin134.Command` | Admin134 | Owner admin panel. |
| `Duel158` | DuelService158 | Duel match traffic. |
| `DuelChallenges163` | DuelChallenges163 | Duel invitations. |
| `Campaign162` | CampaignService162 | Campaign intents and results. |

## Server-only events (BindableEvents)
- `ServerStorage.LeaderboardEvent187` (Economy to Leaderboards).
- `ServerScriptService.DamageEnvironment` and `BlastEnvironment` (to CityDestruction).

## Shared state via attributes
- workspace: `RoundPhase`, `RoundEndsAt`, `RoundMode091`, `VotingMode091`, `Votes_<map>`, `RoundResult`, `MapReady`, `MapGeneration`, `ActiveMap`, `TestingModeEnabled`.
- Player: `InMatch`, `Queued`, `QueueMode091`, `TestPlaying`, `RoundKOs`, `Credits`, `EquippedSkin_<Hero>`, `ProfileStatus`, `Duel158`, `HeroMenuOpen`, `LobbyUI171`, `CameraLocked172`, `Spectating`, `OwnerAdmin134`.
- Character: `InLobby`, `CinematicUntil`, `Hero`, `LastAttacker`, `LastDamageAt`.

## Clock
`ServerScriptService.ClockSync150` is a read-only time handshake. GameClock150 and GameClockCore150 give a shared presentation clock.

Related: [Match flow](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md), [Ultimates and cutscenes system](../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md), [Code map](../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md), [Game overview](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md)
