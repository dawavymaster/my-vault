---
title: "Geometry Materials Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/material/geometry_materials.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/material/geometry_materials.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/material/geometry_materials.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Geometry Materials
Reference anchor: `bpy.types.GeometryNodeGeometryMaterials`. ^rst-27fa6712c5e66012

# Geometry Materials Node

Section anchor. ^rst-ad1ce064aebdb364

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGeometryMaterials.webp).
> Figure option: :align: right
> Figure option: :alt: Geometry Materials Node.
The *Geometry Materials* node outputs a list of the materials used by a geometry
component. The list corresponds to the material slots stored on the selected
component type.

This can be used to access the materials assigned to geometry and process them
as a list, for example to retrieve individual materials or iterate over all
materials used by a component.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Geometry**
The geometry containing the materials to retrieve.

**Component Type**
The type of geometry component from which to retrieve the material list.

## Outputs

Section anchor. ^rst-e06a9937a4631baf

**Materials**
A list containing the materials used by the selected geometry component.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/material/geometry_materials.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/material/geometry_materials.html)
