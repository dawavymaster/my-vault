---
title: ImageCombineType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ImageCombineType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ImageCombineType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ImageCombineType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ImageCombineType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Enum for determining how two images are combined together.


Enum for determining how two images are combined together.

In all combine operations, **source** refers to the new pixels being drawn and
**destination** refers to the existing pixels in the image being drawn onto.


## Items

### BlendSourceOver

Blends pixels from the source with pixels from the destination using
source over alpha blending.


**Value:** 1

### Overwrite

Overwrites all pixels in the destination image with pixels from the source
image.


**Value:** 2

### Add

Adds pixels from the source and pixels from the destination together.
Source RGB values are scaled by the source alpha, while source alpha is
added directly to destination alpha.


**Value:** 3

### Multiply

Multiplies pixels from the source and pixels from the destination
together. RGBA values are multiplied as values between `0` and `1`. Values
lower than `1` have a darkening effect on the image.


**Value:** 4

### AlphaBlend

Blends pixels from the source with pixels from the destination based on
the alpha of the source pixels. Unlike **BlendSourceOver**, the
destination color in **AlphaBlend** affects the resulting color of the
image, regardless of the destination color's alpha.


**Value:** 5

### NormalMapBlend

Blends pixels from the source with the destination using alpha blending,
then renormalizes the resulting RGB values as a tangent-space normal
vector.


**Value:** 6

### Subtract

Subtracts pixels of the source from pixels of the destination. Source RGB
values are scaled by the source alpha, while source alpha is subtracted
directly from destination alpha.


**Value:** 7

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
