---
title: "Mapping Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/utilities/vector/mapping.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/mapping.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/mapping.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeMapping`. ^rst-ffcd333cc660561c

# Mapping Node

Section anchor. ^rst-5f6e07666406ee1d

The *Mapping* node transforms the input vector by applying translation, rotation, and scaling.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeMapping.webp).
> Figure option: :alt: Mapping node.
## Inputs

Section anchor. ^rst-086eab58d87b4f80

The inputs of the node are dynamic. In particular, the *Location* input is only available in
the *Texture* and *Point* vector types.

**Vector**
The vector to be transformed.

**Location**
The amount of translation along each axis.

**Rotation**
The amount of rotation along each axis. XYZ order.

**Scale**
The amount of scaling along each axis.

## Properties

Section anchor. ^rst-53407c235084421a

**Vector Type**
The node applies the transformation differently depending on the semantic type of the input vector.

**:Point:**
For this vector type, the node performs a straightforward transformation.

Transforming a texture coordinates is analogous to transforming a UV map.
For instance, translating the texture coordinates along the **positive** X axis would result
in the evaluated texture to move in the **negative** X axis, much like if one translated a UV map.
Similarly, scaling the texture coordinates **up** would result in the evaluated texture to scale **down**.
So transforming the texture coordinates would appear to have the opposite effect on the evaluated texture.

The order of transformation is: Scale --> Rotate --> Translate, which means:

    - Translation moves the input along the local rotation axis.
    - Rotation rotates the input around the origin of the space.
    - Scaling scales the input along the global axis.
**:Texture:**
For this vector type, the node performs an inverse transformation.

Inverse transforming a texture coordinates would, as opposed to the *Point* type,
transform the evaluated texture itself. For instance, translating the texture coordinates along
the positive X axis would result in the evaluated texture to move in the positive X axis,
as one would expected. Similarly, scaling the texture coordinates up would result in
the evaluated texture to scale up, as one would expect.

The order of transformation is: Translate --> Rotate --> Scale, which means:

    - Translation moves the input along the global axis.
    - Rotation rotates the input around the translation vector.
    - Scaling scales the input along the local rotation axis.
**:Vector:**
For this vector type, a *Point* transformation is performed, but with zero translation.
**:Normal:**
For this vector type, the node performs the inverse transpose of the transformation and normalize the result.
Such transformation ensures correct normals after non-uniform scaling.
So this type should be used when transforming normals.

## Outputs

Section anchor. ^rst-18813ec3937860bf

**Vector**
The input vector after transformation.

## Examples

Section anchor. ^rst-c1592d658fdfcc61

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_vector_mapping_example.png).
Mapping node example.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/vector/mapping.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/utilities/vector/mapping.html)
