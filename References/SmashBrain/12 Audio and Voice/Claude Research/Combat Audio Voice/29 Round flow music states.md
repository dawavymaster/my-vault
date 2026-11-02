---
title: Round flow music states
tags: [research, audio, music, state-machine, round-flow]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Round flow music states

**Purpose:** map SMASH's actual round flow onto a small music state machine so every phase has the right music and transitions are never abrupt.

## Mechanism
Adaptive scores are driven by a state machine (menu, exploration, pre-combat, combat, boss, victory, defeat, cutscene...), with continuous parameters inside states. Two disciplines keep it clean: transitions are authored per pair of states (or a sensible default), and state changes are debounced so brief flickers don't cause music changes. Wwise's interactive music docs describe defining game states and having the music follow them, with transitions smoothing every change.

## Application to Smash Universe
Owner rules (2026-10-12): rounds start automatically on a 15 s countdown plus a 10 s map vote; PLAY only marks you ready; no M menu during a match. Proposed states:

| State | Enters when | Music | Exit transition |
|---|---|---|---|
| Lobby | player in Hall of Justice / menus | lobby loop ([26](26%20Lobby%20music%20and%20loop%20craft.md)) | to Vote: crossfade 2 s |
| Vote (10 s) | map vote opens | lobby bed + light pulse layer, quiet so vote ticks read | to Countdown: on next bar |
| Countdown (15 s) | countdown starts | tension riser segment that ends exactly at 0 | to Match: riser hits the downbeat at round start |
| Match | round live | map's vertical bed ([27](27%20Combat%20music%20with%20vertical%20layers.md)) | per event |
| Ultimate (participant) | own or targeting G cutscene | cinema rules, match bed ducked or paused | back to Match: 0.5 s crossfade |
| Final 30 s | round timer low (if timed) | peak stem forced on | to Result |
| Result: win/lose | round ends | short victory or defeat phrase (4-8 s) | to Lobby/Vote |
| Spectating (dead) | player eliminated | match bed filtered (low-pass) and -4 dB | to Result |

Rules:
- A state change during the countdown riser must still land on round start; schedule the riser so it ends at the server's round-start time, computed from a replicated timestamp.
- Late joiners enter the current state directly at a sensible point, not the start of the riser.
- Racing mode (SMASH Backstretch) and cutscenes already set `Cinematic101Active`; the music state machine should stand down in the same way.

## Failure checklist
- [ ] Countdown riser ends before or after the round actually starts.
- [ ] Result phrase cut by the next vote.
- [ ] Spectators hear full-intensity match music with nothing to do.
- [ ] Music restarts from the top each round (repetition).
- [ ] State machine runs on the server and replicates music (needless and laggy).

## Sources
- [Wwise Help: Understanding interactive music](https://www.audiokinetic.com/en/library/2025.1.12_9287/?source=Help&id=understanding_interactive_music): read (game states drive music).
- [abratabia: Dynamic game music](https://abratabia.com/web-game-audio/dynamic-game-music.php): read via fetch summary (state list, debouncing).
- Vault: owner preferences 2026-10-12; [SMASH Backstretch](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/SMASH%20Backstretch.md) (Cinematic101Active stand-down).

## Evidence limits
Whether SMASH rounds have a timer (final 30 s) was not checked; drop that state if not.

## Next exercise
Draw the actual round flow from the game scripts (RoundService or equivalent) and confirm each state's enter/exit event names before any music work.

Related: [Index](INDEX.md) · [28 Horizontal resequencing](28%20Horizontal%20resequencing%20and%20stingers%20on%20Roblox.md) · [30 Music ducking](30%20Music%20ducking%20for%20big%20moments.md) · [Music state transitions and recovery](../../Development%20Studies/Audio/Music%20state%20transitions%20and%20recovery.md)
