---
title: "Blur Attribute Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/attribute/blur_attribute.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/blur_attribute.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/blur_attribute.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Blur Attribute
Reference anchor: `bpy.types.GeometryNodeBlurAttribute`. ^rst-4097017446688d9c

# Blur Attribute Node

Section anchor. ^rst-258f795719d4982f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeBlurAttribute.webp).
> Figure option: :align: right
> Figure option: :alt: Blur Attribute node.
> Figure option: :width: 300px
The *Blur Attribute* node smooths attribute values between neighboring geometry elements.

The goal of each step is mixing values of each element with its neighbors.
The weight for element is factor for multiplying all neighbor's values before accumulating them as new primitive
value.

Blurring will only work with certain geometry types and [attribute domains](../attributes_reference.md#^rst-61216617675fb2cb).
Therefore, the attribute can only be affected on the [Meshes](../../meshes/introduction.md) and
[Curves](../../curves/introduction.md) components.

The domains this node works on is based on the [field context](../fields.md#^rst-8964fda5f16e3bd1) of the node's evaluation.
Only domains with explicit relations with their neighbors will work with this node.
Explicit relations for correct blurring are vertices, edges, and faces of meshes, and curve control points.

**Note**
Blurring of face corner attributes is not handled by this node,
because the ideal behavior for mixing face corner values is not clear.

All [attribute data types](../attributes_reference.md#^rst-633b14f2afe27db7) are supported except
for boolean attributes.

## Inputs

Section anchor. ^rst-9e3b561ff62664ea

**Value**
The immediate value of each primitive to blur.

**Iterations**
Number of repetitions of mixing value with neighbors. Each iteration is independent.
Until one iteration is completed, its results are not used as a source for next blurring.

**Weight**
Weight of each primitive.

## Properties

Section anchor. ^rst-58b9894b10877842

**Data Type**
The [data type](../attributes_reference.md#^rst-633b14f2afe27db7) used for the evaluated data.

## Outputs

Section anchor. ^rst-7bb5cd4d1df8b1e3

**Value**
Values, mixed with neighbors defined number of times.

## Examples

Section anchor. ^rst-476903e065c01183

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_blur_attribute-attribute_example.png).
Input is Mesh Plane. First [Subdivide Mesh Node](../mesh/operations/subdivide_mesh.md) add some
faces for capture color with [Random Value Node](../utilities/random_value.md)
used as hue in [Combine Color Node](../color/combine_color.md) on this.
Now second [Subdivide Mesh Node](../mesh/operations/subdivide_mesh.md) split each face on a lot of new.
Each one new duplicates original attribute.
Blur Attribute node mixes all attributes for each face. Due to this, the result is smoothed.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/blur_attribute.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/attribute/blur_attribute.html)
