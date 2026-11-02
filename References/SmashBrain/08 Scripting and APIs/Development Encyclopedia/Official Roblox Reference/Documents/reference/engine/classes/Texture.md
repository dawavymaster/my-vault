---
title: Texture — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Texture.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Texture.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Texture

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Texture.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies a repeating image texture to the face of a parent [BasePart](BasePart.md).


A [Texture](Texture.md) object applies a repeating image texture to the face of a
parent [BasePart](BasePart.md). The affected face is dependent on the
[Face](Texture.md) property. Unlike [Decals](Decal.md), the texture
applied by a [Texture](Texture.md) will repeat when the parent [BasePart](BasePart.md) is
resized, with the size of the repeating textures determined by the
[StudsPerTileU](Texture.md) and
[StudsPerTileV](Texture.md) properties.

The applied image texture is determined by its
[ColorMapContent](Texture.md) property. For details on how
to upload images, see
[asset management](../../../projects/assets/index.md#asset-management).

For more information, review
[textures and decals](../../../parts/textures-decals.md). See also:

- [Decal](Decal.md) for non-repeating surface images.
- [MeshPart.TextureContent](MeshPart.md) to apply an image texture to a
  [MeshPart](MeshPart.md).
- [SurfaceGui](SurfaceGui.md) to apply an [ImageLabel](ImageLabel.md) or [ImageButton](ImageButton.md) to
  an in-experience 3D object.


**Inherits:** [Decal](Decal.md)

**Memory Category:** GraphicsTexture

## Properties

### Texture.OffsetStudsU

Determines the offset in studs of the rendered texture's horizontal
coordinate.


This property determines how far the rendered texture is offset on the
horizontal axis, in studs, as visualized
[here](../../../parts/textures-decals.md#offset-textures).

See also [OffsetStudsV](Texture.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Texture.OffsetStudsV

Determines the offset in studs of the rendered texture's vertical
coordinate.


This property determines how far the rendered texture is offset on the
vertical axis, in studs, as visualized
[here](../../../parts/textures-decals.md#offset-textures).

See also [OffsetStudsU](Texture.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Texture.StudsPerTileU

Sets the horizontal size, in studs, of the tiled image applied by the
[Texture](Texture.md).


Sets the horizontal size, in studs, of the tiled image applied by the
[Texture](Texture.md).

Larger values for this property will lead to the [Texture](Texture.md) appearing
larger, and repeating less frequently. Unlike with [Decals](Decal.md),
the size of the repeated image is unaffected by the dimensions of the
[BasePart](BasePart.md). Instead, resizing the [BasePart](BasePart.md) only increases
the number of times the texture repeats.

Note that this property can be set to very low values, but not zero. Also
note that the horizontal/vertical distinction is relative to the parent
[BasePart](BasePart.md) axis; therefore the [Texture](Texture.md) will rotate along
with the [BasePart](BasePart.md).

See also [StudsPerTileV](Texture.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Texture.StudsPerTileV

Sets the vertical size, in studs, of the tiled image applied by the
[Texture](Texture.md).


Sets the vertical size, in studs, of the tiled image applied by the
[Texture](Texture.md).

Larger values for this property will lead to the [Texture](Texture.md) appearing
larger, and repeating less frequently. Unlike with [Decals](Decal.md),
the size of the repeated image is unaffected by the dimensions of the
[BasePart](BasePart.md). Instead, resizing the [BasePart](BasePart.md) only increases
the number of times the texture repeats.

Note that this property can be set to very low values, but not zero. Also
note that the horizontal/vertical distinction is relative to the parent
[BasePart](BasePart.md) axis; therefore the [Texture](Texture.md) will rotate along
with the [BasePart](BasePart.md).

See also [StudsPerTileU](Texture.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#texture) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
