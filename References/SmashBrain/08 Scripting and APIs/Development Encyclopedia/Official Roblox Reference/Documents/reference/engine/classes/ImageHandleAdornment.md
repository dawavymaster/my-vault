---
title: ImageHandleAdornment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ImageHandleAdornment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ImageHandleAdornment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ImageHandleAdornment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ImageHandleAdornment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An image handle that can be adorned to a [BasePart](BasePart.md).


`ImageHandleAdornment` is an image handle that can be adorned to a
[BasePart](BasePart.md). If parented to a player's [PlayerGui](PlayerGui.md) or the
[CoreGui](CoreGui.md), handles can listen to input events for purposes such as
making dragger tools.


**Inherits:** [HandleAdornment](HandleAdornment.md)

**Memory Category:** Instances

## Properties

### ImageHandleAdornment.Image

Image to draw for the adornment.


The image to draw for the adornment.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### ImageHandleAdornment.ImageContent

The image content displayed by this adornment.


Sets the image displayed by this adornment as a [Content](../datatypes/Content.md) value.
It is the backing content for [ImageHandleAdornment.Image](ImageHandleAdornment.md) and
defaults to `rbxasset://textures/SurfacesDefault.png`. The rendered image
is tinted by the inherited [HandleAdornment.Color3](HandleAdornment.md) property and
affected by [HandleAdornment.Transparency](HandleAdornment.md).


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### ImageHandleAdornment.Size

Size of the image in studs.


The size of the image in studs.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#imagehandleadornment) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
