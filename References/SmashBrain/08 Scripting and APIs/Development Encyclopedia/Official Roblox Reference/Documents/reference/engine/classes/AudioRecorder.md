---
title: AudioRecorder — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioRecorder.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioRecorder.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioRecorder

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioRecorder.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Records audio streams in-experience.


**This API is in development and is not available yet.**

`AudioRecorder` records audio streams in-experience with a fixed time limit of
60 seconds. The results can be loaded into an [AudioPlayer](AudioPlayer.md) for
playback.

At this time, [AudioDeviceInput](AudioDeviceInput.md) cannot be recorded. The
[GetUnrecordableInstancesAsync()](AudioRecorder.md)
method can be used to check specifically which instances aren't recordable.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotBrowsable"]

**Memory Category:** Internal

**Code Samples:** ["audio-recorder"]

## Properties

### AudioRecorder.IsRecording

Whether the `AudioRecorder` is currently recording.


Returns whether the `AudioRecorder` is currently recording.


**Type:** boolean

**Security:** {"read": "None", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioRecorder.TimeLength

The current length of the recording in seconds.


Returns the current length of the recording in seconds.


**Type:** double

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Audio"]

## Methods

### AudioRecorder:CanRecordAsync

Returns whether the `AudioRecorder` can currently record.


Returns whether the `AudioRecorder` can currently record. For instance,
this will return `false` if the current recording data has reached the
recording time limit. To clear the recording, use
[Clear()](AudioRecorder.md).


**Returns**

- result (`boolean`): `true` if recording is possible, `false` otherwise.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioRecorder:Clear

Clears out the recording from the `AudioRecorder`.


Clears out the recording from the `AudioRecorder`.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioRecorder:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioRecorder](AudioRecorder.md) has one "Input" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioRecorder:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [AudioRecorder](AudioRecorder.md), this is `Input` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioRecorder:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [AudioRecorder](AudioRecorder.md), there are none.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioRecorder:GetTemporaryContent

Returns a `Content` object representing the current audio recording.


Returns recorded content that can be played back with [AudioPlayer](AudioPlayer.md).
The content retrieved from this method is only valid in the current
session.


**Returns**

- result (`Content`): A temporary `Content` ID that can be used with [AudioPlayer](AudioPlayer.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioRecorder:GetUnrecordableInstancesAsync

Returns any instances which cannot be recorded.


Traverses the audio graph, starting from this recorder's inputs, to find
unrecordable instances. Currently, [AudioDeviceInput](AudioDeviceInput.md) is not
recordable.


**Returns**

- result (`List<Instance>`): A table of [Instances](Instance.md) that are not recordable.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioRecorder:RecordAsync

Starts recording audio.


Starts recording audio. If
[CanRecordAsync()](AudioRecorder.md) returns `true`,
recording begins. If recording cannot begin, this method produces an
error.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioRecorder:Stop

Stops recording audio.


Stops recording audio.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioRecorder.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioRecorder](AudioRecorder.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioRecorder](AudioRecorder.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioRecorder](AudioRecorder.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioRecorder](AudioRecorder.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audiorecorder) — 8 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
