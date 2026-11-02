---
title: "Transfer Mesh Data"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/link_transfer/transfer_mesh_data.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/link_transfer/transfer_mesh_data.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/link_transfer/transfer_mesh_data.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.object.data_transfer`. ^rst-8076081b9dc80438

# Transfer Mesh Data

Section anchor. ^rst-321e1f4923c0ed04

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Link/Transfer Data → Transfer Mesh Data**
*Transfer Mesh Data* copies a certain type of data from the active mesh to the selected meshes.
This could be [UV maps](../../../../editors/uv/introduction.md),
[color attributes](../../../../modeling/meshes/properties/object_data.md#^rst-904ff75ba84da61f),
[custom normals](../../../../modeling/meshes/structure.md#^rst-16b24155fe7ed35b), and so on.

For each element (vertex/edge/face) in each destination mesh, the operator finds one
or more matching elements in the source mesh, then interpolates between those source
elements' values.

**See also**
[Data Transfer Modifier](../../../../modeling/modifiers/modify/data_transfer.md)
The [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel offers the following options.

**Freeze Operator**
Prevent changes to the settings from re-running the data transfer.
This is useful if you are editing several settings at once with heavy geometry.
**Data Type**
Which data to transfer.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_link-transfer_transfer-mesh-data_menu.png).
Data types.

**Create Data**
Add any missing data layers on the destination meshes (e.g. create missing vertex groups).
**Mapping**
How to find the matching source element(s) for each destination element.
The various options are explained in the [Mapping](transfer_mesh_data.md#^rst-9abb94aaeb6e1e39) section below.
**Auto Transform**
If the source and destination meshes don't overlap in world space, you can enable this
option to calculate a transformation automatically. While this is quick and easy, however,
you may get better results by making them overlap by hand.
**Object Transform**
Whether take into account the world space transformations of the source and destination objects.
When unchecked, the operator acts like all objects are in the same position and have
the default rotation and scale.
**Only Neighbor Geometry**
Only consider source elements that are close enough to the destination one.

**Max Distance**
Maximum allowed distance between source and destination element (for non-topology mappings).

**Ray Radius**
The starting radius to use when [ray casting ](https://en.wikipedia.org/wiki/Ray_casting).

For certain mapping types, the operator performs a series of ray casts from each destination
element to find matching source elements. These ray casts start with the specified radius and
grow progressively larger until a match is found or a limit is reached.

A low starting radius will give more accurate results, but has worse performance if it's too
small and needs to be increased. A high starting radius has better performance,
but may result in suboptimal matches.

In general, use a low radius for dense source meshes and a high one for simple ones.

**Islands Precision**
Controls the calculation that prevents a destination face from receiving UV coordinates from
disparate source UV islands (areas bordered by [seams](../../../../modeling/meshes/uv/unwrapping/seams.md)).
Keeping this at 0.0 means no island handling at all, while higher numbers increase the correctness
of the result at the cost of extra computation.

Typically, small values like 0.02 are enough to get good results, but if you are mapping from
a very high-poly source towards a very low-poly destination, you may have to raise it quite significantly.

**Source Layers Selection**
Which source layers to copy to the destination meshes (e.g. only the active vertex group,
all vertex groups, or a specific vertex group).

**Destination Layers Matching**
How to find the destination layer for a given source layer: by name or by order.

**Mix Mode**
How to combine the new data from the source mesh with the original data in the destination meshes.

**Replace**
Interpolate between the original and new value using *Mix Factor*.
**Above Threshold**
Replace the destination value if it's greater than or equal to *Mix Factor*.
In the case of multi-component data like colors, the threshold is compared to the average of
these components.

For boolean *Data Types* like *Freestyle Mark*, you can use this to perform a logical AND:
simply ensure the *Mix Factor* is 0.5 or greater, and the destination mesh will only have
marked edges/faces that were already marked and are also marked in the source mesh.
**Below Threshold**
Replace the destination value if it's less than or equal to *Mix Factor*.
In the case of multi-component data like colors, the threshold is compared to the average of
these components.

For boolean *Data Types* like *Freestyle Mark*, you can use this to perform a logical OR:
simply ensure the *Mix Factor* is 0.5 or greater, and the destination mesh will have
marked edges/faces that were already marked or are marked in the source mesh.
**Mix**
Mix the source value with the destination value, e.g. performing an alpha blend in the case
of color attributes. Then, interpolate using *Mix Factor*.
**Add**
Add the source value to the destination value, then interpolate using *Mix Factor*.
**Subtract**
Subtract the source value from the destination value, then interpolate using *Mix Factor*.
**Multiply**
Multiply the source value by the destination value, then interpolate using *Mix Factor*.

**Mix Factor**
Interpolation factor between the original destination value and the newly calculated value.
If *Mix Mode* is *Above Threshold* or *Below Threshold*, this is a threshold value instead.

## Mapping

Section anchor. ^rst-9abb94aaeb6e1e39

### Topology

Section anchor. ^rst-52bf3a9029b106ba

Simply matches the elements based on their index. This requires all meshes to have the same
number of elements and those elements to be ordered in the same way. Best suited for
a destination mesh that's a deformed copy of the source.

**See also**
[Sort Elements](../../../../modeling/meshes/editing/mesh/sort_elements.md) to ensure the objects have
the same element ordering.

### One-To-One Mappings

Section anchor. ^rst-c576f5c6a948a199

These mappings always select only one source element for each destination one.

**Vertex Data**
**Nearest Vertex**
Use the nearest source vertex.
**Nearest Edge Vertex**
Use the nearest source vertex on the nearest (by midpoint distance) source edge.
**Nearest Face Vertex**
Use the nearest source vertex on the nearest (by midpoint distance) source face.
**Edge Data**
**Nearest Vertices**
Use the source edge whose vertices are nearest to the destination edge's.
**Nearest Edge**
Use the source edge whose midpoint is nearest to the destination edge's.
**Nearest Face Edge**
Use the nearest source edge on the nearest face (both by midpoint distance).
**Face Corner Data**
A face corner is a vertex in the context of a face. This concept is most commonly used
in UV maps: each face corner can have its own UV coordinate, or in other words, one 3D vertex
can correspond to several UV vertices (one per face).

**Nearest Corner and Best Matching Normal**
Use the source corner that's nearest to the destination corner and has the most similar
split normal.
**Nearest Corner and Best Matching Face Normal**
Use the source corner that's nearest to the destination corner and has the most similar
face normal.
**Nearest Corner of Nearest Face**
Use the nearest source corner on the nearest source face.
**Face Data**
**Nearest Face**
Use the nearest source face (by midpoint distance).
**Best Normal-Matching**
Cast a ray from the destination face's centerpoint along the face's normal
and use the source face found this way.

### Interpolated Mappings

Section anchor. ^rst-89d5dd0471a57fe5

These mappings can match several source elements and interpolate between their values.

**Vertex Data**
**Nearest Edge Interpolated**
Find the nearest point on the nearest source edge, then use that point to interpolate between
the values of the edge's vertices.
**Nearest Face Interpolated**
Find the nearest point on the nearest source face, then use that point to interpolate between
the values of the face's vertices.
**Projected Face Interpolated**
Project the destination vertex along its normal onto a source face,
then use the projected point to interpolate between the values of the face's vertices.
**Edge Data**
**Projected Edge Interpolated**
Find source edges by projecting from a number of points on the destination edge
(where each point is projected along the interpolated normals of the destination edge's vertices).
Then, interpolate between the values of the source edges found this way.
**Face Corner Data**
**Nearest Face Interpolated**
Find the nearest point on the nearest source face, then use that point to interpolate between
the values of the face's corners.
**Projected Face Interpolated**
Project the destination corner along its normal onto a source face,
then use the projected point to interpolate between the values of the face's corners.
**Face Data**
**Projected Face Interpolated**
Find source faces by casting rays from a number of points on the destination face along the destination
face's normal. Then, interpolate between the values of these source faces.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/link_transfer/transfer_mesh_data.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/link_transfer/transfer_mesh_data.html)
