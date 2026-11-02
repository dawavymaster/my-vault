---
title: ListenerLocation — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ListenerLocation.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ListenerLocation.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ListenerLocation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ListenerLocation.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Enum used with [SoundService.DefaultListenerLocation](../classes/SoundService.md) to determine where
an [AudioListener](../classes/AudioListener.md) is placed by default.


Enum used with [SoundService.DefaultListenerLocation](../classes/SoundService.md) to determine where
an [AudioListener](../classes/AudioListener.md) is placed by default.


## Items

### Default

Behavior depends on the value of
[VoiceChatService.EnableDefaultVoice](../classes/VoiceChatService.md) and
[VoiceChatService.UseAudioApi](../classes/VoiceChatService.md). When using the default voice setup
with the audio API, this behaves similarly to `Camera`.


**Value:** 0

### None

No [AudioListener](../classes/AudioListener.md) will be created by default, but they can be
created separately by scripts.


**Value:** 1

### Character

All of the following, resulting in the world being heard from the position
of your character while matching the orientation of your camera.

- An [Attachment](../classes/Attachment.md) will be created and parented to the
  [PrimaryPart](../classes/Model.md) of the local player's
  [Character](../classes/Player.md) model.

- An [AudioListener](../classes/AudioListener.md) will be created and parented to the
  [Attachment](../classes/Attachment.md).

- An [AudioDeviceOutput](../classes/AudioDeviceOutput.md) will be created and parented to
  [SoundService](../classes/SoundService.md).

- A [Wire](../classes/Wire.md) will be created and parented to the previously-created
  [AudioListener](../classes/AudioListener.md). The wire's
  [SourceInstance](../classes/Wire.md) will be set to the
  previously-created [AudioListener](../classes/AudioListener.md) and its
  [TargetInstance](../classes/Wire.md) will be set to the
  previously-created [AudioDeviceOutput](../classes/AudioDeviceOutput.md).

- The previously-created [Attachment](../classes/Attachment.md) will be updated once per frame
  to face the same direction as [Workspace.CurrentCamera](../classes/Workspace.md).


**Value:** 2

### Camera

All of the following, resulting in the world being heard from the
perspective (postition and orientation) of the camera.

- An [AudioListener](../classes/AudioListener.md) will be created and parented to
  [Workspace.CurrentCamera](../classes/Workspace.md).
- An [AudioDeviceOutput](../classes/AudioDeviceOutput.md) will be created and parented to
  [SoundService](../classes/SoundService.md).
- A [Wire](../classes/Wire.md) will be created and parented to the previously-created
  [AudioListener](../classes/AudioListener.md). The wire's
  [SourceInstance](../classes/Wire.md) will be set to the
  previously-created [AudioListener](../classes/AudioListener.md) and its
  [TargetInstance](../classes/Wire.md) will be set to the
  previously-created [AudioDeviceOutput](../classes/AudioDeviceOutput.md).


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
