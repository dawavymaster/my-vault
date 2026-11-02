---
title: Combat music with vertical layers
tags: [research, audio, music, adaptive, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Combat music with vertical layers

**Purpose:** let match music react to intensity (calm, fighting, final seconds, ultimate) by fading synchronized stems in and out, using Roblox's audio API.

## Mechanism
**Vertical layering** (also called vertical remixing) stacks stems of equal length and tempo (pads, rhythm, bass, melody, accents) that always play in sync; the game raises or lowers each stem's volume as intensity changes. It suits rapid state changes because adding a layer to a cue already playing is far less jarring than switching cues. Doom (2016) split its music into small parts so the game could pick sections matching the action (more horizontal), and its scale grew with arena size.

Implementation rules from practitioners:
- Start all stems at exactly the same moment so they stay sample-locked.
- Drive stems from one or two continuous parameters (e.g. "intensity" 0-1), not many booleans.
- **Debounce**: require a state to persist about 1-3 s before committing, or the music flaps.
- Fade stems over ~1-2 s for musical changes; faster only for hard events.
- A two-layer calm/intense system already delivers most of the benefit of a full adaptive score.

## Application to Smash Universe
Proposed 3-stem match bed per map (one loop length, same tempo):

| Stem | In at intensity | Content |
|---|---|---|
| Base | always | pads, light percussion, map flavour |
| Fight | > 0.35 | driving drums, bass |
| Peak | > 0.75 or final 30 s | brass/lead hits, risers |

Intensity per client = clamp of (recent nearby hits + own health danger + round time pressure), smoothed. Each client computes its own; music is local, never replicated.

Roblox build:
1. Three AudioPlayers with `Looping = true`, each wired through its own AudioFader into a shared "Music" AudioFader, then to AudioDeviceOutput.
2. Start all three with the same `Play(atTime)` value taken from `SoundService:GetMixerTime() + 0.1` so they are sample-aligned.
3. Tween each stem's `AudioFader.Volume` from the intensity value; the stems never stop while the match bed plays.
4. When ultimate cutscenes start, the Music fader follows the cinema rules ([19](19%20G%20ultimate%20audio%20arc.md)).

## Failure checklist
- [ ] Stems started in separate frames (drift or phasing).
- [ ] Intensity flips every second (no debounce).
- [ ] Peak stem active for most of the match (no contrast).
- [ ] Music ignores the player's music volume or the SMASH music toggle.
- [ ] Stems of different lengths (they drift out of phrase).

## Sources
- [abratabia: Dynamic game music](https://abratabia.com/web-game-audio/dynamic-game-music.php): read via fetch summary (sample-locked starts, debounce, two-layer value).
- [Berklee Online on adaptive music](https://online.berklee.edu/takenote/?p=14985): search-result summary only (vertical suits rapid changes); fetch returned 503.
- [everythingisnoise: DOOM 2016 sound test](https://everythingisnoise.net/features/sound-test-doom-2016/): read via fetch summary (sections picked to match action).
- [Roblox AudioPlayer API YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioPlayer.yaml): read (Play atTime).

## Evidence limits
Whether `Play(atTime)` keeps three looping stems perfectly locked over many minutes on Roblox was not tested.

## Next exercise
Build the 3-stem bed in an offline place, run it for 10 minutes with random intensity changes, and listen for drift between stems at the end.

Related: [Index](INDEX.md) · [28 Horizontal resequencing and stingers](28%20Horizontal%20resequencing%20and%20stingers%20on%20Roblox.md) · [29 Round flow music states](29%20Round%20flow%20music%20states.md) · [Music state transitions and recovery](../../Development%20Studies/Audio/Music%20state%20transitions%20and%20recovery.md)
