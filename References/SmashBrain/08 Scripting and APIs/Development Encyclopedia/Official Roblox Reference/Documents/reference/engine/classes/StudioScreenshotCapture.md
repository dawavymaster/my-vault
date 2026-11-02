---
title: StudioScreenshotCapture — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StudioScreenshotCapture.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StudioScreenshotCapture

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a single screenshot captured from Studio, exposing the resulting
image buffer and the parameters the capture was taken with.


Studio-only capture result that requires plugin security — not available in
published experiences. Produced by
[CaptureScreenshot()](StudioCaptureService.md) and
`CapturePluginGui()`. It holds the encoded image data together with the region
and format used for the capture, and reports progress through
[BufferStatus](StudioScreenshotCapture.md).

The image is populated asynchronously.
[BufferStatus](StudioScreenshotCapture.md) defaults to
[StudioCaptureBufferStatus.NotStarted](../enums/StudioCaptureBufferStatus.md), becomes
[StudioCaptureBufferStatus.Pending](../enums/StudioCaptureBufferStatus.md) while capturing and encoding,
[StudioCaptureBufferStatus.Ready](../enums/StudioCaptureBufferStatus.md) once the image is available, or
[StudioCaptureBufferStatus.Error](../enums/StudioCaptureBufferStatus.md) if capture failed. Retrieve the image
with [GetBuffer()](StudioScreenshotCapture.md), read failure
details with [GetErrors()](StudioScreenshotCapture.md), and
produce a resized copy with
[ScaleAsync()](StudioScreenshotCapture.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### StudioScreenshotCapture.BufferFormat

The pixel format of the image data returned by
[GetBuffer()](StudioScreenshotCapture.md).


The [StudioCaptureScreenshotFormat](../enums/StudioCaptureScreenshotFormat.md) the capture's image data is
encoded in, and therefore the format of the buffer returned by
[GetBuffer()](StudioScreenshotCapture.md). Defaults to
[StudioCaptureScreenshotFormat.RGBA8](../enums/StudioCaptureScreenshotFormat.md), in which the buffer holds four
bytes (red, green, blue, alpha) per pixel; when
[StudioCaptureScreenshotFormat.PNG](../enums/StudioCaptureScreenshotFormat.md), the buffer holds a PNG-encoded
image. This property is read-only and reflects the `Format` requested when
the capture was created.


**Type:** StudioCaptureScreenshotFormat

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

### StudioScreenshotCapture.BufferStatus

Reflects the current state of the capture as its image data is produced.


The [StudioCaptureBufferStatus](../enums/StudioCaptureBufferStatus.md) describing where the capture is in
its lifecycle. Defaults to [StudioCaptureBufferStatus.NotStarted](../enums/StudioCaptureBufferStatus.md), is
set to [StudioCaptureBufferStatus.Pending](../enums/StudioCaptureBufferStatus.md) while the image is being
captured and encoded, becomes [StudioCaptureBufferStatus.Ready](../enums/StudioCaptureBufferStatus.md) once
the image data is available, and becomes
[StudioCaptureBufferStatus.Error](../enums/StudioCaptureBufferStatus.md) if the capture fails. Only when the
value is [StudioCaptureBufferStatus.Ready](../enums/StudioCaptureBufferStatus.md) does
[GetBuffer()](StudioScreenshotCapture.md) return image data;
otherwise that method raises an error. This property is read-only.


**Type:** StudioCaptureBufferStatus

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

### StudioScreenshotCapture.OriginalSize

The size, in pixels, of the region available for capture from
[Position](StudioScreenshotCapture.md) to the edge of the
Studio view.


The pixel size of the capturable region measured from
[Position](StudioScreenshotCapture.md) to the bottom-right
corner of the Studio view, computed as the screen resolution minus the
capture position and clamped to be non-negative. It describes the source
area before any cropping or scaling, as distinct from
[Resolution](StudioScreenshotCapture.md), which is the pixel
size of the encoded image. This property is read-only.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

### StudioScreenshotCapture.Position

The top-left corner, in pixels, of the captured region within the Studio
view.


The pixel offset of the top-left corner of the captured region from the
top-left of the Studio view. It reflects the `Position` supplied when the
capture was requested, defaulting to `(0, 0)` when none is given. This
property is read-only.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

### StudioScreenshotCapture.Resolution

The pixel dimensions of the captured image.


The width and height, in pixels, of the encoded image held by the capture.
It is set once the image has been captured and encoded (when
[BufferStatus](StudioScreenshotCapture.md) becomes
[StudioCaptureBufferStatus.Ready](https://create.roblox.com/docs/reference/engine/enums/StudioCaptureBufferStatus.md%29), and for a capture produced by
[ScaleAsync()](StudioScreenshotCapture.md) it equals the
requested output size. This property is read-only.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

### StudioScreenshotCapture.UICaptureMode

Indicates which user-interface layers were included in the capture.


The [UICaptureMode](../enums/UICaptureMode.md) that determines which user interface is
composited into the captured image. Defaults to [UICaptureMode.All](../enums/UICaptureMode.md),
meaning all UI is included, and reflects the `UICaptureMode` requested
when the capture was created. This property is read-only.


**Type:** UICaptureMode

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

## Methods

### StudioScreenshotCapture:GetBuffer

Returns the captured image data as a buffer in the capture's pixel format.


Returns the captured screenshot as a `buffer` encoded in the capture's
[BufferFormat](StudioScreenshotCapture.md). This method
only succeeds when
[BufferStatus](StudioScreenshotCapture.md) is
[StudioCaptureBufferStatus.Ready](../enums/StudioCaptureBufferStatus.md); if the image is not yet available
or the capture failed, it raises an error instead of returning a buffer.


**Returns**

- result (`buffer`): A buffer containing the captured image data in the capture's
[BufferFormat](StudioScreenshotCapture.md).


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioScreenshotCapture:GetErrors

Returns an array of error messages recorded during the capture.


Returns an array of the error messages recorded for this capture. The
array is empty when no errors have occurred; when
[BufferStatus](StudioScreenshotCapture.md) is
[StudioCaptureBufferStatus.Error](../enums/StudioCaptureBufferStatus.md), it contains one or more messages
describing why the capture or scale failed.


**Returns**

- result (`Array`): An array of strings describing any errors that occurred during the
capture.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioScreenshotCapture:ScaleAsync

Produces a new capture containing a resized copy of this capture's image.


Returns a new [StudioScreenshotCapture](StudioScreenshotCapture.md) whose image is computed from
this capture, resized to `newSize` using the given [ResamplerMode](../enums/ResamplerMode.md).
The original capture is not modified. [ResamplerMode.Default](../enums/ResamplerMode.md)
resamples with bilinear filtering, while [ResamplerMode.Pixelated](../enums/ResamplerMode.md)
uses nearest-neighbor (point) sampling; the scaled capture inherits this
capture's [Position](StudioScreenshotCapture.md),
[OriginalSize](StudioScreenshotCapture.md),
[BufferFormat](StudioScreenshotCapture.md), and
[UICaptureMode](StudioScreenshotCapture.md).

This method yields until the scaled image has been encoded. It errors if
`newSize` is not positive, or if this capture's
[BufferStatus](StudioScreenshotCapture.md) is not
[StudioCaptureBufferStatus.Ready](../enums/StudioCaptureBufferStatus.md).


**Parameters**

- strategy (`ResamplerMode`): The [ResamplerMode](../enums/ResamplerMode.md) used to resample the image.
[ResamplerMode.Default](../enums/ResamplerMode.md) applies bilinear filtering;
[ResamplerMode.Pixelated](../enums/ResamplerMode.md) applies nearest-neighbor (point)
sampling.


- newSize (`Vector2`): The width and height, in pixels, of the scaled image.


**Returns**

- result (`StudioScreenshotCapture`): A new [StudioScreenshotCapture](StudioScreenshotCapture.md) whose image is this capture
scaled to `newSize`.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#studioscreenshotcapture) — 9 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
