---
title: "Displace Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/deform/displace.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/displace.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/displace.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Displace Modifier
Reference anchor: `bpy.types.DisplaceModifier`. ^rst-0c1c707105b7eec8

# Displace Modifier

Section anchor. ^rst-c1320004a650d269

The *Displace* modifier displaces vertices in a mesh based on the intensity of a texture.
Either procedural or image textures can be used.

The displacement can be along a particular local axis, along the vertex normal,
or the separate RGB components of the texture can be used to displace vertices in the local X,
Y and Z directions simultaneously (sometimes referred to as *Vector Displacement*).

## Options

Section anchor. ^rst-aa9d41cc8179030d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_displace_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Displace modifier.

**Texture**
The name of the texture from which the displacement for each vertex is derived.
If this field is empty, the modifier defaults to 1.0 (white).

**Coordinates**
The texture coordinate system to use when retrieving values from the texture for each vertex.

See [common masking options](../common_options.md#^rst-7dc1a4b4303f3498) for a complete reference.

**Direction**
The direction along which to displace the vertices.
Can be one of the following:

**X, Y, Z**
Displace along an axis.
**Normal**
Displace along the vertex normal.
**Custom Normal**
Displace along (averaged) [custom normals](../../meshes/structure.md#^rst-16b24155fe7ed35b), instead of vertex normals.
**RGB to XYZ**
Displace along local XYZ axes individually using the RGB components of the texture
(Red values displaced along the X axis, Green along the Y, Blue along the Z).

**Space**
With a direction set to X, Y, Z, or XYZ the modifier can either displace along local or global axes.

**Strength**
The strength of the displacement. After offsetting by the *Midlevel* value,
the displacement will be multiplied by the *Strength* value to give the final vertex offset.

$vertex\_offset = displacement × Strength$

A negative strength can be used to invert the effect of the modifier.

**Midlevel**
The texture value which will be treated as no displacement by the modifier.
Texture values below this threshold will result in negative displacement along the selected direction,
while texture values above it will result in positive displacement.

$displacement = texture\_value - Midlevel$

Recall that color/luminosity values are typically between (0.0 to 1.0) in Blender,
and not between (0 to 255).

**Vertex Group**
The name of a vertex group which is used to control the influence of the modifier.
If left empty, the modifier affects all vertices equally.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be deformed by the modifier.

The setting reverses the weight values of the group.

## Example

Section anchor. ^rst-9aa5cff38807a092

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_displace_example-1.jpg).
> Figure option: :width: 680px
Three different objects created with the Displace modifier.
[Sample blend-file ](https://archive.blender.org/wiki/2015/uploads/9/9e/Manual-Modifier-Displace-Example01.blend).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_displace_example-2.jpg).
> Figure option: :width: 540px
A slime animation created with the Displace modifier.
[Sample blend-file ](https://archive.blender.org/wiki/2015/uploads/6/62/Manual-Modifier-Displace-Slime01.blend).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/displace.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/deform/displace.html)
