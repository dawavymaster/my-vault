---
title: "Get Geometry Components Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/get_geometry_components.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/get_geometry_components.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/get_geometry_components.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Get Geometry Components
Reference anchor: `bpy.types.GeometryNodeGetGeometryComponent`. ^rst-3ab5d3c12cad8ddf

# Get Geometry Components Node

Section anchor. ^rst-d896ba07d6e98ac1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGetGeometryComponent.webp).
> Figure option: :align: center
> Figure option: :alt: Get Geometry Components node.
The *Get Geometry Components* node extracts a single component from the input geometry.

It can be used to isolate one geometry type, modify it, and merge it back without
splitting and handling all other component types.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Geometry**
The input geometry.

**Type**
The type of geometry component to extract.

**Remove**
Remove the extracted component from the geometry output.

## Outputs

Section anchor. ^rst-e06a9937a4631baf

**Geometry**
The extracted geometry component.
If the selected component does not exist, an empty geometry is output.

**Components**
The input geometry with the extracted component removed when *Remove* is enabled.
Otherwise, this is the unchanged input geometry.

**Exists**
Whether the input geometry contains the selected component.
This only checks whether the component exists, not whether it contains any elements.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/get_geometry_components.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/get_geometry_components.html)
