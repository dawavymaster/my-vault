---
title: "Image Info Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/input/image_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/image_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/image_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Image Info
Reference anchor: `bpy.types.CompositorNodeImageInfo`. ^rst-d2148f089454852f

# Image Info Node

Section anchor. ^rst-5ee4425ae92e6761

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeImageInfo.webp).
> Figure option: :align: right
> Figure option: :alt: Image Info Node.
The *Image Info* node outputs spatial and transformation information about an image in the compositor.

This node is useful for generating procedural effects that depend on image size or position.
It enables workflows such as vignette creation using math nodes,
or dynamic scaling of effects relative to image dimensions.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Image**
The image to retrieve information from.

## Outputs

Section anchor. ^rst-32b9987fab84dd56

**Dimensions**
The dimensions of the image in pixels with transformations applied.

**Resolution**
The width and height of the image in pixels.

**Location**
The position of the image in compositing space.

**Rotation**
The rotation of the image in radians, around its center.

**Scale**
The scale of the image relative to its original size in compositing space.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/image_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/input/image_info.html)
