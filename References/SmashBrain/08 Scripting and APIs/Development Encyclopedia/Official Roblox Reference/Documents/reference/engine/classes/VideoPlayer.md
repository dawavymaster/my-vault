---
title: VideoPlayer — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/VideoPlayer.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoPlayer.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VideoPlayer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoPlayer.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to play video assets.


An instance for playing video assets. It can be connected to a
[VideoDisplay](VideoDisplay.md) via a [Wire](Wire.md) to show the video and can be connected
to audio instances via a [Wire](Wire.md) to play the audio track.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotBrowsable"]

**Memory Category:** Instances

**Code Samples:** ["video-player-server", "video-player-client"]

## Properties

### VideoPlayer.AutoLoadInStudio

Loads the [VideoContent](VideoPlayer.md) while in Studio
Edit mode.


By default, [VideoContent](VideoPlayer.md) does not load
while in Studio Edit mode and shows no output when wired to
[VideoDisplay](VideoDisplay.md) to reduce studio memory usage. Toggle this option to
load [VideoContent](VideoPlayer.md) while in Studio Edit
mode.


**Type:** boolean

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Debug

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Audio", "UI"]

### VideoPlayer.AutoPlayInStudio

Plays the [VideoContent](VideoPlayer.md) while in Studio
Edit mode.


Plays the [VideoContent](VideoPlayer.md) while in Studio
Edit mode. [AutoLoadInStudio](VideoPlayer.md) must be
on for this option to show.


**Type:** boolean

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Debug

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Audio", "UI"]

### VideoPlayer.IsLoaded

Indicates when the [VideoContent](VideoPlayer.md) has
loaded and is ready to play.


This property is true when the
[VideoContent](VideoPlayer.md) has loaded and is ready to
play.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Audio", "UI"]

### VideoPlayer.IsPlaying

Denotes whether this [VideoPlayer](VideoPlayer.md) is currently playing.


Denotes whether this [VideoPlayer](VideoPlayer.md) is currently playing. This
property is read-only, but replicates. To play and pause a
[VideoPlayer](VideoPlayer.md) at runtime, use the [Play()](VideoPlayer.md)
and [Pause()](VideoPlayer.md) methods.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Audio", "UI"]

### VideoPlayer.Looping

Controls whether this [VideoPlayer](VideoPlayer.md) loops.


Controls whether this [VideoPlayer](VideoPlayer.md) loops after reaching the end of
its [TimeLength](VideoPlayer.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

### VideoPlayer.MaximumResolution

Caps the resolution of decoded video frames for this [VideoPlayer](VideoPlayer.md).


The maximum resolution, as an [VideoSampleSize](../enums/VideoSampleSize.md) value, that the video
decoder produces when playing this [VideoPlayer](VideoPlayer.md). Defaults to
[VideoSampleSize.Full](../enums/VideoSampleSize.md), which doesn't limit the decoded resolution.
Lower [VideoSampleSize](../enums/VideoSampleSize.md) values reduce the resolution the decoder
outputs, which can lower memory usage on constrained devices.


**Type:** VideoSampleSize

**Tags:** ["Hidden"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI", "InternalTest"]

### VideoPlayer.PlaybackSpeed

Controls the speed at which the video is played.


Multiplier that controls how quickly the video plays, directly controlling
the perceived pitch of the audio track. Ranges from 0 to 1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

### VideoPlayer.Resolution

Gets the original source resolution of the
[VideoContent](VideoPlayer.md) file.


This property gets the original source resolution of the
[VideoContent](VideoPlayer.md) file.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Audio", "UI"]

### VideoPlayer.TimeLength

Indicates the length of the [VideoContent](VideoPlayer.md)
in seconds.


This property indicates the length of the
[VideoContent](VideoPlayer.md) in seconds. If the video is
not loaded, this value is 0.


**Type:** double

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Audio", "UI"]

### VideoPlayer.TimePosition

Indicates the progress in seconds of the
[VideoContent](VideoPlayer.md).


This property indicates the progress in seconds of the
[VideoContent](VideoPlayer.md). It can be changed to move
the playback position of the video both before and during playback.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

### VideoPlayer.VideoContent

The asset to be loaded into the [VideoPlayer](VideoPlayer.md).


The content ID of the video file a [VideoPlayer](VideoPlayer.md) object is
associated with. To save resources and improve performance, call the
[Unload()](VideoPlayer.md) method to unload the
[VideoContent](VideoPlayer.md) when the [VideoPlayer](VideoPlayer.md)
is not visible or in use.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

### VideoPlayer.Volume

Controls how loudly the audio track will be played.


Volume level, which is multiplied onto the output audio stream,
controlling how loudly the audio track plays. Ranges from 0 to 3.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

## Methods

### VideoPlayer:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [VideoPlayer](VideoPlayer.md) has one "Output" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "UI"]

### VideoPlayer:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [VideoPlayer](VideoPlayer.md), there are none.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "UI"]

### VideoPlayer:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [VideoPlayer](VideoPlayer.md), this is `Output` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "UI"]

### VideoPlayer:LoadAsync

Loads the [VideoContent](VideoPlayer.md) before it is
played.


[VideoContent](VideoPlayer.md) is typically only loaded
when [Play()](VideoPlayer.md) is called, causing some buffering
delay. This function can preload
[VideoContent](VideoPlayer.md) so that it can be
immediately played when [Play()](VideoPlayer.md) is called.
Loading videos can consume a significant amount of device memory.


**Returns**

- result (`AssetFetchStatus`): An [AssetFetchStatus](../enums/AssetFetchStatus.md) describing the outcome of the load —
[AssetFetchStatus.Success](../enums/AssetFetchStatus.md) once the
[VideoContent](VideoPlayer.md) has loaded, or a failure
status such as [AssetFetchStatus.Failure](../enums/AssetFetchStatus.md) or
[AssetFetchStatus.TimedOut](../enums/AssetFetchStatus.md) if it could not be fetched.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "UI"]

### VideoPlayer:Pause

Pauses the [VideoPlayer](VideoPlayer.md) wherever its
[TimePosition](VideoPlayer.md) is.


Pauses the [VideoPlayer](VideoPlayer.md) wherever its
[TimePosition](VideoPlayer.md) is. Replicates from server
to client.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "UI"]

