---
title: "UV Tangent Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/uv/uv_tangent.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/uv/uv_tangent.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/uv/uv_tangent.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; UV Tangent
Reference anchor: `bpy.types.GeometryNodeUVTangent`. ^rst-e16a3b0c8646a372

# UV Tangent Node

Section anchor. ^rst-88ffcffc9e1548f5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeUVTangent.webp).
> Figure option: :align: right
> Figure option: :alt: UV Tangent node.
The *UV Tangent* node generates tangent direction vectors based on a specified UV map.
Tangents are unit-length vectors that lie along the surface of the geometry
and point in the direction of increasing *U* coordinates in the UV space.
They are commonly used in shading and texturing workflows, for example in
normal mapping or anisotropic effects.

This node allows for either exact or approximate tangent computation, offering
a balance between precision and performance depending on the use case.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Method**
The algorithm used to compute the tangents:

**:Exact:**
Uses the *MikkTSpace* algorithm for tangent computation.
Produces consistent and accurate results that match the tangents used in
Blender's shading system and exported geometry.
This method ensures that tangents align with the normal map space used in rendering.
**:Fast:**
A faster approximate method that interpolates tangents across face corners with matching UVs.
It provides similar results at a much lower computational cost but may
produce less consistent results on complex or uneven surfaces.
For an exact tangent aligned to the surface, the cross product of the
result with the surface normal can be used.

**UV**
The UV map used to calculate the tangent direction.
The UV coordinates define how the tangent vectors are oriented across the surface.

## Outputs

Section anchor. ^rst-6d41f437e423d226

**Tangent**
The tangent direction vector derived from the input UV map.
The output is a normalized vector field that lies along the surface and
indicates the direction of increasing *U* values in the UV space.
It can be combined with normals and bitangents for constructing a complete tangent space basis.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/uv/uv_tangent.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/uv/uv_tangent.html)
