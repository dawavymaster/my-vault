---
title: "Replace Material Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/material/replace_material.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/material/replace_material.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/material/replace_material.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Replace Material
Reference anchor: `bpy.types.GeometryNodeReplaceMaterial`. ^rst-867adb6d50d01ba2

# Replace Material Node

Section anchor. ^rst-72fae3f8e7a67258

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeReplaceMaterial.webp).
> Figure option: :align: right
> Figure option: :width: 300px
> Figure option: :alt: Replace Material Node.
The *Replace Material* node swaps one material with another.
Replacing a material with this node is more efficient than creating a selection of all faces
with the old material with the [Material Selection Node](material_selection.md)
and then using the [Set Material Node](set_material.md).

**Note**
Currently this node only adjusts mesh data.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Geometry**
Standard geometry input.

**Old**
Material that is going to be replaced.

**New**
Material that is replacing the old material.

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Geometry**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/material/replace_material.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/material/replace_material.html)
