---
title: "Object Info Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/input/scene/object_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/object_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/object_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Object Info
Reference anchor: `bpy.types.GeometryNodeObjectInfo`. ^rst-84b7fba148847aa8

# Object Info Node

Section anchor. ^rst-8fc62de168d1130c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeObjectInfo.webp).
> Figure option: :align: right
> Figure option: :alt: Object Info node.
The *Object Info* node gets information from objects.
This can be useful to control parameters in the geometry node tree with an external object,
either directly by using its geometry, or via its transformation properties.

An *Object Info* node can be added quickly by dragging an object into the node editor.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Object**
Object to get the properties from.

**As Instance**
Output the entire object as single instance instead of realized geometry.
This allows instancing non-geometry object types, because the output will contain an instance of the object.

## Properties

Section anchor. ^rst-cc94cb0e8a22d7be

**Transform Space**
The transformation of the vector and geometry outputs.

**:Original:**
Output the geometry relative to the input object transform, and the location,
rotation and scale relative to the world origin.
**:Relative:**
Bring the input object geometry, location, rotation and scale into the modified object,
maintaining the relative position between the two objects in the scene.

## Outputs

Section anchor. ^rst-1883225af93a1162

**Transform**
[Transformation Matrix](../../../../glossary/index.md#^rst-003544ab48d7fa44) containing the location, rotation and scale of the object.
**Location**
Location of the object in world space.
**Rotation**
Rotation of the object in world space.
**Scale**
Scale of the object in world space.
**Geometry**
Geometry of the object in world space with all its modifiers applied.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/object_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/input/scene/object_info.html)
