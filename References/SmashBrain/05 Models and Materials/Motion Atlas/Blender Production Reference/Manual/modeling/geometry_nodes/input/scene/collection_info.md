---
title: "Collection Info Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/input/scene/collection_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/collection_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/collection_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Collection Info
Reference anchor: `bpy.types.GeometryNodeCollectionInfo`. ^rst-819c82850617b4cb

# Collection Info Node

Section anchor. ^rst-b2a6bd95bf5e1293

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCollectionInfo.webp).
> Figure option: :align: right
> Figure option: :alt: Collection Info node.
> Figure option: :width: 190px
The *Collection Info* node gets information from collections.
This can be useful to control parameters in the geometry node tree with an external collection.

**Tip**
A *Collection Info* node can be added quickly by dragging a collection into the node editor.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Collection**
Collection to get the properties from.

**Separate Children**
Output each child of the collection as a separate instance. The list of instances will be sorted
alphabetically with the objects and child collections sorted together. This can be used with
the *Pick Instance* option in the [Instance on Points Node](../../instances/instance_on_points.md) to
choose between collection children at each point.

**Note**
Because renaming objects and collections does not cause a modifier re-evaluation, an update will
need to be triggered manually for the node's output to reflect a changed name.

**Reset Children**
Remove the transform of each of the collection's children when converting them to instances.
This is useful in order to keep child objects visually separate in the viewport,
while keeping every instance located directly at the location of the point it was added for.

## Properties

Section anchor. ^rst-f99e1ea573546a0d

**Transform Space**
The transformation of the output instances. The instances are transformed, but not the geometry of the
collection in them.

**:Original:**
Output the instances relative to the collection offset.
**:Relative:**
Join the input collection instances with the modified object as geometry,
maintaining the relative position between the objects in the scene.

## Outputs

Section anchor. ^rst-1fbbc8b2726be195

**Instances**
Instances of the collection in world space with all modifiers applied and represented as geometry in instances.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/collection_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/input/scene/collection_info.html)
