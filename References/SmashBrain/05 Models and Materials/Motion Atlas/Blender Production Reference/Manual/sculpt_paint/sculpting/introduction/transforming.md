---
title: "Transforming"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/introduction/transforming.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/transforming.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/transforming.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Transforming

Section anchor. ^rst-04236d43ac48ebd0

Sculpt Mode supports [Move, Rotate, and Scale](../tools/transforms.md)
operators for transforming the mesh directly, similar to Object and Edit Modes.
These transformations can be used to reposition, rotate, or resize parts of a sculpt
without relying on individual brush strokes.

Unlike other modes, Sculpt Mode uses a separate [Pivot Point](../../../glossary/index.md#^rst-9406642518b2615a)
that can be positioned independently of the object's origin.
The sculpt pivot moves together with the transformed geometry,
allowing transformations to be centered around specific areas of the sculpt,
such as joints or other features.

## Sculpt Pivot

Section anchor. ^rst-f68cdb379e34f6cb

The sculpt pivot determines the center of rotation and scaling transformations.
When entering Sculpt Mode, the pivot is reset to the object's origin.
It can then be repositioned independently without changing the object origin or mesh geometry.

To position the pivot manually, use **Shift-RMB** to place it on the mesh surface
under the cursor. Alternatively, the [Set Pivot](../editing/sculpt.md#^rst-6d429114eeca1a21)
menu provides options to position the pivot at the object origin, active vertex,
average position of unmasked vertices, or mask boundary.

The pivot can also be positioned automatically using
[Mask Expand](../editing/expand.md#^rst-bb2f18bf9ba7bc0a).
When expanding a mask, the pivot can be positioned at the mask boundary.
This is particularly useful for rotating or repositioning
parts of a sculpt, such as limbs.

**Tip**
- Use **Shift-RMB** to quickly reposition the pivot before applying a transformation.
- The [Transform Only -- Pivot](../tool_settings/options.md#^rst-ac2069e77b6857c6) option
allows transforming the sculpt pivot independently without affecting the mesh geometry.

## Transform Gizmos

Section anchor. ^rst-f523c8980b2309aa

The [viewport gizmos](../../../editors/3dview/display/gizmo.md) can be enabled
to display transform controls without keeping a transform operator active.

These gizmos provide direct access to translation, rotation, and scaling
around the sculpt pivot, making it easier to adjust the shape interactively.

**Note**
Transform gizmos can sometimes obstruct parts of the mesh and prevent sculpting
on the surface beneath them. Reposition the pivot to move the gizmo out of the way.

## Sculpt Brushes

Section anchor. ^rst-c5470e667b85d5b0

In addition to the transform operators, Sculpt Mode provides brushes that
deform the mesh using more localized or specialized transformations.

**[Pose](../brushes/pose.md)**
Rotates, translates, or scales parts of the mesh using a pose-like deformation.
Useful for adjusting limbs and other articulated shapes.

**[Boundary](../brushes/boundary.md)**
Deforms the mesh relative to a boundary, allowing nearby geometry
to be bent, expanded, or otherwise transformed.

**[Elastic Deform](../brushes/elastic_deform.md)**
Deforms the mesh with an elastic falloff, producing smooth transformations
that influence surrounding geometry.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/transforming.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/introduction/transforming.html)
