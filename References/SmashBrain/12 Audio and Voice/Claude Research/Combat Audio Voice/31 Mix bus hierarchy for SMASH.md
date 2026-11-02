---
title: Mix bus hierarchy for SMASH
tags: [research, audio, mix, buses, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Mix bus hierarchy for SMASH

**Purpose:** propose one routing tree for all SMASH audio so every sound has a home, a level owner and a player-facing volume control.

## Mechanism
Professional mixes start from per-category pre-mixes (effects, foley, ambience, music, dialogue), each routed to a bus with rules set early by a mix owner: loudness, spectrum, dynamics, attenuation, panning and routing for each sound type. Mistakes come from defining rules late and fixing everything at the final mix. Mortal Kombat 1 gave players more volume sliders than before, saved to their profile.

In Roblox's new audio API, a bus is simply an **AudioFader** (or an effect chain) that many sources wire into; faders chain into a master that wires into `AudioDeviceOutput`. Legacy `SoundGroup` objects do the same for `Sound` instances (and can nest). The docs mark Sound/SoundGroup as discouraged in favour of the new objects, but SMASH currently uses SoundGroups (e.g. CinemaSfx264, CinemaVoice264), so migration should be deliberate ([Legacy and modular audio migration boundaries](../../Development%20Studies/Audio/Legacy%20and%20modular%20audio%20migration%20boundaries.md)).

## Application to Smash Universe
```
Master (AudioFader + AudioLimiter at the end)
|- Voice            (gameplay VO, efforts)        player slider: Voice
|   |- SelfVoice
|   |- OthersVoice
|- Combat           (impacts, whooshes, abilities) player slider: Effects
|   |- SelfCombat   (2D/near)
|   |- OthersCombat (3D)
|   |- Threat       (telegraphs, ultimate stings - protected from ducks)
|- Movement         (footsteps, flight, landings)  -> Effects slider
|- Ambience         (map beds)                     -> Effects slider
|- Music            (lobby, match, stingers)       player slider: Music
|- UI               (menus, shop, countdown)       player slider: Interface
|- Cinema           (cutscene SFX and VO; existing CinemaSfx264/CinemaVoice264)
```
Rules:
- Each leaf has a fixed **base level** set once; gameplay code never edits base levels.
- Temporary ducks are owned requests on bus faders, layered over the player's slider value ([30](30%20Music%20ducking%20for%20big%20moments.md)).
- **Threat** is never ducked by music, voice or ultimates.
- The master limiter is a safety net, not a loudness tool ([36](36%20Loudness%20targets%20for%20a%20Roblox%20fighter.md)).
- Player sliders: Music, Effects, Voice, Interface, plus the existing VoiceLines and Subtitles toggles.

## Failure checklist
- [ ] Sounds wired straight to the device output, bypassing buses.
- [ ] Gameplay code setting a bus's base level permanently.
- [ ] Threat cues inside a bus that ducks under music or VO.
- [ ] More sliders than players understand (keep about four).
- [ ] Duplicate routing (a sound reaching the output by two paths: doubled loudness).

## Sources
- [A Sound Effect: Game audio mixing demystified](https://www.asoundeffect.com/game-audio-mixing-demystified/): read via fetch summary (pre-mixes per category, mix owner rules, early rule-setting).
- [A Sound Effect: Mortal Kombat 1](https://www.asoundeffect.com/mortal-kombat-1-game-audio/): read via fetch summary (more volume sliders saved to profile).
- [Roblox audio objects guide](https://create.roblox.com/docs/audio/objects): read (Sound/SoundGroup discouraged; wires).
- [Roblox AudioFader API YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioFader.yaml): read.

## Evidence limits
The tree is a proposal. The 2026-10-22 save shows combat (`FX135` `F.sound`) and voice Sounds use **no SoundGroup** and only VoiceLines/Subtitles toggles exist ([70](70%20Current%20SMASH%20audio%20engine%20audit.md)), so this tree would be new; the legacy-API version is SoundGroups with the same names.

## Next exercise
Draft the minimal version (Effects, Voice, Music SoundGroups + two sliders) as a code diff against `F.sound` and `VoiceLines214` for owner review.

Related: [Index](INDEX.md) · [32 Voice limits](32%20Voice%20limits%20priority%20and%20stealing.md) · [53 Roblox modular audio graph](53%20Roblox%20modular%20audio%20graph.md) · [Routing ownership and duplicate playback](../../Development%20Studies/Audio/Routing%20ownership%20and%20duplicate%20playback.md)
