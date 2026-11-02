---
title: Interaction groups and cutscene routing
tags: [research, audio, roblox, cutscene, routing]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Interaction groups and cutscene routing

**Purpose:** control *who hears what* in the new API, especially for ultimate cutscenes where participants, spectators and bystanders need different audio.

## Mechanism
- `AudioEmitter.AudioInteractionGroup` and `AudioListener.AudioInteractionGroup` are strings; a listener hears an emitter only if they share a group. This lets one world contain several "audio layers", e.g. a cutscene layer heard only by a cutscene listener.
- `AudioDeviceOutput.Player` targets the output at one player (relevant when building outputs from the server).
- A client can create its own listener (`DefaultListenerLocation = None` and a scripted listener) placed anywhere: at a cutscene camera, at a character, or both with separate outputs.
- 2D audio bypasses emitters/listeners entirely (player -> output).

Existing SMASH design (Battle Beast 324 C5, CinemaAudio264): cutscene audio is attached for **participants only**, routed through a folder in SoundService with groups `CinemaSfx264` and `CinemaVoice264`, played two-dimensionally; spectators hear nothing; distance is expressed by level and speed only.

## Application to Smash Universe
Keep the current 2D participant design for cutscenes (simple, verified in earlier QA). If a future cutscene wants true 3D placement inside the cinematic space:
- Put cutscene emitters in an interaction group `Cinema`.
- Create a client-side listener in group `Cinema` parented to the cutscene camera, wired to the output through the Cinema bus.
- The gameplay listener (group default/`World`) never hears `Cinema` emitters, so gameplay players nearby are not spammed; the participant's gameplay listener can be muted (fader to 0) for the cut's duration and restored on handback.
- Bystanders hear only in-world consequences (activation sting, world effect) through normal world emitters.

Interaction groups can also keep *spectators* (dead players) on a softer world mix by giving them a separate listener with tighter curves.

## Failure checklist
- [ ] Cutscene emitters in the default group (everyone nearby hears the cinematic).
- [ ] Participant still hears gameplay combat during the cut.
- [ ] Gameplay listener not restored after an interrupted cutscene.
- [ ] Late joiner hears a cutscene already in progress (existing rule: silence).

## Sources
- [Roblox AudioEmitter / AudioListener / AudioDeviceOutput API YAML](https://github.com/Roblox/creator-docs/tree/main/content/en-us/reference/engine/classes): read (interaction groups, Player property).
- [Roblox ListenerLocation enum](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/enums/ListenerLocation.yaml): read.
- Vault: Battle Beast Ultimate 324 C5 audio chapter (CinemaAudio264 attach semantics).

## Evidence limits
Interaction group behaviour is from the API reference; no multi-listener test was run.

## Next exercise
In an offline place, create a `Cinema` emitter and listener and confirm a second client standing next to it hears nothing.

Related: [Index](INDEX.md) · [19 G ultimate audio arc](19%20G%20ultimate%20audio%20arc.md) · [42 Self versus others](42%20Self%20versus%20others%20perspective.md) · [53 Roblox modular audio graph](53%20Roblox%20modular%20audio%20graph.md)
