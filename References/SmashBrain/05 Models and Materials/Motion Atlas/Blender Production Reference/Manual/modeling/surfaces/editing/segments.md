---
title: "Segments"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/surfaces/editing/segments.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/editing/segments.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/editing/segments.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Segments

Section anchor. ^rst-fcf9c644d7af628d

## Subdivide

Section anchor. ^rst-5bf2fa9a9b086dd5

**UI reference**
:Mode:      Edit Mode
:Menu:      **Segments → Subdivide**
Subdivides the selected segments (grid lines) by creating additional, evenly spaced control points in the middle.
These new points then give more fine-grained control over the surface's shape.

The selection must consist of complete rows or columns of the control point grid.

If not all control points of the surface are selected, it will be subdivided in one direction.
If all control points are selected, it will be subdivided in both directions.

**Number of Cuts**
The number of control points to add in each segment.

Reference anchor: `modeling_surfaces_editing_segments_switch-direction`. ^rst-29e21cde39ed5c9f

## Switch Direction

Section anchor. ^rst-8792584c49780d0c

**UI reference**
:Mode:      Edit Mode
:Menu:      **Segments → Switch Direction**
Reverses the internal order of all the control points in the surface. This also flips the surface's
face normals.

**See also**
[Face Orientation Overlay](../../../editors/3dview/display/overlays.md#^rst-8a88d7f0abbd520f)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/editing/segments.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/surfaces/editing/segments.html)
