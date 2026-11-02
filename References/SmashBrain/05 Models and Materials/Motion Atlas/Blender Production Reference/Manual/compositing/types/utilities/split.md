---
title: "Split Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/utilities/split.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/utilities/split.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/utilities/split.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Split
Reference anchor: `bpy.types.CompositorNodeSplit`. ^rst-d55a018bed8cfea2

# Split Node

Section anchor. ^rst-68d1f0328a080339

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeSplit.webp).
> Figure option: :align: right
> Figure option: :alt: Split Node
The *Split* node combines two input images into a single output image,
displaying them side by side or along a rotated split line.
This is useful for comparing two versions of an image, such as before and after
a color correction, compositing effect, or render adjustment.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Position**
A 2D vector that defines the location of the split line in normalized coordinates.
The *X* and *Y* values range from 0 to 1, where (0.5, 0.5) places the split line
at the center of the image.

**Rotation**
Adjusts the angle of the split line in degrees.

**Image**
The first image input, displayed on one side of the split.

**Image**
The second image input, displayed on the opposite side of the split.

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Image**
The combined image showing both inputs divided by the split line.

## Gizmos

Section anchor. ^rst-df8872594934400a

The *Split* node provides an interactive gizmo in the Node Editor.
To enable it, make sure [Active Node Gizmo](../../../editors/compositor.md#^rst-cb28662db10175cf)
is turned on, then select the *Split* node.

The gizmo displays a split line with draggable handles:

- Drag the line to adjust the split *position* horizontally or vertically.
- Use the circular handle at the center to adjust the *rotation* interactively.

## Examples

Section anchor. ^rst-4eda928374da40ce

The *Split* node is typically used for comparing two images directly in the compositor.
It can be connected to a [Viewer Node](../output/viewer.md)
to preview before-and-after results, such as comparing an ungraded render against
a color-corrected version.

It can also be used to align transitions between scenes or shots by displaying
the last frame of one scene alongside the first frame of another,
helping ensure visual consistency.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_gamma_example.jpg).
> Figure option: :width: 700px
Comparing two images using the Split node.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/utilities/split.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/utilities/split.html)
