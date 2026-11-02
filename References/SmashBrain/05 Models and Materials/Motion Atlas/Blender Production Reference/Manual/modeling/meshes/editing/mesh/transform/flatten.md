---
title: "Flatten"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/transform/flatten.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/flatten.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/flatten.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.flatten`. ^rst-8687970f5d5110fa

# Flatten

Section anchor. ^rst-7c74fe2402209345

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Transform → Flatten**
Flatten selected vertices onto a plane.

The operator calculates a target plane and moves vertices toward it while
preserving their relative positions along the unlocked axes.

## Options

Section anchor. ^rst-9372599de9e8c14d

**Factor**
Strength of the flatten operation.

A value of `1` fully flattens the selection onto the target plane,
while lower values partially move vertices toward the plane.

**Method**
Method used to determine the flattening plane.

- :Best Fit: Calculates a plane that best fits the selected vertices.
- :Normal: Derives the plane from the averaged normals of the selected faces.
- :View: Uses a plane perpendicular to the current view direction.

**Lock**
Prevents movement along selected axes while flattening.

This can be used to constrain the flatten operation to specific directions.

## Example

Section anchor. ^rst-a782278d52e1b61d

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_flatten_example-1.png).
Before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_flatten_example-2.png).
Flattened using Best Fit.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_flatten_example-3.png).
Flattened with axis locking.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/flatten.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/transform/flatten.html)