### VideoPlayer:Play

Plays the [VideoPlayer](VideoPlayer.md) from wherever its
[TimePosition](VideoPlayer.md) is.


Plays the [VideoPlayer](VideoPlayer.md) from wherever its
[TimePosition](VideoPlayer.md) is. Replicates from server
to client. To save resources and improve performance, call the
[Unload()](VideoPlayer.md) method to unload the
[VideoContent](VideoPlayer.md) when the [VideoPlayer](VideoPlayer.md)
is not visible or in use.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "UI"]

### VideoPlayer:Unload

Unloads the [VideoPlayer.VideoContent](VideoPlayer.md) to save resources.


Unloads the [VideoContent](VideoPlayer.md) to save
resources. After calling this method, the
[IsLoaded](VideoPlayer.md) property is false, and the
[TimePosition](VideoPlayer.md) resets to 0. To play the
video again, the [LoadAsync()](VideoPlayer.md) or
[Play()](VideoPlayer.md) method must be called to reload the
video.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "UI"]

## Events

### VideoPlayer.DidEnd

Fires when the [VideoContent](VideoPlayer.md) has completed
playback and stopped.


Fires after the [VideoPlayer](VideoPlayer.md) has completed playback and stopped.
Note this event does **not** fire for videos with
[Looped](VideoPlayer.md) set to `true` since it continues playing
upon reaching its end. This event also does **not** fire when the video is
stopped before playback has completed; for this, use
[VideoPlayer:GetPropertyChangedSignal()](VideoPlayer.md) on the
[IsPlaying](VideoPlayer.md) property.


**Security:** None

**Capabilities:** ["Audio", "UI"]

### VideoPlayer.DidLoop

Fires when the [VideoContent](VideoPlayer.md) loops.


Event that fires after the [VideoPlayer](VideoPlayer.md) loops. This happens when
the video reaches the end of its content. This event does **not** fire if
the video is looped manually by changing its
[TimePosition](VideoPlayer.md).


**Security:** None

**Capabilities:** ["Audio", "UI"]

### VideoPlayer.PlayFailed

Fires when the [VideoPlayer](VideoPlayer.md) fails to load or play its
[VideoContent](VideoPlayer.md).


Fires when the [VideoPlayer](VideoPlayer.md) fails to load or play its
[VideoContent](VideoPlayer.md). The `error` parameter is an
[AssetFetchStatus](../enums/AssetFetchStatus.md) value that describes why the content couldn't be
fetched.


**Parameters**

- error (`AssetFetchStatus`): An [AssetFetchStatus](../enums/AssetFetchStatus.md) value describing why the
[VideoContent](VideoPlayer.md) failed to load.


**Security:** None

**Capabilities:** ["Audio", "UI"]

### VideoPlayer.WiringChanged

Fires when another instance is connected to or disconnected from the
[VideoPlayer](VideoPlayer.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[VideoPlayer](VideoPlayer.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance was connected or disconnected.


- pin (`string`): The pin on the [VideoPlayer](VideoPlayer.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [VideoPlayer](VideoPlayer.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#videoplayer) — 23 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
