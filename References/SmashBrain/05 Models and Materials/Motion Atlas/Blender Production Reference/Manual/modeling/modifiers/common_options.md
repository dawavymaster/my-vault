---
title: "Common Modifier Options"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/common_options.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/common_options.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/common_options.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Common Modifier Options

Section anchor. ^rst-e034b689f5f00d3a

Some options are commonly used by many modifiers, and share the same behavior across all of those.
In particular, many offer ways to precisely mask and weight their effect on a vertex basis
(using either vertex groups and/or textures).

Reference anchor: `modifiers-common-options-masking`. ^rst-7dc1a4b4303f3498

## Vertex Group

Section anchor. ^rst-1bc649c8f69dadbc

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_common-options_vertex-group.png).
> Figure option: :align: right
Typical modifier Vertex Group options.

[Vertex Groups](../meshes/properties/vertex_groups/introduction.md) are an easy way to control
which vertices are affected by a modifier, and to which extent (using their weights).
They are available when modifying meshes or lattices.

**Tip**
Vertex groups can also be edited and even animated using
the [Vertex Weight modifiers](modify/weight_edit.md#^rst-142de83ebb66acf8).

**Vertex Group**
The vertex group name.

**Warning**
The group is referenced by its name. That means that if you rename it, the link to the renamed vertex group
will be lost by all modifiers using it (their field will turn red),
and you'll have to select the proper group again in all of them.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be deformed by the modifier.

The setting reverses the weight values of the group.
Only available in some modifiers.

## Texture

Section anchor. ^rst-4362d8bd00e4ba98

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_common-options_texture.png).
> Figure option: :align: right
Typical modifier Texture options.

Those options allow to use any kind of image (including parametric ones) to control the modifier's effect.
Most of the time, only the value (grayscale) of the texture is used,
but in some cases (like with some modes of the [Displace modifier](deform/displace.md#^rst-0c1c707105b7eec8)),
the whole RGB color components might be exploited.

**Tip**
Textures can be animated (either using videos, or by animating the mapping coordinates...).

**Texture**
The [texture data-block](../../render/materials/legacy_textures/introduction.md) to use.

**Tip**
Clicking on [icon omitted: properties] (properties icon) takes you directly
to the selected texture's settings in the *Texture Properties* tab.

**Texture Coordinates**
The texture's coordinates to get each vertex' value:

**UV**
Take texture coordinates from face UV coordinates.

**UV Map**
The [UV Map](../../glossary/index.md#^rst-41c43d8f0e1a0e27) from which to take texture coordinates. If the object has no
UV coordinates, it falls back to the *Local* coordinate system. If this field is blank,
but there is a UV map available (e.g. just after adding the first UV map to the mesh),
the currently active UV map will be used.

**Note**
Since UV coordinates are specified per face, the UV texture coordinate system currently determines the UV
coordinate for each vertex from the first face encountered which uses that vertex.
Any other faces using that vertex are ignored.

This may lead to artifacts if the mesh has non-contiguous UV coordinates.

**Object**
Take the texture coordinates from another object's coordinate system.

**Object**
The object from which to take texture coordinates.
Moving the object will therefore alter the coordinates of the texture mapping.

If this field is blank, it falls back to the *Local* coordinate system.

**Note**
Moving the original object will **also** result in a texture coordinate update.
As such, if you need to maintain a displacement coordinate system while moving the modified object,
consider [parenting](../../scene_layout/object/editing/parent.md#^rst-a17d26a430bc3fb8) the coordinate object to the modified object.

**Global**
Take the texture coordinates from the global coordinate system.
**Local**
Take the texture coordinates from the object's local coordinate system.

**Use Channel**
Which channel to use as value source
(only available with a few modifiers currently, others follow the *Intensity* behavior,
unless otherwise specified).

**Intensity**
The average of the RGB channels (if RGB(1.0, 0.0, 0.0) value is 0.33).
**Red/Green/Blue/Alpha**
One of the color channels' values.
**Hue**
The hue from the HSV color model
(i.e. the color in the standard wheel, e.g. blue has a higher hue value than yellow).
**Saturation**
The saturation from the HSV color model (e.g. the value for pure red is 1.0, for gray is 0.0).
**Value**
The value from the HSV color model.

**Note**
All of the channels above are gamma corrected, except for *Intensity*.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/common_options.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/common_options.html)
