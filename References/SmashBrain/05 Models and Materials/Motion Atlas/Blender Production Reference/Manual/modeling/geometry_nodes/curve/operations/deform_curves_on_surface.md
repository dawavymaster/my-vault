---
title: "Deform Curves on Surface Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/operations/deform_curves_on_surface.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/deform_curves_on_surface.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/deform_curves_on_surface.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Deform Curves on Surface
Reference anchor: `bpy.types.GeometryNodeDeformCurvesOnSurface`. ^rst-4ab46ef43e1797ad

# Deform Curves on Surface Node

Section anchor. ^rst-61d8574d5abedf02

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeDeformCurvesOnSurface.webp).
> Figure option: :align: center
> Figure option: :alt: Deform Curves on Surface node.
The *Deform Curves on Surface* node translates and rotates each curve based on the
difference in its root position. The root position is defined by UV coordinates stored
on each curve and the [UV Map](../../../../glossary/index.md#^rst-41c43d8f0e1a0e27) selected for the purpose in the
[Curves surface settings](../../../curves_new/properties.md#^rst-1ab116d99a8b91d5).

The transformation is calculated based on the difference of the original mesh
(before shape keys and modifiers are evaluated), and the final mesh.

Unlike other geometry nodes, this node has quite a few implicit inputs:

- The original and evaluated mesh are retrieved from the modifier object's [surface](../../../curves_new/properties.md#^rst-1ab116d99a8b91d5)
property. This means the node only works for curves objects.
- The original and evaluated UV map are also retrieved from the object's surface property.
- A 3D vector attribute named `rest_position`, used for calculating tangents for rotating
curves that are consistent with the tangents calculated on the original mesh (the rotation
needs to be calculated from the normal and tangent of the original and evaluated meshes).
- A 2D vector attribute on the curve domain named `surface_uv_coordinate` to store the
location of the root positions on the surface mesh's UV map.

In future development, this node will be generalized so the setup is more flexible.

Parts of the internal operation are similar to the [Sample UV Surface Node](../../mesh/sample/sample_uv_surface.md).

**Warning**
In order to achieve consistent deformation after the [Subdivision Surface Modifier](../../../modifiers/generate/subdivision_surface.md),
the *UV Smooth* option of the modifier should be set to *None*. Otherwise the surface UV map will
be subdivided in a way that may invalidate the curve UV attachment points stored in the
`surface_uv_coordinate` attribute.

## Inputs

Section anchor. ^rst-562f2f7a310cd383

**Curves**
Standard curves input.

## Outputs

Section anchor. ^rst-348f796e7ce17104

**Curves**
Standard curves output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/deform_curves_on_surface.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/operations/deform_curves_on_surface.html)
