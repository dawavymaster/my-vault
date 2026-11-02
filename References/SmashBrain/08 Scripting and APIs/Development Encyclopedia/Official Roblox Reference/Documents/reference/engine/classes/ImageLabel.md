---
title: ImageLabel — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ImageLabel.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ImageLabel.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ImageLabel

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ImageLabel.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A 2D user interface element that displays a single non-interactive image.


An [ImageLabel](ImageLabel.md) renders a rectangle, like a [Frame](Frame.md) does, with an
image asset. The display of the image can be manipulated through the
[ImageColor3](ImageLabel.md) and
[ImageTransparency](ImageLabel.md) properties. To display
only the image and hide the rectangle, set
[GuiObject.BackgroundTransparency](GuiObject.md) to `1`.

Advanced [ImageLabel](ImageLabel.md) usage includes:

- Tiled images can be created by setting
  [ScaleType](ImageLabel.md) to [ScaleType.Tile](../enums/ScaleType.md), then
  [TileSize](ImageLabel.md) to the size of rendered tiles.

- 9-slice images can be created by setting
  [ScaleType](ImageLabel.md) to [ScaleType.Slice](../enums/ScaleType.md), then
  [SliceCenter](ImageLabel.md) to the center area of the 9‑slice
  image.

- Sprite sheets can be implemented through the use of
  [ImageRectOffset](ImageLabel.md) and
  [ImageRectSize](ImageLabel.md). Packing multiple images into
  one and using this property can make your experience's image assets load
  much quicker, especially if you use many small icons in your GUIs.


**Inherits:** [GuiLabel](GuiLabel.md)

**Memory Category:** Gui

## Properties

### ImageLabel.Image

The image content displayed by the UI element. Reads and writes to
[ImageContent](ImageLabel.md).


This property is a content-type property that should hold the asset ID of
a decal or image uploaded to Roblox. It functions identically to
[Decal.Texture](Decal.md) with regards to loading the image from Roblox. The
rendered image can be modified using
[ImageColor3](ImageLabel.md) and
[ImageTransparency](ImageLabel.md).


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageLabel.ImageColor3

Determines how a rendered image will be colorized.


This property determines how an image is colorized. When set to white, no
colorization occurs. This property is very useful for reusing image
assets; if the source image is completely white with transparency, you can
set the entire color of the image at once with this property.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageLabel.ImageContent

The image content displayed by the UI element. Supports
[asset URIs](../../../projects/assets/index.md#asset-uris) and
[EditableImage](EditableImage.md) objects.


This property should hold an
[asset URI](../../../projects/assets/index.md#asset-uris) or a reference
to an [EditableImage](EditableImage.md) object.

The asset URI can reference a decal or image uploaded to Roblox. It
functions identically to [Decal.Texture](Decal.md) with regards to loading the
image.

The rendered image will be colorized using
[ImageButton.ImageColor3](ImageButton.md). It is possible to make the image render
as tiled, scaled to fit, or 9-sliced, by adjusting the
[ImageButton.ScaleType](ImageButton.md) property.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageLabel.ImageRectOffset

The offset in pixels of the sub-area of an image to be displayed.


Allows the partial display of an image in conjunction with
[ImageRectSize](ImageLabel.md). This property determines
the pixel offset (from the top-left) of the image area to be displayed.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageLabel.ImageRectSize

Determines the size in pixels of the sub-area of an image to be displayed.


Allows the partial display of an image in conjunction with
[ImageRectOffset](ImageLabel.md). This property
determines the pixel size of the image area to be displayed. If either
dimension is set to `0`, the entire image is displayed instead.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageLabel.ImageTransparency

Determines the transparency of the rendered image.


This property determines the alpha of a UI element's rendered image. A
value of `0` is completely opaque and a value of `1` is completely
transparent (invisible).


**Code Samples:** ["Oscillate-ImageTransparency"]

**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageLabel.IsLoaded

Indicates whether the image has finished loading from Roblox.


This property indicates if the [ImageLabel.Image](ImageLabel.md) property has
finished loading from Roblox. Images declined by moderation will never
load.


**Code Samples:** ["Image-Load-Time"]

**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### ImageLabel.ResampleMode

Selects the image resampling mode for the label.


Determines how the image looks when it is scaled. By default, the image
smooths out texturing when displayed on the screen larger or smaller than
its size in texture memory. When set to
[Enum.ResamplerMode.Pixelated](../enums/ResamplerMode.md), the image
preserves the sharp edges of pixels.


**Type:** ResamplerMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageLabel.ScaleType

Determines how an image will scale if displayed in a UI element whose size
differs from the source image.


This property determines in what way an [ImageLabel.Image](ImageLabel.md) is
rendered when the UI element's absolute size differs from the source
image's size.

By default, this property is [ScaleType.Stretch](../enums/ScaleType.md) which will simply
stretch/compact the image dimensions so it fits the UI element's space
exactly. Since transparent pixels are set to black when uploading to
Roblox, transparent images should apply alpha blending to avoid a blackish
outline around scaled images.

For [ScaleType.Slice](../enums/ScaleType.md), the [SliceCenter](ImageLabel.md)
property will be revealed in the
[Properties](../../../studio/properties.md) window. This is for nine-slice
UI: when scaling up, the corners will remain the source image size. The
edges of the image will stretch to the width/height of the image. Finally,
the center of the image will stretch to fill the center area of the image.

Finally, for [ScaleType.Tile](../enums/ScaleType.md), the
[TileSize](ImageLabel.md) property will be revealed in the
[Properties](../../../studio/properties.md) window. This is for tiled
images, where the size of each image tile is determined by the
[TileSize](ImageLabel.md) property.


**Type:** ScaleType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageLabel.SliceCenter

Sets the slice boundaries of a 9-sliced image.


This property sets the slice boundaries of a 9-sliced image when
[ScaleType](ImageLabel.md) is set to
[Enum.ScaleType.Slice](../enums/ScaleType.md). Please note that this
property is only visible in the
[Properties](../../../studio/properties.md) window under this condition.

To learn more about 9-slice images, see
[UI 9 Slice Design](../../../ui/9-slice.md).


**Type:** Rect

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageLabel.SliceScale

Scales the 9-slice edges by the specified ratio.


Scales the 9-slice edges by the specified ratio. This means that the edges
around the 9-slice will grow as if you'd uploaded a new version of the
texture upscaled. Defaults to `1.0`.

See also [ScaleType](ImageLabel.md),
[SliceCenter](ImageLabel.md), and
[SliceScale](ImageLabel.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageLabel.TileSize

Sets the tiling size of the [ImageLabel](ImageLabel.md).


This property sets the tiling size of the [ImageLabel](ImageLabel.md) with a
default of

[UDim2.new(1, 0, 1, 0)](../datatypes/UDim2.md)
. Tiling
starts at the top-left corner of the image. This property is only active
if the [ScaleType](ImageLabel.md) for the [ImageLabel](ImageLabel.md)
is set to [ScaleType.Tile](../enums/ScaleType.md).


**Code Samples:** ["Image-ScaleType-Demo"]

**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#imagelabel) — 12 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
