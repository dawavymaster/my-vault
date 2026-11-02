---
title: AudioPlayer — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioPlayer.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioPlayer.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioPlayer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioPlayer.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to play audio assets.


[AudioPlayer](AudioPlayer.md) is used to play audio assets. It provides a single
**Output** pin which can be connected to other pins via [Wires](Wire.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

**Code Samples:** ["audio-wiring---device-output"]

## Properties

### AudioPlayer.Asset

The asset to be loaded into the [AudioPlayer](AudioPlayer.md).


The asset to be loaded into the [AudioPlayer](AudioPlayer.md). If
[AutoLoad](AudioPlayer.md) is `true`, the asset loads
immediately once this property is assigned. When loading is complete,
[IsReady](AudioPlayer.md) becomes `true`.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioPlayer.AssetId

The asset to be loaded into the [AudioPlayer](AudioPlayer.md).


The asset to be loaded into the [AudioPlayer](AudioPlayer.md). If
[AutoLoad](AudioPlayer.md) is `true`, the asset loads
immediately once this property is assigned. When loading is complete,
[IsReady](AudioPlayer.md) becomes `true`.


**Type:** string

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property is deprecated; use `Class.AudioPlayer.Asset|Asset` instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Audio"]

### AudioPlayer.AudioContent

The audio content to be loaded into the [AudioPlayer](AudioPlayer.md).


The audio content to be loaded into the [AudioPlayer](AudioPlayer.md). If
[AutoLoad](AudioPlayer.md) is `true`, the asset loads
immediately once this property is assigned. When loading is complete,
[IsReady](AudioPlayer.md) becomes `true`.


**Type:** Content

**Tags:** ["Hidden"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioPlayer.AutoLoad

Controls whether [Asset](AudioPlayer.md) loads automatically once
assigned.


Controls whether [Asset](AudioPlayer.md) loads automatically once
assigned. If `false`, the asset will load upon the first attempt to play.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioPlayer.AutoPlay

Denotes whether this [AudioPlayer](AudioPlayer.md) starts playing as soon as it
spawns in for the first time.


Denotes whether this [AudioPlayer](AudioPlayer.md) starts playing as soon as it
enters the [DataModel](DataModel.md) for the first time. This only applies to
[AudioPlayers](AudioPlayer.md) that are created or deserialized locally,
and does not apply to [AudioPlayers](AudioPlayer.md) generated via
replication. This property is primarily used at edit time in Studio to
have an [AudioPlayer](AudioPlayer.md) begin when entering a play session.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioPlayer.IsPlaying

Denotes whether this [AudioPlayer](AudioPlayer.md) is currently playing or planning
to play.


Denotes whether this [AudioPlayer](AudioPlayer.md) is currently playing or planning
to play. This property is read-only, but replicates. To play and stop an
[AudioPlayer](AudioPlayer.md) at runtime, use the [Play()](AudioPlayer.md)
and [Stop()](AudioPlayer.md) methods.


**Type:** boolean

**Security:** {"read": "None", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Audio"]

### AudioPlayer.IsReady

Denotes whether this [AudioPlayer](AudioPlayer.md) is loaded, buffered, and ready to
play.


Denotes whether this [AudioPlayer](AudioPlayer.md) is loaded, buffered, and ready to
play. Although uncommon, [AudioPlayers](AudioPlayer.md) may have their
assets unloaded at runtime if there is extreme memory pressure, in which
case [IsReady](AudioPlayer.md) will become false.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Audio"]

### AudioPlayer.Looping

Controls whether this [AudioPlayer](AudioPlayer.md) loops.


Controls whether this [AudioPlayer](AudioPlayer.md) loops when exceeding the end of
its [TimeLength](AudioPlayer.md),
[LoopRegion](AudioPlayer.md), or
[PlaybackRegion](AudioPlayer.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioPlayer.LoopRegion

A range, in seconds, denoting a desired loop start and loop end within the
[PlaybackRegion](AudioPlayer.md) of this
[AudioPlayer](AudioPlayer.md).


A range, in seconds, denoting a desired loop start and loop end within the
[PlaybackRegion](AudioPlayer.md) of this
[AudioPlayer](AudioPlayer.md).

If the [LoopRegion](AudioPlayer.md) minimum is **greater**
than the [PlaybackRegion](AudioPlayer.md) minimum, the
loop starts from the [LoopRegion](AudioPlayer.md) minimum.

If the [LoopRegion](AudioPlayer.md) minimum is **less** than
the [PlaybackRegion](AudioPlayer.md) minimum, the loop
starts from the [PlaybackRegion](AudioPlayer.md) minimum.

If the [LoopRegion](AudioPlayer.md) maximum is **greater**
than the [PlaybackRegion](AudioPlayer.md) maximum, the
loop ends at the [PlaybackRegion](AudioPlayer.md)
maximum.

If the [LoopRegion](AudioPlayer.md) maximum is **less** than
the [PlaybackRegion](AudioPlayer.md) maximum, the loop
ends at exactly the [LoopRegion](AudioPlayer.md) maximum.

If the [LoopRegion](AudioPlayer.md) minimum **equals** the
[LoopRegion](AudioPlayer.md) maximum, the [AudioPlayer](AudioPlayer.md)
uses the [PlaybackRegion](AudioPlayer.md) property
instead.


**Type:** NumberRange

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Regions

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioPlayer.PlaybackRegion

Range in seconds denoting a desired start time (minimum) and stop time
(maximum) within the [TimeLength](AudioPlayer.md).


Range in seconds denoting a desired start time (minimum) and stop time
(maximum) within the [TimeLength](AudioPlayer.md).

If the [PlaybackRegion](AudioPlayer.md) minimum is
**greater** than 0, the sound begins playing from the
[PlaybackRegion](AudioPlayer.md) minimum time.

If the [PlaybackRegion](AudioPlayer.md) minimum is
**less** than 0, the sound begins playing from 0.

If the [PlaybackRegion](AudioPlayer.md) maximum is
**greater** than the [TimeLength](AudioPlayer.md), the sound
stops at [TimeLength](AudioPlayer.md).

If the [PlaybackRegion](AudioPlayer.md) maximum is
**less** than the [TimeLength](AudioPlayer.md), the sound
stops at exactly the [PlaybackRegion](AudioPlayer.md)
maximum.

If the [PlaybackRegion](AudioPlayer.md) minimum
**equals** the [PlaybackRegion](AudioPlayer.md) maximum,
the sound plays in its entirety.


**Type:** NumberRange

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Regions

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioPlayer.PlaybackSpeed

Controls how quickly the asset will be played, which controls its pitch.


Multiplier controlling how quickly the asset will be played, directly
controlling its perceived pitch. Ranges from 0 to 20.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioPlayer.TimeLength

Denotes the length of the loaded asset.


Denotes the length of the loaded [Asset](AudioPlayer.md) in
seconds.


**Type:** double

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Audio"]

### AudioPlayer.TimePosition

Tracks the current position of the playhead within the asset.


Tracks and controls the current position of the playhead within the
[Asset](AudioPlayer.md), in seconds.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioPlayer.Volume

Controls how loudly the asset will be played.


Volume level which is multiplied onto the output audio stream, controlling
how loudly the asset will be played. Ranges from 0 to 10.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

## Methods

### AudioPlayer:Cancel

Attempts to cancel a pre-planned future `Play` or `Stop` command.


Attempts to cancel a [Play()](AudioPlayer.md) or
[Stop()](AudioPlayer.md) command that was scheduled to occur at a
future time. When [Play()](AudioPlayer.md) or
[Stop()](AudioPlayer.md) is called with an `atTime` argument, the
action is scheduled against
[GetMixerTime()](SoundService.md) and the call returns a
unique `actionId`. Passing that `actionId` to this method prevents the
scheduled action from taking effect.

Returns `true` if the pending action was found and successfully cancelled.
Returns `false` if the action has already occurred, was never scheduled,
or the supplied `actionId` does not correspond to a pending action.


**Parameters**

- actionId (`int64?`): The unique-ID of a pre-planned `Play` or `Stop` command.


**Returns**

- result (`boolean`): Whether the cancellation was successful. Returns false if the action
has already occurred, or otherwise does not exist.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioPlayer:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioPlayer](AudioPlayer.md) has one "Output" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioPlayer:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [AudioPlayer](AudioPlayer.md), there are none.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioPlayer:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [AudioPlayer](AudioPlayer.md), this is `Output` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioPlayer:GetWaveformAsync

Returns a sampling of the waveform data for the loaded
[Asset](AudioPlayer.md).


Returns a sampling of the waveform data for the loaded
[Asset](AudioPlayer.md), allowing you to check the volume of an
asset over its full duration without playing it. Unlike
[AudioAnalyzer](AudioAnalyzer.md), which measures volume levels of a live audio stream
in real time, this method analyzes the asset ahead of time, making it
suitable for waverform visualization or logic that needs audio content
before playback begins.


**Parameters**

- timeRange (`NumberRange`): The start and end time (in seconds) of the segment to read.


- samples (`int`): The number of samples to return for the specified range.


**Returns**

- result (`Array`): A table of `samples` numbers ranging between -1 and 1 representing the
sampled waveform, or an empty table if a waveform could not be read.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioPlayer:Play

Plays the [AudioPlayer](AudioPlayer.md) from wherever its
[TimePosition](AudioPlayer.md) is.


Plays the [AudioPlayer](AudioPlayer.md) from wherever its
[TimePosition](AudioPlayer.md) is. Replicates from server
to client. When `atTime` is provided, the action is scheduled against
[GetMixerTime()](SoundService.md) for sample-accurate,
framerate-independent timing — useful for rhythm games or any scenario
where audio changes must align precisely with a beat.


**Parameters**

- atTime (`double?`): A specific time, based on
[GetMixerTime](SoundService.md), that this
`AudioPlayer` should begin playing at.


**Returns**

- result (`int64?`): If `atTime` was provided, a unique ID, which can be passed to
[Cancel()](AudioPlayer.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioPlayer:Stop

Stops the [AudioPlayer](AudioPlayer.md) wherever its
[TimePosition](AudioPlayer.md) is.


Stops the [AudioPlayer](AudioPlayer.md) wherever its
[TimePosition](AudioPlayer.md) is. Replicates from server
to client. When `atTime` is provided, the action is scheduled against
[GetMixerTime()](SoundService.md) for sample-accurate,
framerate-independent timing, enabling precise beat-synchronized stops or
track transitions.


**Parameters**

- atTime (`double?`): A specific time, based on
[GetMixerTime](SoundService.md), that this
`AudioPlayer` should stop playing at.


**Returns**

- result (`int64?`): If `atTime` was provided, a unique ID, which can be passed to
[Cancel()](AudioPlayer.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioPlayer.Ended

Fires when the [AudioPlayer](AudioPlayer.md) has completed playback and stopped.


Fires after the [AudioPlayer](AudioPlayer.md) has completed playback and stopped.
Note this event will **not** fire for audio with
[Looping](AudioPlayer.md) set to `true` since it continues
playing upon reaching its end. This event will also **not** fire when the
audio is stopped before playback has completed; for this, use
[AudioPlayer:GetPropertyChangedSignal()](AudioPlayer.md) on the
[IsPlaying](AudioPlayer.md) property.

This event is often used to destroy an [AudioPlayer](AudioPlayer.md) when it has
completed playback.


**Security:** None

**Capabilities:** ["Audio"]

### AudioPlayer.Looped

Fires when the [AudioPlayer](AudioPlayer.md) loops.


Event that fires after the [AudioPlayer](AudioPlayer.md) loops. This happens when
the audio reaches the end of its content (or the end of the
[LoopRegion](AudioPlayer.md) if it is active) and
[Looping](AudioPlayer.md) is `true`.

This event does **not** fire if the audio is looped manually by changing
its [TimePosition](AudioPlayer.md).


**Security:** None

**Capabilities:** ["Audio"]

### AudioPlayer.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioPlayer](AudioPlayer.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioPlayer](AudioPlayer.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioPlayer](AudioPlayer.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioPlayer](AudioPlayer.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audioplayer) — 23 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
