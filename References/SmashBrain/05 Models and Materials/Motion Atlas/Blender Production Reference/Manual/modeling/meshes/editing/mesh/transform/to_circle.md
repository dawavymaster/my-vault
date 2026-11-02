---
title: "To Circle"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/transform/to_circle.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/to_circle.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/to_circle.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.circularize`. ^rst-75f060b11a11f422

# To Circle

Section anchor. ^rst-5d98a945094790d3

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Transform → To Circle**
Transforms selected vertices into a circular shape.

The operator works best on edge loops but can also be used on arbitrary vertex selections,
including open loops or multiple disconnected selections.

## Options

Section anchor. ^rst-9372599de9e8c14d

**Factor**
Controls the strength of the transformation.

A value of 0 leaves the geometry unchanged,
while 1 fully transforms the selection into a circle.

**Method**
Determines how the circle is calculated.

**:Best Fit:**
Computes a circle that best fits the selected vertices using a least-squares method.

This preserves the overall shape of the selection while making it circular.
**:Interior Fit:**
Computes a circle that fits inside the existing selection.

Vertices are not moved farther away from the center,
which helps preserve surrounding topology.

**Rotation**
Rotates (twists) the resulting circle around its center.

**Radius**
Overrides the automatically calculated radius.

Useful for creating circles of consistent size or for precise control.

**Space Evenly**
Distributes vertices evenly along the circle.

When disabled, vertex spacing follows the original distribution.

**Flatten**
Controls how much the selection is flattened to a best-fit plane before circularizing.

A value of 0 keeps the original shape,
while a value of 1 fully flattens the selection.

Intermediate values blend between the original shape and the flattened result.

**Lock**
Restricts transformations along selected axes.

## Example

Section anchor. ^rst-eba07b0d9e7d9814

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_to_circle_example1a.png).
Before

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_to_circle_example1b.png).
After

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/to_circle.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/transform/to_circle.html)
