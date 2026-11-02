---
title: Voice processing for character types
tags: [research, audio, voice, effects, character-identity]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Voice processing for character types

**Purpose:** make robots, symbiotes, giants, gods and spirits sound like themselves through processing, and choose whether to bake it into files or apply it live in Roblox.

## Mechanism
Professional teams build character voices by processing human performances:
- God of War (2018): a dragon's roar started from a designer's own voice shaped with a throat-modelling plugin and layered with animal, metal, cymbal, dry ice, rock and synth sources; Wulvers used human vocal performances with added low end to separate them from wolves; humanoid enemies kept cleaner vocals so they cut through dense mixes.
- God of War Ragnarok: the Hateful's vocals were recorded new then designed; Draugr vocals were given more tonal quality and tighter envelopes.
- Spider-Man 2's symbiote mixed wet and dry textures (leather creak, stretched rope, bent plastic, mud foley) into a "sonic lexicon".
Processing families: pitch down + formant (bigger), chorus/flanger (robotic, multiple voices), distortion (aggression, radio), ring/tremolo (alien), reverb/echo (godly or spectral), filtering (radio/helmet).

## Application to Smash Universe
| Character type | Treatment | Bake or live |
|---|---|---|
| Robot/cyborg (Cyborg, Ultron-like) | subtle chorus + light distortion + band-pass 300 Hz-5 kHz | bake (consistent) |
| Symbiote (Venom) | two layers: normal + pitched-down copy; wet texture between lines | bake |
| Giant/brute (Hulk, Doomsday) | pitch down 2-4 semitones keeping intelligibility, low-mid boost | bake |
| Helmet/mask (Darth Vader, Iron Man) | mid-focused EQ + slight short reverb | bake or live AudioEqualizer |
| Spectral/god (Sentry void, Ghost Rider) | long tail echo/reverb on line ends | live AudioEcho/AudioReverb so the tail follows the map |
| Comms/radio (Batman to Alfred) | band-pass 500 Hz-3 kHz + light distortion | live AudioFilter + AudioDistortion |

Rules:
- Bake anything that defines the character (keeps loudness measurable and consistent).
- Use live Roblox effects only for context (radio, spatial tail), placed on a per-speaker chain.
- Intelligibility first: if a processed line needs a subtitle to be understood, reduce the processing.
- Effect order matters in Roblox chains (the docs note chorus-then-distortion differs from distortion-then-chorus).

## Failure checklist
- [ ] Processing so heavy the line is unintelligible.
- [ ] Live effects on every voice (CPU and inconsistency).
- [ ] Pitch shifting without formant care (chipmunk or cartoon giant).
- [ ] Loudness measured before processing, not after.

## Sources
- [A Sound Effect: God of War (2018)](https://asoundeffect.com/god-of-war-sound/): read via fetch summary.
- [A Sound Effect: God of War Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary.
- [MobileSyrup: Spider-Man 2](https://mobilesyrup.com/2023/10/19/insomniac-games-marvels-spiderman-2-ps5-tech-interview): read via fetch summary.
- [Roblox audio effects guide](https://create.roblox.com/docs/audio/effects): read (effect types and order).

## Evidence limits
EQ ranges and semitone values are proposals.

## Next exercise
Process one Cyborg line three ways (none, light, heavy), measure loudness after processing, and check intelligibility with subtitles off.

Related: [Index](INDEX.md) · [54 Roblox audio effects reference](54%20Roblox%20audio%20effects%20reference%20for%20combat.md) · [44 Voice line direction](44%20Voice%20line%20direction%20for%20heroes.md) · [67 Superhero power archetypes](67%20Superhero%20power%20sound%20archetypes.md)
