---
title: VideoFrame — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/VideoFrame.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoFrame.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VideoFrame

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoFrame.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A GUI object that renders a rectangle, like a [Frame](Frame.md) does, with a
moving video image.


A VideoFrame renders a rectangle, like a [Frame](Frame.md) does, with a moving
video image. The video must be from a file uploaded to the Roblox website.

The video is scaled to fit the entirety of the rectangle, but looks best when
displayed at its native resolution.

## 2D and 3D Sound

A VideoFrame placed underneath [SurfaceGui](SurfaceGui.md) on a [BasePart](BasePart.md) will
emit its sound from that part's [BasePart.Position](BasePart.md).

A VideoFrame exhibits the Doppler effect, meaning its frequency and pitch
varies with the relative motion of whatever part it is attached to.

The volume of the VideoFrame will be determined by the distance between the
client's sound listener (by default the [Camera](Camera.md) position) and the
position of the VideoFrame's part.

A VideoFrame is considered **"global"** if it is not placed underneath
SurfaceGui on a BasePart. In this case, the sound will play at the same volume
throughout the entire place.


**Inherits:** [GuiObject](GuiObject.md)

**Memory Category:** Gui

**Code Samples:** ["creating-and-playing-a-video"]

## Properties

### VideoFrame.IsLoaded

Indicates when the [VideoFrame.Video](VideoFrame.md) has loaded from Roblox servers
and is ready to play.


This property will be true when the [VideoFrame.Video](VideoFrame.md) has loaded
from Roblox servers and is ready to play.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Audio", "UI"]

### VideoFrame.Looped

Sets whether or not the [VideoFrame.Video](VideoFrame.md) repeats once it has
finished when it is playing.


This property sets whether or not the [VideoFrame.Video](VideoFrame.md) repeats
once it has finished when it is playing.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

### VideoFrame.MaximumResolution

Internal-only. Caps the resolution the video is allowed to stream at,
expressed as an [VideoSampleSize](../enums/VideoSampleSize.md).


Internal-only. Caps the resolution the video is allowed to stream at, as
an [VideoSampleSize](../enums/VideoSampleSize.md) rather than exact pixel dimensions.

The video may still stream below the cap on a slow connection. Defaults to
[VideoSampleSize.Full](../enums/VideoSampleSize.md).


**Type:** VideoSampleSize

