---
title: "Skin Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/skin.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/skin.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/skin.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Skin Modifier
Reference anchor: `bpy.types.SkinModifier`. ^rst-8a007b9a5c3ee0c3

# Skin Modifier

Section anchor. ^rst-d6ed4855fe53cc51

The *Skin* modifier uses vertices and edges to create a skinned surface,
using a per-vertex radius to better define the shape.
The output is mostly quads, although some triangles will appear around intersections.

It is a quick way to generate base meshes for sculpting and/or smooth organic shapes with
arbitrary topology.

**Note**
Faces in the original geometry are ignored.

## Options

Section anchor. ^rst-44d340da7e05782a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_skin_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Skin modifier.

**Branch Smoothing**
A branch point is a vertex with three or more connected edges.
These areas tend to produce more complicated topology, some of which may overlap.
This setting relaxes the surface around these points,
with the side effect of shrinking it.

**Symmetry**
These checkboxes are used to keep the output topology symmetrical in their respective axes.
In other words, using it avoids merging triangles across an axis unless the triangles form a symmetric quad.

**Note**
They do not add geometry flipped across an axis.
For that, the [Mirror](mirror.md) modifier should be used,
typically placed above the Skin one.

**Smooth Shading**
Output faces with smooth shading rather than flat shading.
The smooth/flat shading of the input geometry is not preserved.

**Create Armature**
Create an armature on top of the object. Each edge becomes a bone.

**Note**
If the root vertex has more than one adjacent edge,
an extra bone will be created to serve as the root.

This tool does the following:

1. A new armature object is added with bones matching the input mesh.
    The active selection is switched to the new armature.
1. Weight groups are added to the input mesh. The Skin modifier propagates these weights to the output as well.
1. An [Armature](../deform/armature.md) modifier is added directly below the Skin one.
    Note that the Armature modifier is being applied after
    the Skin one because it should only deform the output,
    whereas if it were above, it might change the resulting topology.

**Add Skin Data**
This modifier uses a [custom set of data](skin.md#^rst-f1bb5f27f86f2146) in the mesh,
that is generated automatically when you add the modifier the first time.

However, you may remove that data, or lose it some way or the other. That operator will generate it again.

**Mark/Clear Loose**
By default, a branch vertex (vertex with three or more connected edges)
will generate extra edge loops along adjacent edges in order to keep the output tight.
Branches can be made loose by clicking *Mark Loose*, which will allow the output to stretch between
all adjacent vertices. This can be disabled again by clicking *Clear Loose*.

**Mark Root**
Marking a vertex as root causes that vertex to be used for calculating rotations for connected limbs.
Root vertices also affect the armature output, they will be used as the origin for the root bones.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/skin.rst#L83).

Each set of connected vertices should have one root node
(one is selected by default if you do not assign any manually).
*Mark Root* enforces the one-root per set rule, so it is not necessary to manually unmark roots.

**Equalize Radii**
Makes the skin radii of selected vertices equal on each axis.

Reference anchor: `modeling-modifiers-generate-skin-data`. ^rst-f1bb5f27f86f2146

## Skin Mesh Data

Section anchor. ^rst-5800e669472716aa

That modifier needs a set of specific data in the original mesh to work properly.
This data allows you to define the root vertices of each tree, which ones are loose,
and the size (radius) of the skin at each vertex. The radii of input vertices can be individually
scaled in Edit Mode with the [Skin Resize](../../meshes/editing/mesh/transform/skin_resize.md).

## Examples

Section anchor. ^rst-013949ba1a60dabc

Reference anchor: `fig-modifier-skin-creature`. ^rst-ad6d4e72710d63ae

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_skin_example.png).
Simple creature, made with only the Skin and Subdivision Surface modifiers.

## External Links

Section anchor. ^rst-1af7fa34071949f9

- [Skin Modifier Development at Blender Nation ](https://www.blendernation.com/2011/03/11/skin-modifier-development/) --
An early demonstration of the Skin Modifier by Nicholas Bishop (March 2011).
- Ji, Zhongping; Liu, Ligang; Wang, Yigang (2010).
B-Mesh: A Fast Modeling System for Base Meshes of 3D Articulated Shapes,
Computer Graphics Forum 29(7), pp. 2169-2178. -- The work this modifier is based on
([DOI 10.1111/j.1467-8659.2010.01805.x ](https://doi.org/10.1111/j.1467-8659.2010.01805.x)).
- [Related thread on Blender artists ](https://blenderartists.org/t/499364).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/skin.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/skin.html)
