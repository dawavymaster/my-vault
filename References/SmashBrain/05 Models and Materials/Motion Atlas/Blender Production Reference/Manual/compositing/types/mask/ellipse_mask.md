---
title: "Ellipse Mask Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/mask/ellipse_mask.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/mask/ellipse_mask.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/mask/ellipse_mask.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Ellipse Mask
Reference anchor: `bpy.types.CompositorNodeEllipseMask`. ^rst-c72c6ff147f8e255

# Ellipse Mask Node

Section anchor. ^rst-0fffec87864b967e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeEllipseMask.webp).
> Figure option: :align: right
> Figure option: :alt: Ellipse Mask Node.
The *Ellipse Mask* node creates an image suitable for use as a simple matte or vignette mask.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Operation**
Operation to use against the input mask.

**:Add:**
This yields the *union* of the input mask and the generated mask:
Areas covered by the generated mask are set to the specified *Value*.
Other parts of the input masked are passed through unchanged, or set to black if there is no input mask.
**:Subtract:**
Values of the input mask have the specified *Value* subtracted from them.
**:Multiply:**
This yields the *intersection* of this generated mask and the input mask:
Values of the input mask are multiplied by the specified *Value* for the area covered by the generated mask.
All other areas become black.
**:Not:**
Any area covered by both the input mask and the generated mask becomes black.
Areas covered by the generated mask that are black on the input mask become the specified *Value*.
Areas uncovered by the generated mask remain unchanged.
**Mask**
An optional mask to use as the base for mask operations.
**Value**
Intensity of the generated mask.
**Position**
Position of the center of the ellipse as a fraction of the total width or height.
(0.5, 0.5 creates a centered ellipse; 0.0, 0.0 creates an ellipse with its center in the lower left.)
**Size**
Width/Height of the ellipse as a fraction of the total image *width*, not height.
Equal *Width* and *Height* values with produce a circle.
**Rotation**
Rotation of the ellipse around its center point.

## Outputs

Section anchor. ^rst-44e71bb7d40a89ed

**Mask**
A generated elliptical mask merged with the input mask.
The created mask is the size of the current scene render dimensions.

**Tip**
For soft edges, pass the output mask through a slight [Blur node](../filter/blur/blur.md).
For a vignette, pass the output of this through a heavy blur.

## Usage

Section anchor. ^rst-f603d2109c0dbaae

The Ellipse Mask node supports an interactive gizmo in the node editor.
To enable it, make sure [Active Node](../../../editors/compositor.md#^rst-cb28662db10175cf)  gizmo is enabled,
and select the Ellipse Mask node in the Compositor.

The gizmo allows direct manipulation of the mask shape:

- Drag edges to adjust the width or height individually.
- Drag corners to adjust width and height simultaneously.
- Drag the center cross (X) to move the mask's position.
- Drag the center dot to rotate the mask.
- Hold **Shift** while dragging edges or corners to preserve the current aspect ratio.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/mask/ellipse_mask.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/mask/ellipse_mask.html)
