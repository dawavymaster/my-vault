---
title: "Crop Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/transform/crop.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/crop.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/crop.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Crop
Reference anchor: `bpy.types.CompositorNodeCrop`. ^rst-3dcb81303b3d1e74

# Crop Node

Section anchor. ^rst-719726e57d810798

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeCrop.webp).
> Figure option: :align: right
> Figure option: :alt: Crop Node.
The Crop node crops an input image to a selected region
by either making the cropped area transparent or by resizing the input image.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Image**
Standard color input. If no image is selected, an image filled with the selected color is used.
You can use and crop this image in combination with another background image.
**X**
The X position of the lower left corner of the crop region.
**Y**
The Y position of the lower left corner of the crop region.
**Width**
The width of the crop region.
**Height**
The height of the crop region.
**Alpha Crop**
Set areas outside the crop region to be transparent instead of changing the dimensions of the image.

When enabled, the output image retains the same resolution as the input image,
with pixels outside the crop region replaced by transparency.

When the node is active and [bpy.types.SpaceNodeEditor.show_gizmo_active_node](../../../editors/compositor.md#^rst-cb28662db10175cf) is enabled,
the crop region can be adjusted interactively in the backdrop or Image editor.

## Outputs

Section anchor. ^rst-e1c65d5e7fad5950

**Image**
Standard color output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/crop.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/transform/crop.html)
