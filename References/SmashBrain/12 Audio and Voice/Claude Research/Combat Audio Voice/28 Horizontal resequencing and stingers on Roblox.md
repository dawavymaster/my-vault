---
title: Horizontal resequencing and stingers on Roblox
tags: [research, audio, music, stingers, transitions, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Horizontal resequencing and stingers on Roblox

**Purpose:** change music *sections* on musical boundaries and play short musical hits (stingers) on events like KOs, using Roblox's mixer clock.

## Mechanism
**Horizontal resequencing** splits music into short segments (2, 4 or 8 bars) and picks the next segment from game state, scheduling it to start exactly when the current one ends. Transitions can crossfade, wait for the next bar or phrase, or play a dedicated **transition segment** (a fill or riser) that makes the change sound intended. Wwise formalises this with a transition matrix between source and destination, with fades and optional transition segments.

**Stingers** are brief musical phrases layered over the music on an event (Wwise's example: a "found it" phrase over exploration music). Practice notes: match the stinger's key and tempo or use key-agnostic percussion/swells; route stingers through the music volume chain; never play two stingers at once (queue or drop by priority). Wwise only plays one stinger per trigger in a hierarchy.

## Application to Smash Universe
Roblox has no music middleware, but the new API provides the essential tool: `AudioPlayer:Play(atTime)` / `:Stop(atTime)` scheduled on `SoundService:GetMixerTime()`, plus `Cancel(actionId)`.

Segment scheduler (per client):
1. Know each segment's length in seconds (bars x 4 beats x 60 / BPM).
2. When segment A starts at mixer time T, schedule the next segment at T + lengthA with `Play(T + lengthA)` on the next AudioPlayer.
3. If the state changes before then, `Cancel` the pending action and schedule the new destination at the same boundary (or at the next bar for faster response: T + n x barLength).
4. Optionally play a 1-bar transition fill at the boundary.

Stinger rules for SMASH:
| Event | Stinger | Priority |
|---|---|---|
| Own KO of an opponent | short brass/drum hit, key-agnostic | 2 |
| Own death | low falling hit | 2 |
| Round win | victory phrase (replaces music, not a stinger) | state change |
| G activation | handled by the ultimate arc | n/a |
| Final 10 s | riser into a final segment | state change |
Only one stinger per listener at a time; a higher priority stinger replaces a lower one with a 50 ms fade.

## Failure checklist
- [ ] Segments scheduled with `task.wait` (frame-dependent jitter) instead of mixer time.
- [ ] Next segment scheduled late (a gap) or early (overlap).
- [ ] Two stingers stacked.
- [ ] Stinger clashes in key with the bed.
- [ ] Cancelled transitions still play because the action id was not kept.

## Sources
- [Wwise Help: Working with transitions](https://www.audiokinetic.com/en/library/2025.1.12_9287/?source=Help&id=working_with_transitions): read (transition segments, fades, matrix).
- [Wwise Help: Using Stingers](https://www.audiokinetic.com/en/library/2025.1.12_9287/?source=Help&id=using_stingers): read (stingers over music, one per trigger).
- [abratabia: Dynamic game music](https://abratabia.com/web-game-audio/dynamic-game-music.php): read via fetch summary (2/4/8-bar segments, gapless scheduling, stinger rules).
- [Roblox AudioPlayer API YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioPlayer.yaml): read (Play/Stop atTime, Cancel).

## Evidence limits
Scheduling accuracy on Roblox is documented as sample-accurate but not tested here; asset load latency must be handled first ([56](56%20Scheduling%20preload%20and%20readiness.md)).

## Next exercise
Make two 4-bar segments at 120 BPM (8 s each), schedule A then B then A with `Play(atTime)`, and check for clicks or gaps at each boundary in a recording.

Related: [Index](INDEX.md) · [27 Combat music](27%20Combat%20music%20with%20vertical%20layers.md) · [29 Round flow music states](29%20Round%20flow%20music%20states.md) · [56 Scheduling](56%20Scheduling%20preload%20and%20readiness.md)
