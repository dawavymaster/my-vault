---
title: VideoDisplay — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/VideoDisplay.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoDisplay.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VideoDisplay

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoDisplay.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A GUI object that displays video content from a connected [VideoPlayer](VideoPlayer.md).


A [VideoDisplay](VideoDisplay.md) is a GUI object that displays video content from a
[VideoPlayer](VideoPlayer.md) connected via a [Wire](Wire.md). It functions similarly to a
[ImageLabel](ImageLabel.md) but is designed for video playback.


**Inherits:** [GuiObject](GuiObject.md)

**Tags:** ["NotBrowsable"]

**Memory Category:** Gui

## Properties

### VideoDisplay.ResampleMode

Selects the texture resampling mode for the [VideoDisplay](VideoDisplay.md).


Determines how the video looks when it is scaled. By default, the video
smooths out texturing when displayed on the screen larger or smaller than
its size in texture memory. When set to
[Enum.ResamplerMode.Pixelated](../enums/ResamplerMode.md), the video
preserves the sharp edges of pixels.


**Type:** ResamplerMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### VideoDisplay.ScaleType

Determines how a video will scale if displayed in a UI element whose
aspect ratio differs from the source video.


Determines how a video texture is rendered when the UI element's aspect
ratio differs from the source video's aspect ratio.

By default, this property is [ScaleType.Stretch](../enums/ScaleType.md) which will simply
stretch/compact the video texture dimensions so it fits the UI element's
space exactly.


**Type:** ScaleType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### VideoDisplay.TileSize

Sets the tiling size of the [VideoDisplay](VideoDisplay.md).


This property sets the tiling size of the [VideoDisplay](VideoDisplay.md) with a
default of

[UDim2.new(1, 0, 1, 0)](../datatypes/UDim2.md)
. Tiling
starts at the top-left corner of the video. This property is only active
if the [ScaleType](VideoDisplay.md) for the
[VideoDisplay](VideoDisplay.md) is set to [ScaleType.Tile](../enums/ScaleType.md).


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### VideoDisplay.VideoColor3

Determines how a rendered video will be colorized.


Determines how a video is colorized. When set to white, no colorization
occurs. This property is useful for reusing video assets.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### VideoDisplay.VideoRectOffset

The offset in pixels of the sub-area of a video to be displayed.


Allows the partial display of a video in conjunction with
[VideoRectSize](VideoDisplay.md). This property determines
the pixel offset (from the top-left) of the video area to be displayed.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### VideoDisplay.VideoRectSize

Determines the size in pixels of the sub-area of a video to be displayed.


Allows the partial display of a video in conjunction with
[VideoRectOffset](VideoDisplay.md). This property
determines the pixel size of the video area to be displayed. If either
dimension is set to `0`, the entire video is displayed instead.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### VideoDisplay.VideoTransparency

Determines the transparency of the rendered video.


Determines the alpha of a UI element's rendered video texture. A value of
`0` is completely opaque, and a value of `1` is completely transparent
(invisible).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Video

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

## Methods

### VideoDisplay:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [VideoDisplay](VideoDisplay.md) has one "Input" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### VideoDisplay:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [VideoDisplay](VideoDisplay.md), this is `Input` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### VideoDisplay:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [VideoDisplay](VideoDisplay.md), there are none.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

## Events

### VideoDisplay.WiringChanged

Fires when another instance is connected to or disconnected from the
[VideoDisplay](VideoDisplay.md) via a [Wire](Wire.md).


Fires after a [Wire](Wire.md) becomes connected or disconnected, and that
[Wire](Wire.md) is now or was previously connected to a pin on the
[VideoDisplay](VideoDisplay.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [VideoDisplay](VideoDisplay.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [VideoDisplay](VideoDisplay.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#videodisplay) — 11 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
