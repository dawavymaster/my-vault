---
title: "Geometry Proximity Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/sample/geometry_proximity.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/geometry_proximity.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/geometry_proximity.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Geometry Proximity
Reference anchor: `bpy.types.GeometryNodeProximity`. ^rst-58112c1add1ecaa4

# Geometry Proximity Node

Section anchor. ^rst-25ed6512491cc11d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeProximity.webp).
> Figure option: :align: center
> Figure option: :alt: Geometry Proximity node.
The *Geometry Proximity* node computes the closest location on the target geometry.

**Tip**
The [Map Range](../../utilities/math/map_range.md) is often helpful to use with the distance
output of this node to create a falloff with a maximum distance.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Geometry**
Standard geometry input.

**Group ID**
Splits the elements of the input geometry into groups which can be sampled individually.

**Sample Position**
The given position to calculate the closest location on the target.

**Sample Group ID**
Determines in which group the closest nearest element is detected.

## Properties

Section anchor. ^rst-efb8cadc656083ad

**Target Element**
**:Faces:**
Calculate the closest point anywhere on the faces of the target's mesh geometry.
**:Edges:**
Calculate the closest point anywhere on the edges of the target's mesh geometry.
**:Points:**
Calculate the closest point or vertex on the target geometry. This mode is usually the fastest.
This mode works for both point cloud and mesh geometry, the other modes only work for meshes.

## Outputs

Section anchor. ^rst-44e71bb7d40a89ed

**Position**
Closest location on the surface of the target mesh, or the closest point in the target point cloud
in *Points* mode.

**Distance**
Distance (as floating-point value) from the source position to the closest location in the target.

**Is Valid**
Whether the sampling was successful. It can fail when the sampled group is empty.

## Examples

Section anchor. ^rst-a162bfda6b0f78fa

The different modes of the node: faces, edges and points.
In this example the Geometry Nodes modifier is added on the target plane.
Note that the larger plane is subdivided and the smaller plane is not.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_geometry-proximity_modes.png).
> Figure option: :align: center
The three target element modes: faces, edges, and points.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_geometry-proximity_example.png).
> Figure option: :align: center
Points distributed on a sphere used as a target for a distance used in a shader.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/geometry_proximity.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/sample/geometry_proximity.html)
