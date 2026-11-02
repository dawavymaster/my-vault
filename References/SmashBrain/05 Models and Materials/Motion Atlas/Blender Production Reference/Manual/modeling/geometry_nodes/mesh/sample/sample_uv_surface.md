---
title: "Sample UV Surface Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/sample/sample_uv_surface.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/sample/sample_uv_surface.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/sample/sample_uv_surface.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Sample UV Surface
Reference anchor: `bpy.types.GeometryNodeSampleUVSurface`. ^rst-dcccb9d49095ab1d

# Sample UV Surface Node

Section anchor. ^rst-5b5d15184da13544

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSampleUVSurface.webp).
> Figure option: :align: center
> Figure option: :alt: Sample UV Surface node.
The *Sample UV Surface* node finds values on a mesh's surface at specific UV locations.
Internally the process is a "reverse UV lookup" from a location in 2D space. The node then
finds the face that corresponds to each UV coordinate, and the location within that face.

**Warning**
Because of the node's method of computation, the UV map should not have any overlapping faces.
If the UV map is sampled at a location with no faces or overlapping faces, the node will
output the default value for the data type, which is zeros for most types.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Mesh**
A geometry containing the mesh with a UV map for sampling.

**Value**
A field to evaluate on the target *Mesh* geometry for later sampling at the surface positions.

**UV Map**
The mesh UV map to sample, evaluated on the *Mesh* input. Should not have overlapping faces.

**Sample UV**
The coordinates to sample within the UV map.

## Properties

Section anchor. ^rst-a33b34c065249ebd

**Data Type**
The [data type](../../attributes_reference.md#^rst-633b14f2afe27db7) to use for the retrieved values.

## Outputs

Section anchor. ^rst-bf8c7535ad208cb9

**Value**
The data retrieved and interpolated from the *Mesh* geometry, mapped based on the node's settings and inputs.

**Is Valid**
Whether the node could find a single face to sample at the UV coordinate.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/sample/sample_uv_surface.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/sample/sample_uv_surface.html)
