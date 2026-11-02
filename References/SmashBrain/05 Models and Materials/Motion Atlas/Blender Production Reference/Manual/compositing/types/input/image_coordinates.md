---
title: "Image Coordinates Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/input/image_coordinates.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/image_coordinates.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/image_coordinates.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Image Coordinates
Reference anchor: `bpy.types.CompositorNodeImageCoordinates`. ^rst-b1fe367ace5a1a53

# Image Coordinates Node

Section anchor. ^rst-258dc9f2ea08cddd

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeImageCoordinates.webp).
> Figure option: :align: right
> Figure option: :alt: Image Coordinates Node.
The *Image Coordinates* node outputs various coordinate fields for an input image.
These outputs provide information about each pixel's location in different coordinate spaces,
which can be useful for procedural texturing, compositing effects, or image-based masking.

The coordinate outputs are calculated per pixel based on the image resolution and placement
within the compositor's virtual space.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Image**
The input image used to determine dimensions and placement for the coordinate outputs.

## Outputs

Section anchor. ^rst-e697f29e7a1775d0

**Uniform**
Normalized coordinates centered at zero, scaled based on the image's largest dimension.
This is useful for procedural effects that need aspect-ratio-independent coordinates,
similar to *Object* coordinates in shader nodes.

**Normalized**
Normalized coordinates ranging from 0 to 1 across the image dimensions,
with half-pixel offsets to align with pixel centers.

**Pixel**
Pixel-space coordinates representing the center position of each pixel.
These are integer-based coordinates with a half-pixel offset applied.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/image_coordinates.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/input/image_coordinates.html)
