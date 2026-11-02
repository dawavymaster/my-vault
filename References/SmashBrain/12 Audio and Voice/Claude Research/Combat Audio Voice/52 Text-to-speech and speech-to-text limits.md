---
title: Text-to-speech and speech-to-text limits
tags: [research, audio, roblox, tts, voice]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Text-to-speech and speech-to-text limits

**Purpose:** record what Roblox's built-in TTS and speech-to-text can and cannot do for SMASH, so nobody tries to replace hero voices with it.

## Mechanism
Roblox's `AudioTextToSpeech` converts a text string (up to 300 characters per request) into speech using a fixed set of artificial voices selected by `VoiceId`: British, US and Australian male/female voices, two "retro" voices, a host voice, plus Spanish, German, Italian, French and other language voices. It wires like an AudioPlayer (to an emitter for 3D or straight to the output for 2D). Text must follow the Community Standards. Reused phrases can be baked into a normal audio asset with `AssetService:CreateAssetAsync()` instead of generating each time. `AudioSpeechToText` converts spoken audio (e.g. a microphone stream) to text.

## Application to Smash Universe
- **Not for hero voices.** The voices are generic narrators; using them for Batman or Kratos would sound wrong and cheapen the cast.
- **Possible uses:**
  - A neutral **announcer** for round events ("Round start", "Final ten seconds", map name after the vote), using the Host voice, baked to assets with CreateAssetAsync once the lines are final so they load like normal audio.
  - **Placeholder** VO during development for new heroes, clearly marked and replaced before release.
  - Localised announcer lines (Spanish/German/French voices) if SMASH localises later.
- Speech-to-text is not relevant to combat; skip unless voice commands are ever designed.

## Failure checklist
- [ ] TTS used live for every round (latency and moderation calls each time) instead of baked assets.
- [ ] TTS placeholder shipped as a hero voice.
- [ ] Announcer talking over hero lines (needs its own priority: below hero G lines).
- [ ] Text over 300 characters.

## Sources
- [Roblox audio objects guide (text-to-speech section)](https://create.roblox.com/docs/audio/objects): read (300-character limit, voice list, CreateAssetAsync, wiring).
- [Roblox AudioTextToSpeech / AudioSpeechToText API YAML](https://github.com/Roblox/creator-docs/tree/main/content/en-us/reference/engine/classes): downloaded; class summaries read.

## Evidence limits
Voice quality not auditioned. Whether CreateAssetAsync is permitted from live servers or only Studio was not checked.

## Next exercise
Generate the five announcer lines with the Host voice in an offline place and compare against a human-read placeholder for clarity under combat noise.

Related: [Index](INDEX.md) · [53 Roblox modular audio graph](53%20Roblox%20modular%20audio%20graph.md) · [29 Round flow music states](29%20Round%20flow%20music%20states.md) · [44 Voice line direction](44%20Voice%20line%20direction%20for%20heroes.md)
