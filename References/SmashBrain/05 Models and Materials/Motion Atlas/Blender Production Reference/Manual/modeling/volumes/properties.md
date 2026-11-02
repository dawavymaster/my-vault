---
title: "Volume Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/volumes/properties.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/volumes/properties.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/volumes/properties.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Volume Properties

Section anchor. ^rst-ff7fb5e82152ef2d

Reference anchor: `bpy.types.VolumeGrids`. ^rst-c35041c35c51a1ec

## Grids

Section anchor. ^rst-4a18184c77bb85cd

The [ui-list-view](../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) shows the grids in the OpenVDB-file, listing their name and data type.
A "grid" is a set of volumetric data, which typically stores the density of each voxel
but can also contain temperatures, velocities and so on.

Click a grid to make the volume object display it.

## OpenVDB File

Section anchor. ^rst-f04f056a1249cad7

Reference anchor: `bpy.types.Volume.filepath`. ^rst-443f669d8578c16c

**File Path**
The VDB file to use.

Reference anchor: `bpy.types.Volume.is_sequence`. ^rst-6d3d855d172d44f1

**Sequence**
Loads further VDB files, one for each frame in an animation. Much like with image sequences,
all the files should have a numerical suffix in their name; so if you selected smoke-000.vdb
in the *File Path*, there should be a smoke-001.vdb, a smoke-002.vdb and so on.

Reference anchor: `bpy.types.Volume.frame_duration`. ^rst-b10b5ec5cfa9009f

**Frames**
How many frames of the sequence to use.

Reference anchor: `bpy.types.Volume.frame_start`. ^rst-8e30cda6318eb2e9

**Start**
Scene frame at which the sequence should start.

Reference anchor: `bpy.types.Volume.frame_offset`. ^rst-5447a31631bb1b59

**Offset**
How many frames of the sequence to skip at the beginning.

Reference anchor: `bpy.types.Volume.sequence_mode`. ^rst-47feb6495b923be2

**Mode**
How the volume should behave before the sequence's first frame (*Start*) and after its
last (*Start* + *Frames*).

**:Clip:**
Show nothing.
**:Extend:**
Keep showing the first/last frame of the sequence.
**:Repeat:**
Play the sequence again (and again, and again...).
**:Ping-Pong:**
Play the sequence forwards, then backwards, then forwards again and so on.

Reference anchor: `bpy.types.VolumeDisplay`. ^rst-310c49f37be4ac09

## Viewport Display

Section anchor. ^rst-8e44f3ecefaaaa53

Reference anchor: `bpy.types.VolumeDisplay.wireframe_type`. ^rst-7a7a13631a66fa9e

**Wireframe**
Method used to represent volumes in [wireframe](../../editors/3dview/display/shading.md#^rst-21070e8bd662fc84) shading mode.
For heavy volume data sets, it can be useful to set the object to always display as wireframe.
This way, the 3D Viewport remains responsive but the volume still appears in the final render.

**:None:**
The volume is not displayed in wireframe mode.
**:Bounds:**
Displays the volume as a [Bounding Box](../../glossary/index.md#^rst-749b8100b1db7b73) for the entire grid.
**:Boxes:**
Displays bounding boxes for nodes in the volume tree.
**:Points:**
Displays points for nodes in the volume tree.

Reference anchor: `bpy.types.VolumeDisplay.wireframe_detail`. ^rst-ab3e19fbe1048e80

**Detail**
The amount of detail to display for *Boxes* or *Points* wireframe mode.

**:Coarse:**
Display one box or point for each intermediate tree node.
**:Fine:**
Display a box or point for each leaf node containing 8×8 voxels.

Reference anchor: `bpy.types.VolumeDisplay.density`. ^rst-201d38e67603fe37

**Density**
Thickness of the volume in the 3D Viewport.
The density of the volume in the render is adjusted via
[Volume Shading](../../render/shader_nodes/shader/volume_principled.md).

Reference anchor: `bpy.types.VolumeDisplay.interpolation_method`. ^rst-8af977e0fe8cb571

**Interpolation**
Interpolation method to use for the visualization of the fluid grid.

**:Linear:**
Linear interpolation between voxels. Gives good smoothness and speed.
**:Cubic:**
Cubic interpolation between voxels. Gives smoothed high quality interpolation, but is slower.
**:Closest:**
No interpolation between voxels. Gives raw voxels.

Reference anchor: `bpy.types.VolumeDisplay.use_slice`. ^rst-fc7323e03009af03

### Slice

Section anchor. ^rst-7825184fbee5ba2d

Renders only a single 2D section of the domain object.

Reference anchor: `bpy.types.VolumeDisplay.slice_axis`. ^rst-0e30f6a40c34a6b1

**Axis**
**:Auto:**
Adjust slice direction according to the view direction.
**:X/Y/Z:**
Slice along the X, Y, or Z axis.

Reference anchor: `bpy.types.VolumeDisplay.slice_depth`. ^rst-bd519f6d7f4c3284

**Position**
Position of the slice relative to the length of the respective domain side.

Reference anchor: `bpy.types.VolumeRender`. ^rst-9754a198adad91bb

## Render

Section anchor. ^rst-ddde69350a41d9d7

Reference anchor: `bpy.types.VolumeRender.space`. ^rst-bfd5f72fbd646a05

**Space**
Specifies how volume density and step size are computed.

**:Object:**
Keeps volume *Density* and *Detail* the same regardless of object scale.
**:World:**
Specify *Step Size* and *Density* in world space.

Reference anchor: `bpy.types.VolumeRender.clipping`. ^rst-6aee3ce1c3d185ff

**Clipping **Cycles Only****
Value under which voxels are considered empty space to optimize rendering.

Reference anchor: `bpy.types.VolumeRender.precision`. ^rst-b56a9359b0e812bc

**Precision **Cycles Only****
Specifies volume data precision. Lower values reduce memory consumption at the cost of detail.

- :Full: Full float (Use 32 bit for all data).
- :Half: Half float (Use 16 bit for all data).
- :Variable: Automatically use less precision for less noticeable areas.

Reference anchor: `bpy.types.Volume.velocity_grid`. ^rst-d9f824d9253b8574

**Velocity Grid **Cycles Only****
The name of the grid that contains voxel velocities, for calculating motion blur.
This can be the name of a single grid containing 3D vectors,
or a prefix of three separate grids containing scalar values.
In the latter case, the X grid should have a name suffix of `x`, `.x` or `_x`,
with similar conventions for the Y and Z grids.

Reference anchor: `bpy.types.Volume.velocity_unit`. ^rst-e375a3200ec1f9a0

**Velocity Unit **Cycles Only****
Whether the velocity grid(s) specify distances per frame or per second.

Reference anchor: `bpy.types.Volume.velocity_scale`. ^rst-5efc0edbb9f1b1b8

**Velocity Scale **Cycles Only****
A custom multiplier to apply to the velocities in the VDB.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/volumes/properties.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/volumes/properties.html)
