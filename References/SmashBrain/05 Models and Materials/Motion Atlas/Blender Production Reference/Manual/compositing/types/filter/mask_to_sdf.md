---
title: "Mask To SDF Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/filter/mask_to_sdf.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/mask_to_sdf.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/mask_to_sdf.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Mask To SDF
Reference anchor: `bpy.types.CompositorNodeMaskToSDF`. ^rst-2deb8b47550858ae

# Mask To SDF Node

Section anchor. ^rst-344b37d609415e12

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeMaskToSDF.webp).
> Figure option: :align: right
> Figure option: :alt: Mask To SDF node.
The *Mask To SDF* node computes a signed distance field (SDF) from a mask.
A signed distance field stores, for each pixel, the distance to the nearest
boundary of the mask, with the sign indicating whether the pixel lies inside
or outside the masked region.

This representation is useful for effects such as soft edges, outlines,
glows, erosion/dilation, or procedural distance-based compositing operations.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Mask**
The input mask used to generate the signed distance field.
Pixels inside the mask are considered interior, while pixels outside are considered exterior.

## Outputs

Section anchor. ^rst-ed94acd5cb431203

**SDF**
Signed distance to the nearest pixel on the mask boundary, measured in pixels.
Distances are negative inside the mask and positive outside the mask.

**Nearest Pixel**
The integer pixel coordinates of the nearest boundary pixel of the mask.
This can be used for advanced effects that require knowledge of the closest edge position.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/mask_to_sdf.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/filter/mask_to_sdf.html)
