---
title: "Warp Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/deform/warp.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/warp.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/warp.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Warp Modifier
Reference anchor: `bpy.types.WarpModifier`. ^rst-8c30c24512178d24

# Warp Modifier

Section anchor. ^rst-f89f213f9969787b

The *Warp* modifier can be used to warp parts of a mesh to a new location in
a very flexible way, by using two objects to select the "from" and "to" regions.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_warp_example.png).
> Figure option: :align: center
A Warp modifier applied to a grid mesh.

This modifier is a bit tricky to understand at first.
It requires two points, specified by the two target objects' origins.
The "from" point designates a point in space that is pulled toward the "to" point.
It is akin to using
the [Proportional Editing](../../../editors/3dview/controls/proportional_editing.md) in Edit Mode.

## Options

Section anchor. ^rst-413baf9edf874905

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_warp_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Warp modifier.

**Object From**
The object defining the origin transformation of the warp.

**Object To**
The object defining the destination transformation of the warp.

**Preserve Volume**
Enables volume preservation when rotating one of the transforms.

**Strength**
Sets how strong the effect is.

**Vertex Group**
The name of a vertex group which is used to control the influence of the modifier.
If left empty, the modifier affects all vertices equally.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be deformed by the modifier.

The setting reverses the weight values of the group.

### Falloff

Section anchor. ^rst-c9478d1fa842b2bf

**Falloff Type**
Sets the way the strength of the warp change as it goes from the center of the transform to the *Radius* value.
See [Proportional Editing](../../../editors/3dview/controls/proportional_editing.md)
for descriptions of the falloff types.

**Radius**
Sets the distance from the transforms that can be warped by the transform handles.

### Texture

Section anchor. ^rst-1cec20deade39df5

**Texture**
You can finely control which vertices are affected by the warp,
and to what extent, using a texture.

See [common masking options](../common_options.md#^rst-7dc1a4b4303f3498) for a complete reference.

## Usage

Section anchor. ^rst-6a777fdce577d6c7

The *Warp* modifier can be awkward to use sometimes, and its use case is rather small,
but there are a few still. For example, it can be used to have
an interactive [Proportional Editing](../../../editors/3dview/controls/proportional_editing.md)
that can be used for animations.

Another way to use this modifier is similar to
the [Deform Modifier](mesh_deform.md).
This allows you to deform parts of the mesh without having to make a vertex group.

## Examples

Section anchor. ^rst-9f67386281554802

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_warp_example-curve-falloff.png).
> Figure option: :align: center
Warp Modifier with a custom falloff curve.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/warp.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/deform/warp.html)
