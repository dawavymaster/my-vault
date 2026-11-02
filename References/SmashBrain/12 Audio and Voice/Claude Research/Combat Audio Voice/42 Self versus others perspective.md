---
title: Self versus others perspective
tags: [research, audio, spatial, listener, perspective]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Self versus others perspective

**Purpose:** decide how a player's *own* actions sound compared with everyone else's, and where the listener sits (camera or character).

## Mechanism
Third-person games face a perspective problem: the camera is several studs behind the character, so 3D sounds emitted at the character arrive from "in front" and slightly quieter, and pan as the camera orbits. Many games therefore play the player's own key sounds as near-2D (centred, consistent level) and other players' sounds fully 3D. Overwatch made friendly and enemy footsteps sound different and kept own-player sounds informative but not dominant.

Roblox's `SoundService.DefaultListenerLocation` creates the listener on the **Camera** or on the **Character** (an attachment on the character with the camera's orientation), or none. The Character option places the "ears" at the character while turning with the camera, which suits a third-person fighter: distances are measured from your fighter, not from a camera that may be 15 studs away.

## Application to Smash Universe
- **Listener:** prefer `Character` location for gameplay (distances match the fighter), switching to camera perspective only in cutscenes where the shot matters (the cinema system already treats cutscene audio as 2D for participants).
- **Own sounds:** whooshes, impacts you deal, efforts and voice lines play at near-2D (emitter at the character with a short-range custom curve, or straight 2D through a SelfCombat bus). Level about 2-3 dB *below* the same sound from an enemy at close range, because your own actions are already known.
- **Others' sounds:** full 3D on their character, with threat weighting ([33](33%20Threat-weighted%20mixing.md)).
- **Being hit:** the impact on you plays 3D from the attacker's side so you know where the hit came from, plus your own pain vocal 2D.
- **Own voice lines:** subtitled bottom-right (owner rule); others' lines audible nearby, 3D, no subtitles.

## Failure checklist
- [ ] Own footsteps and hits louder than enemies'.
- [ ] Own sounds pan around as the camera orbits (disorienting).
- [ ] Camera listener with a far camera making nearby enemies sound distant.
- [ ] Incoming hits play 2D (no direction).
- [ ] Self and others' voice lines sharing one concurrency slot.

## Sources
- [Roblox ListenerLocation enum and audio objects guide](https://create.roblox.com/docs/audio/objects): read (Default, None, Character, Camera behaviour).
- [PCGamesN: Overwatch GDC talk](https://pcgamesn.com/overwatch/overwatch-devs-on-creating-a-game-you-can-play-by-sound-and-announcing-dolby-atmos-support): read via fetch summary.
- Vault: owner preferences 2026-10-12 (others' lines nearby, own lines subtitled bottom-right); [Spatial warnings and listener perspective](../../Development%20Studies/Audio/Spatial%20warnings%20and%20listener%20perspective.md).

## Evidence limits
The 2026-10-22 save sets `DefaultListenerLocation = Camera` ([70](70%20Current%20SMASH%20audio%20engine%20audit.md)); since SMASH uses legacy Sounds, the legacy listener (camera) applies to most audio anyway. The -2 to -3 dB self offset is a proposal.

## Next exercise
In an offline test, compare Camera and Character listener with an enemy circling you at 10 studs while the camera orbits; note which gives a stable sense of direction.

Related: [Index](INDEX.md) · [41 Distance rolloff curves](41%20Distance%20rolloff%20curves%20for%20arenas.md) · [57 Interaction groups](57%20Interaction%20groups%20and%20cutscene%20routing.md) · [48 Subtitles for voice lines](48%20Subtitles%20for%20voice%20lines.md)
