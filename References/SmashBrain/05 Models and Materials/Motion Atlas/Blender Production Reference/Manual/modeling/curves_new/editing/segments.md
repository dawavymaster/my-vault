---
title: "Segments"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves_new/editing/segments.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/editing/segments.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/editing/segments.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Segments

Section anchor. ^rst-fcf9c644d7af628d

Reference anchor: `bpy.ops.curves.subdivide`. ^rst-0d40c73ce93de112

## Subdivide

Section anchor. ^rst-76083d686b4bd385

**UI reference**
:Mode:      Edit Mode
:Menu:      **Segments → Subdivide**
The *Subdivide* operator adds new control points to selected curve segments by dividing them into smaller sections.
This is useful for creating smoother transitions, preparing curves for finer adjustments,
or adding more detail for animation or modeling.

**Number of Cuts**
Specifies the number of divisions for each selected segment; each cut adds one new control point per segment.

Reference anchor: `bpy.ops.curves.switch_direction`. ^rst-5dc41b4d5220f4a3

## Switch Direction

Section anchor. ^rst-cd7efdfe04208555

**UI reference**
:Mode:      Edit Mode
:Menu:      **Segments → Switch Direction**
The *Switch Direction* operator reverses the direction of a selected curve.
The start point of the curve becomes the end point, and vice versa.
This operation does not change the visual appearance of the curve,
but affects its behavior when used as a path or with options like beveling and tapering.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/editing/segments.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves_new/editing/segments.html)
