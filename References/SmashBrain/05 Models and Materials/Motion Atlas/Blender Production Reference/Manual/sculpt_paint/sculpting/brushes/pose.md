---
title: "Pose"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/pose.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/pose.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/pose.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Pose

Section anchor. ^rst-52fa45261a72cf10

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
Deform a model simulating armature-like workflow.
This can either be useful for posing a model without a rig,
adjusting the proportions of a mesh or other fast deformations.

The brush will automatically determine an origin point,
indicated with a white line on the brush cursor.

If the [Deformation Target](../../brush/brush_settings.md#^rst-5d8e9a693a7efe11)
is changed, the brush can also be used for cloth sculpting.

## Brush Settings

Section anchor. ^rst-4ea22437e032d1d3

### General

Section anchor. ^rst-14dc71b369a021f0

Only Size and Auto-Masking has an impact on the brush behavior for this brush.

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-6c9b185850712238

Reference anchor: `bpy.types.Brush.pose_deform_type`. ^rst-34ecb0171b7092f3

**Deformation**
Deformation type that is used by the brush.

**:Rotate/Twist:**
Rotates the mesh around the pose origin.
When pressing **Ctrl**, the brush applies a twist rotation
instead (and disables any IK segments that are used).
**:Scale/Translate:**
Scale the mesh based on the pose origin.
While holding **Ctrl** the brush moves the mesh.
**:Squash/Stretch:**
Works similar to *Scale/Translate* however, it applies different
scale values along different axes to achieve the stretching effect.

Reference anchor: `bpy.types.Brush.pose_origin_type`. ^rst-cc985901648a2475

**Rotation Origins**
Method to set the rotation origin for the pose origin or individual IK segments.

**:Topology:**
Sets the rotation origin automatically using the topology and shape of the mesh.
**:Face Sets:**
Creates a pose segment per [Face Set](../editing/face_sets.md#^rst-576df2af6857dab4), starting from the active face set.
This can lead to the most accurate and desirable results.
**:Face Sets FK:**
Simulates a [Forward Kinematics](../../../glossary/index.md#^rst-39cc5596d572592f) deformation using the [Face Set](../editing/face_sets.md#^rst-576df2af6857dab4)
under the cursor as control.

Reference anchor: `bpy.types.Brush.pose_offset`. ^rst-6d3a98db854e1cba

**Pose Origin Offset**
Offset of the pose origin in relation to the brush radius.
This is useful to manipulate areas with a lot of complex shapes like fingers.

Reference anchor: `bpy.types.Brush.pose_smooth_iterations`. ^rst-fd62c673323c859b

**Smooth Iterations**
Controls the smoothness of the falloff of the deformation.

Reference anchor: `bpy.types.Brush.pose_ik_segments`. ^rst-46286492d81f5ab3

**Pose IK Segments**
Controls how many [IK segments](../../../animation/armatures/posing/bone_constraints/inverse_kinematics/introduction.md#^rst-4c0479447844dc2a)
are going to be created for posing.
This can be seen by a divided white line on the cursor.
This is also useful for making curved deformations with the pose brush,
like hair clumps and tails.

Reference anchor: `bpy.types.Brush.use_pose_lock_rotation`. ^rst-7f38e0aae9d534c8

**Lock Rotation when Scaling**
When using *Scale/Translate Deformation*, do not rotate the segment; only scaling is applied.

Reference anchor: `bpy.types.Brush.use_pose_ik_anchored`. ^rst-3e0806066cf430d1

**Keep Anchor Point**
Keeps the position of the last segment in the IK chain fixed.
If this is disabled, the mesh can be dragged around more freely,
creating snake like shapes.

Reference anchor: `bpy.types.Brush.use_connected_only`. ^rst-95a8d1ee84da1de9

**Connected Only**
The brush will only affect topologically connected elements.
Disabling this will allow deforming multiple disconnected meshes at the same time,
for example characters with clothing & shoes.

Disabling this setting can have a big impact on performance,
as neighboring elements will be merged internally.
Keeping the *Max Element Distance* as low as possible
will help counteract the performance impact.

Reference anchor: `bpy.types.Brush.disconnected_distance_max`. ^rst-da1e1b113cf412d9

**Max Element Distance**
Maximum distance to search for disconnected loose parts in the mesh.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/pose.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/pose.html)
