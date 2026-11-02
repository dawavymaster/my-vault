---
title: "Decimate Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/decimate.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/decimate.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/decimate.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Decimate Modifier
Reference anchor: `bpy.types.DecimateModifier`. ^rst-26e9788cb4e3f9e6

# Decimate Modifier

Section anchor. ^rst-83ccce2a565fb336

The *Decimate* modifier allows you to reduce the vertex/face count of a mesh with minimal shape changes.

This is not usually used on meshes which have been created by modeling carefully and economically
(where all vertices and faces are necessary to correctly define the shape).
But if the mesh is the result of complex modeling,
sculpting and/or applied [Subdivision Surface](subdivision_surface.md)/
[Multiresolution](multiresolution.md) modifiers,
the *Decimate* one can be used to reduce the polygon count for a performance increase,
or simply remove unnecessary vertices and edges.

Unlike the majority of existing modifiers, this one does not allow
you to visualize your changes in Edit Mode.

The modifier displays the number of remaining faces as a result of the *Decimate* modifier.

## Options

Section anchor. ^rst-37dbefecc55f34b2

### Collapse

Section anchor. ^rst-9dc2e4d6fe850537

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_decimate_panel-collapse.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Decimate modifier in Collapse mode.

Merges vertices together progressively, taking the shape of the mesh into account.

**Ratio**
The ratio of faces to keep after decimation.

  - On 1.0: the mesh is unchanged.
  - On 0.5: edges have been collapsed such that half the number of faces remain (see note below).
  - On 0.0: all faces have been removed.

**Note**
Although the *Ratio* is directly proportional to the number of remaining faces,
triangles are used when calculating the ratio.

This means that if your mesh contains quads or other polygons,
the number of remaining faces will be larger than expected,
because those will remain unchanged if their edges are not collapsed.

This is only true if the *Triangulate* option is disabled.

**Symmetry**
Maintains symmetry on a single axis.

**Triangulate**
Keeps any resulting triangulated geometry from the decimation process.

**Vertex Group**
A vertex group that controls what parts of the mesh are decimated.

**Factor**
The amount of influence the *Vertex Group* has on the decimation.

### Un-Subdivide

Section anchor. ^rst-ef78db46db1149cb

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_decimate_panel-un-subdivide.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Decimate modifier in Un-Subdivide mode.

It can be thought of as the reverse of subdivide.
It attempts to remove edges that were the result of a subdivide operation.
It is intended for meshes with a mainly grid-based topology (without giving uneven geometry).
If additional editing has been done after the subdivide operation, the results may be unexpected.

**Iterations**
The number of times to perform the un-subdivide operation.
Two iterations is the same as one subdivide operation, so you will usually want to use even numbers.

### Planar

Section anchor. ^rst-2ae3837e58f472f2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_decimate_panel-planar.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Decimate modifier in Planar mode.

It reduces details on forms comprised of mainly flat surfaces.

**Angle Limit**
Dissolve geometry which form angles (between surfaces) higher than this setting.

**Delimit**
Prevent dissolving geometry in certain places.

**Normal**
Does not dissolve edges on the borders of areas where the face normals are reversed.
**Material**
Does not dissolve edges on the borders of where different materials are assigned.
**Seam**
Does not dissolve edges marked as [UV Seams](../../meshes/uv/unwrapping/seams.md).
**Sharp**
Does not dissolve edges marked as [Sharp](../../meshes/editing/edge/edge_data.md#^rst-c489de310315e868).
**UVs**
Does not dissolve edges that are part of a UV map.

**All Boundaries**
When enabled, all vertices along the boundaries of faces are dissolved.
This can give better results when using a high *Angle Limit*.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/decimate.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/decimate.html)
