---
title: "UV Warp Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/modify/uv_warp.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/uv_warp.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/uv_warp.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; UV Warp Modifier
Reference anchor: `bpy.types.UVWarpModifier`. ^rst-e97c4e2d1e5e214a

# UV Warp Modifier

Section anchor. ^rst-7ef1e0b9ac16273f

The *UV Warp* modifier transforms an object's UV map based on values or two objects.
Its purpose is to give you direct control over the object's UVs in the 3D Viewport,
allowing you to directly move, rotate, and scale existing UV coordinates
using defined values or a controller object or bone.

## Options

Section anchor. ^rst-3704ad8064961456

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_uv-warp_panel.png).
> Figure option: :align: right
**UV Map**
Which UV map to modify; if not set it defaults to the active rendering layer.

**UV Center**
The center point of the UV map to use when applying scale or rotation.
With (0, 0) at the bottom left and (1, 1) at the top right.

**Axis U, V**
The axes to use when mapping the 3D coordinates into 2D.

**Object From, To**
The two objects used to define the transformation. See [Usage](uv_warp.md#^rst-fa002716db799187) below.

**Vertex Group**
The vertex group can be used to scale the influence of the transformation per vertex.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be deformed by the modifier.

The setting reverses the weight values of the group.

### Transform

Section anchor. ^rst-2edafd9851d5b0df

**Offset**
Amount to move the UV map.
**Scale**
Amount to scale the UV map.
**Rotation**
Amount to rotate the UV map.

## Usage

Section anchor. ^rst-fa002716db799187

How the UVs are warped is determined by the difference between the transforms (location, rotation and scale)
of the *from* and *to* objects.

If the *to* object has the same transforms as the *from* object, the UVs will not be changed.

Assuming the *UV Axis* of the modifier is X/Y and the scale of the objects is (1, 1, 1), if the *to* object is
one unit away from the *from* object on the X axis, the UVs will be transformed on the U axis (horizontally)
by one full UV space (the entire width of the image).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/uv_warp.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/modify/uv_warp.html)
