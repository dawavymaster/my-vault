---
title: ScaleType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ScaleType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScaleType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScaleType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScaleType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines how an image (of a [ImageLabel](../classes/ImageLabel.md) or [ImageButton](https://create.roblox.com/docs/reference/engine/classes/ImageButton.md%29) is
scaled.


Controls the method by which an image is scaled to fill a [ImageLabel](../classes/ImageLabel.md),
[ImageButton](../classes/ImageButton.md), or [VideoDisplay](../classes/VideoDisplay.md) element. When the source image's
dimensions differ from the element's rendered size, each `ScaleType` value
determines whether the image is stretched uniformly to fill, tiled in a
repeating grid, cropped to cover the element, letterboxed to fit without
cropping, or divided into independently scalable 9-slice regions that preserve
border details at any element size.


## Items

### Stretch

The image is stretched to fit within the element.


**Value:** 0

### Slice

9-Slice scaling: slice the image into 9 regions and apply different
scaling rules to each region. The slice boundaries are determined by
[ImageLabel.SliceCenter](../classes/ImageLabel.md) or [ImageButton.SliceCenter](../classes/ImageButton.md). See
[UI 9-Slice Design](../../../ui/9-slice.md) for more information.


**Value:** 1

### Tile

The image is tiled to fit within the element. For example, if the element
is twice the X dimension of the image, the image will appear twice (2
tiles).


**Value:** 2

### Fit

The image is scaled fit within the element X or Y dimension (whichever
fits first).


**Value:** 3

### Crop

The image is cropped to fit within the element.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
