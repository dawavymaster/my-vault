---
title: "Dilate/Erode Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/filter/dilate_erode.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/dilate_erode.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/dilate_erode.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Dilate/Erode
Reference anchor: `bpy.types.CompositorNodeDilateErode`. ^rst-ac87528f8aee95f7

# Dilate/Erode Node

Section anchor. ^rst-0f9f9faa5c33f409

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeDilateErode.webp).
> Figure option: :align: right
> Figure option: :alt: Dilate/Erode Node.
Expands or shrinks a mask using a morphological operator.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Mask**
A grayscale image.
**Size**
The size of the surrounding area to look at for each pixel; or in other words, how much to
dilate (for positive values) or erode (for negative values) the mask.
**Type**
**:Steps:**
Sets each pixel to the maximum (for dilation) or minimum (for erosion) value that's found
within a square surrounding it. This approach keeps the original gray levels and is best
suited for masks that contain sharp corners; rounded shapes such as circles will look more
square-like in the output.

Despite the name, this is not an iterative process; the dilation/erosion is only performed
once regardless of the chosen *Size*.
**:Threshold:**
Makes all the pixels fully black or white depending on whether they're darker or brighter
than 50% gray. Then, sets each pixel to the maximum (for dilation) or minimum
(for erosion) value that's found within a circle surrounding it. This approach loses the
original gray levels. Shape wise, it's well-suited for masks that contain rounded corners;
sharp ones will be rounded off.
**:Distance:**
Sets each pixel to the maximum (for dilation) or minimum (for erosion) value that's found
within a circle surrounding it. This approach preserves the original gray levels and
is well-suited for masks that contain rounded corners.
**:Feather:**
Blurs the image.
**Falloff Size **Threshold****
Determines how much to blur the edges after dilation/erosion.
**Falloff **Feather****
Determines the brightness curve of the blurred edges.

## Outputs

Section anchor. ^rst-348f796e7ce17104

**Mask**
The resulting mask.

## Example

Section anchor. ^rst-98a96c380463da5f

In the image below, notice that:

- The light gray disk has turned white and the dark gray rectangle has turned black
because of the *Mode*.
- The shapes have become thicker -- dilated because of the positive *Size*.
- The shapes appear blurred because of the positive *Falloff Size*.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_dilate-erode_example.png).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/dilate_erode.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/filter/dilate_erode.html)
