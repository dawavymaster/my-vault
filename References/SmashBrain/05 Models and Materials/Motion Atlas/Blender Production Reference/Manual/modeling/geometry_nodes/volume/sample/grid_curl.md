---
title: "Grid Curl Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/sample/grid_curl.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/grid_curl.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/grid_curl.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grid Curl
Reference anchor: `bpy.types.GeometryNodeGridCurl`. ^rst-df65a0bb68c2d23b

# Grid Curl Node

Section anchor. ^rst-82bbf97bbf310570

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridCurl.webp).
> Figure option: :align: right
> Figure option: :alt: Grid Curl node.
The *Grid Curl* node computes the curl of a vector field stored in a voxel grid.
Curl represents the local amount of rotational motion or circulation within
a vector field—essentially, how much and in what direction the field "spins"
around each point.

In mathematical terms, the curl of a 3D vector field $F = (Fx, Fy, Fz)$ is a
vector that describes the infinitesimal rotation of the field, defined as:

$$

\nabla \times \mathbf{F} =
\left(
   \frac{\partial F_z}{\partial y} - \frac{\partial F_y}{\partial z}
\right) \mathbf{\hat{i}}
+
\left(
   \frac{\partial F_x}{\partial z} - \frac{\partial F_z}{\partial x}
\right) \mathbf{\hat{j}}
+
\left(
   \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}
\right) \mathbf{\hat{k}}

$$
The resulting vector points along the axis of rotation, and its magnitude
indicates the strength of that rotation.

This operation is useful for generating turbulence or analyzing the rotational
behavior of flow fields in simulations and procedural effects.

## Inputs

Section anchor. ^rst-65f8713039833322

**Grid**
The input vector grid from which to calculate the curl.
The grid must store 3D vector values (e.g. velocity or direction fields).

## Outputs

Section anchor. ^rst-348f796e7ce17104

**Curl**
A vector grid representing the curl (local rotation) of the input field.
The direction of the output vectors indicates the axis of rotation,
and their magnitude represents the rotational strength at each voxel.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/grid_curl.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/sample/grid_curl.html)