**Tags:** ["Hidden"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI", "InternalTest"]

### VideoFrame.Playing

Indicates whether the [VideoFrame.Video](VideoFrame.md) is currently playing. It
can be set to start or pause playback.


This property indicates whether the [VideoFrame.Video](VideoFrame.md) is currently
playing. It can be set to start or pause playback as an alternative to the
[VideoFrame:Play()](VideoFrame.md) and [VideoFrame:Pause()](VideoFrame.md) functions.


**Type:** boolean

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

### VideoFrame.Resolution

Gets the original source resolution of the [VideoFrame.Video](VideoFrame.md) file.


This property gets the original source resolution of the
[VideoFrame.Video](VideoFrame.md) file.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Audio", "UI"]

### VideoFrame.RollOffMaxDistance

The maximum distance, in studs, a listener can be from the video's part
and still hear its audio.


The maximum distance, in studs, a client's listener can be from the
[VideoFrame](VideoFrame.md)'s part and still hear its audio. Defaults to `10000`.

This property only affects playback when the [VideoFrame](VideoFrame.md) is 3D, as
described in the class's "2D and 3D Sound" section; it has no effect on a
global [VideoFrame](VideoFrame.md). How `RollOffMaxDistance` affects the
attenuation of the sound depends on the
[RollOffMode](VideoFrame.md) property.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

### VideoFrame.RollOffMinDistance

The minimum distance, in studs, at which the video's audio starts to
attenuate.


The minimum distance, in studs, at which the [VideoFrame](VideoFrame.md)'s audio
begins to attenuate (decrease in volume). Defaults to `1`.

This property only affects playback when the [VideoFrame](VideoFrame.md) is 3D, as
described in the class's "2D and 3D Sound" section; it has no effect on a
global [VideoFrame](VideoFrame.md). How `RollOffMinDistance` affects the
attenuation of the sound depends on the
[RollOffMode](VideoFrame.md) property.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

### VideoFrame.RollOffMode

Controls how the video's audio volume attenuates with distance.


Controls how the volume of the [VideoFrame](VideoFrame.md)'s audio attenuates
(fades out) as the distance between the listener and the video's part
changes. Defaults to [RollOffMode.Inverse](../enums/RollOffMode.md).

This property only affects playback when the [VideoFrame](VideoFrame.md) is 3D, as
described in the class's "2D and 3D Sound" section; it has no effect on a
global [VideoFrame](VideoFrame.md). For details on the different modes, see
[RollOffMode](../enums/RollOffMode.md).


**Type:** RollOffMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

### VideoFrame.TimeLength

Indicates the length of the [VideoFrame.Video](VideoFrame.md) in seconds.


This property indicates the length of the [VideoFrame.Video](VideoFrame.md) in
seconds. If the video is not loaded, this value will be 0.


**Type:** double

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Audio", "UI"]

### VideoFrame.TimePosition

Indicates the progress in seconds of the [VideoFrame.Video](VideoFrame.md).


This property indicates the progress in seconds of the
[VideoFrame.Video](VideoFrame.md). It can be changed to move the playback position
of the video both before and during playback.


**Type:** double

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

### VideoFrame.Video

The content ID of the video file a [VideoFrame](VideoFrame.md) object is associated
with.


The content ID of the video file a [VideoFrame](VideoFrame.md) object is associated
with. To save resources and improve performance, set this property to `""`
when the [VideoFrame](VideoFrame.md) is not visible or in use.


**Code Samples:** ["creating-and-playing-a-video"]

**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

### VideoFrame.VideoContent

The video content a [VideoFrame](VideoFrame.md) is associated with, as either an
asset content ID (same value as [Video](https://create.roblox.com/docs/reference/engine/classes/VideoFrame.md%29) or a
direct reference to a [VideoCapture](VideoCapture.md) object for local screen
recordings.


The video content a [VideoFrame](VideoFrame.md) object is associated with. Setting
this property is equivalent to setting [Video](VideoFrame.md), and
reading it returns a content ID equal to [Video](VideoFrame.md).

When referencing a video by content ID, build the value with the
corresponding [Content](../datatypes/Content.md) constructor:
[Content.fromAssetId()](../datatypes/Content.md) for a numeric asset ID, or
[Content.fromUri()](../datatypes/Content.md) for an `rbxassetid://` URI.

Unlike [Video](VideoFrame.md), which only accepts a content ID
string, `VideoContent` can also hold a direct reference to a
[VideoCapture](VideoCapture.md) object, such as one retrieved through
[CaptureService:ReadCapturesFromGalleryAsync()](CaptureService.md). This lets a local
screen recording play back on the `VideoFrame` without first uploading it
to Roblox. Build the value with [Content.fromObject()](../datatypes/Content.md), for
example `videoFrame.VideoContent = Content.fromObject(capture)`.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

### VideoFrame.Volume

Indicates how loud the [VideoFrame.Video](VideoFrame.md) is currently playing back.


This property determines how loud the [VideoFrame.Video](VideoFrame.md) plays back.
It can be set to a number between 0 and 100.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "UI"]

## Methods

### VideoFrame:Pause

Sets [VideoFrame.Playing](VideoFrame.md) to `false`, pausing playback if the
[VideoFrame.Video](VideoFrame.md) is playing.


Sets [VideoFrame.Playing](VideoFrame.md) to `false`, pausing playback if the
[VideoFrame.Video](VideoFrame.md) is playing.

As [VideoFrame.TimePosition](VideoFrame.md) is not reset, when the video is resumed
it will continue from its previous position.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "UI"]

### VideoFrame:Play

Sets [VideoFrame.Playing](VideoFrame.md) to `true`, playing the
[VideoFrame.Video](VideoFrame.md) from the current [VideoFrame.TimePosition](VideoFrame.md).


Sets [VideoFrame.Playing](VideoFrame.md) to `true`, playing the
[VideoFrame.Video](VideoFrame.md) from the current [VideoFrame.TimePosition](VideoFrame.md).
To save resources and improve performance, set the
[VideoFrame.Video](VideoFrame.md) property to `""` when the [VideoFrame](VideoFrame.md) is
not visible or in use.


**Code Samples:** ["creating-and-playing-a-video"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "UI"]

## Events

### VideoFrame.DidLoop

Fires whenever the [VideoFrame.Video](VideoFrame.md) loops.


An event that fires whenever the [VideoFrame.Video](VideoFrame.md) loops. Returns
the content ID of the video.


**Parameters**

- video (`string`): The content ID of the video that looped.


**Security:** None

**Capabilities:** ["Audio", "UI"]

### VideoFrame.Ended

Fires when the [VideoFrame.Video](VideoFrame.md) has completed playback and
stopped.


This event fires when the [VideoFrame.Video](VideoFrame.md) has completed playback
and stopped.


**Parameters**

- video (`string`): The content ID of the paused that ended.


**Security:** None

**Capabilities:** ["Audio", "UI"]

### VideoFrame.Loaded

Fires when the [VideoFrame.Video](VideoFrame.md) is loaded.


This event fires when the [VideoFrame.Video](VideoFrame.md) is loaded.


**Parameters**

- video (`string`): The content ID of the loaded video.


**Security:** None

**Capabilities:** ["Audio", "UI"]

### VideoFrame.Paused

This event fires whenever the [VideoFrame.Video](VideoFrame.md) is paused using
[VideoFrame:Pause()](VideoFrame.md) or by setting [VideoFrame.Playing](VideoFrame.md) to
false.


This event fires whenever the [VideoFrame.Video](VideoFrame.md) is paused using
[VideoFrame:Pause()](VideoFrame.md) or by setting [VideoFrame.Playing](VideoFrame.md) to
false.


**Parameters**

- video (`string`): The content ID of the paused video.


**Security:** None

**Capabilities:** ["Audio", "UI"]

### VideoFrame.Played

Fires whenever the [VideoFrame.Video](VideoFrame.md) is played using the
[VideoFrame:Play()](VideoFrame.md) function or by setting
[VideoFrame.Playing](VideoFrame.md) to true.


This event fires whenever the [VideoFrame.Video](VideoFrame.md) is played using the
[VideoFrame:Play()](VideoFrame.md) function or by setting
[VideoFrame.Playing](VideoFrame.md) to true.


**Parameters**

- video (`string`): The content ID of the played video.


**Security:** None

**Capabilities:** ["Audio", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#videoframe) — 19 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
