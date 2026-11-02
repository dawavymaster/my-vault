---
title: Sound — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: sound/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/sound/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Sound

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/sound/index.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

There is a newer set of [audio objects](../audio/objects.md) and [effects](../audio/effects.md) that offer more control and address robust use cases. For more information, see [Audio](../audio/index.md).



Sound effects and music enhance your games and make them more immersive. You can import your own [audio assets](../audio/assets.md) or search for free-to-use audio in the [Creator Store](../production/creator-store.md), play audio through [Sound](../reference/engine/classes/Sound.md) or objects, and enhance audio playback through [dynamic effects](#dynamic-effects).

## Sound objects

A [sound object](objects.md) emits audio within a game. Roblox assigns each [audio asset](../audio/assets.md) a unique ID that you can assign to [Sound](../reference/engine/classes/Sound.md) objects to play a specific sound effect or music track. You can either set this audio to play automatically at runtime, or trigger it to play from scripts.

The location of where you place a [Sound](../reference/engine/classes/Sound.md) object in the [Explorer](../studio/explorer.md) hierarchy affects how users hear audio. If you want users to only hear audio near a specific position, you must parent the [Sound](../reference/engine/classes/Sound.md) object to a 3D object or [Attachment](../reference/engine/classes/Attachment.md) to behave as positional audio. If you want users to hear audio regardless of their position, you must insert the [Sound](../reference/engine/classes/Sound.md) object directly into [Workspace](../reference/engine/classes/Workspace.md) or [SoundService](../reference/engine/classes/SoundService.md) to behave as background audio.

## Sound groups

A [sound group](groups.md) acts as an audio mixer for multiple audio objects, such as [Sound](../reference/engine/classes/Sound.md) objects or additional [SoundGroups](../reference/engine/classes/SoundGroup.md), allowing you to control the volume and dynamic effects properties of multiple audio signals at once.

## Dynamic effects

[Dynamic effects](dynamic-effects.md) modify or enhance the audio of individual [Sound](../reference/engine/classes/Sound.md) objects or an entire [SoundGroup](../reference/engine/classes/SoundGroup.md). You can apply these effects to make audio more immersive within the game, such as using [EqualizerSoundEffect](../reference/engine/classes/EqualizerSoundEffect.md) to make rain sound muffled, [CompressorSoundEffect](../reference/engine/classes/CompressorSoundEffect.md) to control a sound's maximum volume, or [ReverbSoundEffect](../reference/engine/classes/ReverbSoundEffect.md) to add more realistic reflections of sound in interior spaces.

Related: [Subject index](../../Indexes/sound.md) · [Reference home](../../INDEX.md)
