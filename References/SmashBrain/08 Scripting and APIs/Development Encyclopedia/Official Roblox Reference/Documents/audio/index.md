---
title: Audio — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: audio/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/audio/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Audio

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/audio/index.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Adding audio to your games is crucial for elevating your games to new heights. By strategically using positional and non-positional audio, you can immerse players into your worlds, provide them useful feedback for their actions, and direct their attention to what they need to do to be successful in their objectives.

## Audio assets

You can import [audio assets](assets.md) that you're certain you have permission to use, such as audio that you make yourself. However, Roblox's [Creator Store](../production/creator-store.md) provides you a wide variety of free-to-use audio assets, including more than 100,000 professionally-produced sound effects and music tracks from top audio and music partners.

## Audio objects

Roblox offers many different types of [audio objects](objects.md) that you can use to play and modify your audio until it meets your game's design requirements:

- The [AudioPlayer](../reference/engine/classes/AudioPlayer.md) object loads and plays the **audio file** using a set [audio asset ID](assets.md).
- The [AudioEmitter](../reference/engine/classes/AudioEmitter.md) object is a **virtual speaker** that emits audio into the 3D environment.
- The [AudioListener](../reference/engine/classes/AudioListener.md) object is a **virtual microphone** that picks up audio from the 3D environment.
- The [AudioDeviceOutput](../reference/engine/classes/AudioDeviceOutput.md) object is a **physical hardware device** within the real world, such as a speaker or headphones.
- The [AudioDeviceInput](../reference/engine/classes/AudioDeviceInput.md) object is a **physical microphone** within the real world.
- The [AudioTextToSpeech](../reference/engine/classes/AudioTextToSpeech.md) object converts **text to audio** using an artificial voice.
- The [AudioSpeechToText](../reference/engine/classes/AudioSpeechToText.md) object converts **audio to text**.
- [Wires](../reference/engine/classes/Wire.md) carry audio streams from one object to another.

Using these objects, you can either set audio to play automatically at runtime, or trigger it to play from scripts. For practical applications of these audio objects, see the [Add 2D audio](../tutorials/use-case-tutorials/audio/add-2D-audio.md), [Add 3D audio](../tutorials/use-case-tutorials/audio/add-3D-audio.md), [Add text-to-speech](../tutorials/use-case-tutorials/audio/add-text-to-speech.md), [Add speech-to-text](../tutorials/use-case-tutorials/audio/speech-to-text.md), and [Add voice chat](../tutorials/use-case-tutorials/audio/add-voice-chat.md) tutorials.

## Audio effects

[Audio effects](effects.md) non-destructively modify or enhance audio streams from [AudioPlayer](../reference/engine/classes/AudioPlayer.md) objects. You can apply these effects to make your environments more captivating and immersive, such as using a [AudioEqualizer](../reference/engine/classes/AudioEqualizer.md) object to make rain sound muffled, [AudioCompressor](../reference/engine/classes/AudioCompressor.md) object to control a sound's maximum volume, or [AudioReverb](../reference/engine/classes/AudioReverb.md) to add more realistic reflections of sound in interior spaces.

Related: [Subject index](../../Indexes/audio.md) · [Reference home](../../INDEX.md)
