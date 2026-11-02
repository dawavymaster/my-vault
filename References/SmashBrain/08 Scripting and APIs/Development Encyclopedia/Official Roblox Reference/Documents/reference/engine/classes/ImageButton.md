---
title: ImageButton — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ImageButton.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ImageButton.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ImageButton

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ImageButton.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A 2D user interface element that displays an interactive image.


An [ImageButton](ImageButton.md) behaves similarly to an [ImageLabel](ImageLabel.md) in regards
to rendering, with the additional behaviors of a [GuiButton](GuiButton.md).


**Inherits:** [GuiButton](GuiButton.md)

**Memory Category:** Gui

## Properties

### ImageButton.HoverImage

A texture ID that will be used when the [ImageButton](ImageButton.md) is being
hovered.


A texture ID that will be used when the [ImageButton](ImageButton.md) is being
hovered.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.HoverImageContent

The image content that will be used when the [ImageButton](ImageButton.md) is being
hovered. Only supports asset URIs.


An image-type Content that can be set as an [ImageButton](ImageButton.md) property.
When the button is hovered, it will render this image. Only asset URIs are
supported for this property.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.Image

The image content displayed by the [ImageButton](ImageButton.md) element. Reads and
writes to [ImageContent](ImageButton.md).


This property is a content-type property that should hold the asset ID of
a decal or image uploaded to Roblox. It functions identically to
[Decal.Texture](Decal.md) with regards to loading the image from Roblox. The
rendered image will be colorized using
[ImageColor3](ImageButton.md).

Note that it is possible to make the image render as tiled, scaled to fit,
or 9-sliced by adjusting the [ScaleType](ImageButton.md)
property.


**Code Samples:** ["Image-Hover-Lock"]

**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.ImageColor3

Determines how a rendered image will be colorized.


This property determines how an image is colorized. When set to white, no
colorization occurs. This property is very useful for reusing image
assets: If the source image is completely white with transparency, you can
set the entire color of the image at once with this property.


**Code Samples:** ["Image-Hover-Lock"]

**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.ImageContent

The image content displayed by the UI element. Supports asset URIs and
[EditableImage](EditableImage.md) objects.


This property should hold an
[asset URI](../../../projects/assets/index.md#asset-uris) or a reference
to an [EditableImage](EditableImage.md) object. The asset URI can reference a decal or
image uploaded to Roblox. It functions identically to
[Decal.Texture](Decal.md) with regards to loading the image.

The rendered image will be colorized using
[ImageColor3](ImageButton.md). It is possible to make the
image render as tiled, scaled to fit, or 9‑sliced by adjusting the
[ScaleType](ImageButton.md) property.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.ImageRectOffset

The offset in pixels of the sub-area of an image to be displayed.


This property determines the pixel offset (from the top-left) of the image
area to be displayed, allowing for the partial display of an image in
conjunction with [ImageRectSize](ImageButton.md).


**Code Samples:** ["Image-Animation-using-Spritesheet"]

**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.ImageRectSize

Determines the size in pixels of the sub-area of an image to be displayed.


This property determines the pixel size of the image area to be displayed,
allowing for the partial display of an image in conjunction with
[ImageRectOffset](ImageButton.md). If either dimension
is set to `0`, the entire image is displayed instead.


**Code Samples:** ["Image-Animation-using-Spritesheet"]

**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.ImageTransparency

Determines the transparency of the rendered image.


This property determines the alpha of the element's rendered image. A
value of `0` is completely opaque and a value of `1` is completely
transparent (invisible). This property behaves similarly to
[GuiObject.BackgroundTransparency](GuiObject.md) or [BasePart.Transparency](BasePart.md).

If you disable image rendering by setting
[ImageTransparency](ImageButton.md) to `1`, it will
result in a plain rectangle that can be used as a button. However, it may
be better to use a blank [TextButton](TextButton.md) instead.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.IsLoaded

Indicates whether the Image has finished loading from the Roblox website.


This property indicates if the [Image](ImageButton.md) property
has finished loading from Roblox. Images declined by moderation will never
load.


**Code Samples:** ["Image-Load-Time"]

**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### ImageButton.PressedImage

A texture ID that will be used when an [ImageButton](ImageButton.md) is being
pressed.


A texture ID that can be set as an [ImageButton](ImageButton.md) property. When the
button is pressed, it will render this image.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.PressedImageContent

The image content that will be used when an [ImageButton](ImageButton.md) is being
pressed. Only supports asset URIs.


An image-type Content that can be set as an [ImageButton](ImageButton.md) property.
When the button is pressed, it will render this image. Only asset URIs are
supported for this property.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.ResampleMode

Selects the image resampling mode for the button.


Determines how the image looks when it is scaled. By default, the image
smooths out the texture when displayed either larger or smaller than its
size in texture memory. In contrast,
[Enum.ResamplerMode.Pixelated](../enums/ResamplerMode.md) preserves the
sharp edges of the image pixels.


**Type:** ResamplerMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.ScaleType

Determines how an image will scale if displayed in a UI element whose size
differs from the source image.


This property determines in what way the [Image](ImageButton.md)
property is rendered when the UI element's absolute size differs from the
source image's size.

By default, this property is
[Enum.ScaleType.Stretch](../enums/ScaleType.md) which will simply
stretch/compact the image dimensions so it fits the UI element's space
exactly. Since transparent pixels are set to black when uploading to
Roblox, transparent images should apply alpha blending to avoid a blackish
outline around scaled images.

For [ScaleType.Slice](../enums/ScaleType.md), when scaling up, the corners will remain the
source image size. The edges of the image will stretch to the width/height
of the image. Finally, the center of the image will stretch to fill the
center area of the image. To learn more about 9‑sliced images, see
[UI 9‑Slice Design](../../../ui/9-slice.md).

For [ScaleType.Tile](../enums/ScaleType.md), the size of each image tile is determined by
the [TileSize](ImageButton.md) property.


**Type:** ScaleType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.SliceCenter

Sets the slice boundaries of a 9-sliced image.


This property sets the slice boundaries of a 9-sliced image when
[ScaleType](ImageButton.md) is set to
[Enum.ScaleType.Slice](../enums/ScaleType.md).

To learn more about 9‑sliced images, see
[UI 9‑Slice Design](../../../ui/9-slice.md).


**Type:** Rect

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.SliceScale

Scales the 9-slice edges by the specified ratio.


Scales the 9-slice edges by the specified ratio. This means that the edges
around the 9‑slice will grow as if you'd uploaded a new version of the
texture upscaled. Defaults to `1.0`.

As a multiplier for the borders of a 9-slice, it is useful for reusing one
rounded corner image for multiple radii.

See also [ScaleType](ImageButton.md) which determines how an
image will scale if displayed in a UI element whose size differs from the
source image.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ImageButton.TileSize

Sets the tiling scale of the ImageButton.


Sets the tiling size of the [ImageButton](ImageButton.md) starting at the upper-left
corner of the image. The default [UDim2](../datatypes/UDim2.md) values are 
`1, 0, 1, 0`
; the scale components of the
[UDim2](../datatypes/UDim2.md) will scale the tile based on the size of the
[ImageButton](ImageButton.md) while the offset components are in raw pixels. For
example, a scale of `0.5` means the tile will be half the size of the
[ImageButton](ImageButton.md) in the corresponding axis.

This property is only active if the
[ScaleType](ImageButton.md) property is set to
[ScaleType.Tile](../enums/ScaleType.md).


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#imagebutton) — 15 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
