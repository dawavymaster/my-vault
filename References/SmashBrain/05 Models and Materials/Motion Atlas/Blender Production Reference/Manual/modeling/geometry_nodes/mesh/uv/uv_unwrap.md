---
title: "UV Unwrap Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/uv/uv_unwrap.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/uv/uv_unwrap.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/uv/uv_unwrap.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; UV Unwrap
Reference anchor: `bpy.types.GeometryNodeUVUnwrap`. ^rst-b0d733a05f90d6a4

# UV Unwrap Node

Section anchor. ^rst-5588fadf6e76c1a9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeUVUnwrap.webp).
> Figure option: :align: right
> Figure option: :alt: UV Unwrap node.
The *UV Unwrap Node* generates UV map islands based on a selection of seam edges.
The node implicitly performs a [Pack Islands](pack_uv_islands.md)
operation upon completion, because the results may not be generally useful otherwise.

**See also**
The [bpy.ops.uv.unwrap](../../../meshes/editing/uv.md#^rst-096a8fb178231215) operator performs a similar operation in the UV editor.
Unlike the Unwrap operator, the node doesn't perform aspect ratio correction,
because it is trivial to implement with a [Vector Math](../../utilities/vector/vector_math.md).

## Inputs

Section anchor. ^rst-da0f922a9edd5595

**Selection**
Faces to participate in the unwrap operation.
UVs that are part of any other face will not be affected.

**Seam**
Edges to mark where the mesh is "cut" for the purposes of unwrapping.

**Margin**
The distance to leave between UV islands.

**Fill Holes**
Virtually fill holes in mesh before unwrapping, to better avoid overlaps and preserve symmetry.

**Method**
**:Angle Based:**
This method gives a good 2D representation of a mesh.
**:Conformal:**
Uses LSCM (Least Squares Conformal Mapping). This usually gives a less accurate UV
mapping than Angle Based, but works better for simpler objects.

## Output

Section anchor. ^rst-2e7949ba88fbc672

**UV**
The generated UV coordinates between 0 and 1 for each face corner in the selected faces.

**Note**
In order for Blender to recognize the created attribute as a UV map,
it must be created with the [Store Named Attribute Node](../../attribute/store_named_attribute.md)
on the [Face Corner](../../attributes_reference.md#^rst-61216617675fb2cb) domain with the [2D Vector](../../attributes_reference.md#^rst-633b14f2afe27db7) data type.
This is necessary because there is no 2D Vector socket type.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/uv/uv_unwrap.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/uv/uv_unwrap.html)
