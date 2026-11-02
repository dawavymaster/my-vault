---
title: "Bendy Bones"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/properties/bendy_bones.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/bendy_bones.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/bendy_bones.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/bendy_bones.rst#L1).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/bendy_bones.rst#L2).

Reference anchor: `bendy-bones`. ^rst-23942beffcf7ea4d

# Bendy Bones

Section anchor. ^rst-0a784f2b538ad841

**UI reference**
:Mode:      All Modes
:Panel:     **Bone → Bendy Bones**
Bendy Bones (B-Bones) are an easy way to replace long chains of many small rigid bones.
A common use case for curved bones is to model spine columns or facial bones.

## Technical Details

Section anchor. ^rst-d2cc037c110a6b7a

Blender treats the bone as a section of a Bézier curve passing through the bones' joints.
Each of the *Segments* will bend and roll to follow this invisible curve
representing a tessellated point of the Bézier curve.
The control points at each end of the curve are the endpoints of the bone.
The shape of the B-Bones can be controlled using a series of properties or
indirectly through the neighboring bones (i.e. first child and parent).
The properties construct handles on either end of the bone to control the curvature.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/bendy_bones.rst#L30).

When using the B-bone as a constraint target [ui-data-id](../../../../interface/controls/templates/data_block.md#^rst-eb3d55a97429e6ec) offers an option to follow the curvature.

**Note**
However, if the bone is used as a target rather than to deform geometry,
only *Armature* and *Copy Transforms* constraints will use the full
transformation including roll and scale.

## Display

Section anchor. ^rst-853a6e184fe44721

You can see these segments only if bones are visualized as *B-bones*.

When not visualized as *B-Bone*\ s, bones are always shown as rigid sticks,
even though the bone segments are still present and effective.
This means that even in e.g. *Octahedron* visualization,
if some bones in a chain have several segments,
they will nonetheless smoothly deform their geometry.

## Rest Pose

Section anchor. ^rst-c8b13b69c256f5e9

The initial shape of a B-Bone can be defined in Edit Mode as a rest pose of that bone.
This is useful for curved facial features like curved eyebrows or mouths.

B-Bones have two sets of the Bendy Bone properties -- one for Edit Mode (i.e. the Rest Pose/Base Rig) and
another for Pose Mode -- adding or multiplying together their values to get the final transforms.

## Example

Section anchor. ^rst-0c2134afaeaee99c

**Table — structured rows**
**Row 1**
**Column 1:**
Reference anchor: `fig-rig-bone-intro-bbone`. ^rst-a1e984c33e42ade6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_bendy-bones_b-bones-1.png).
Bones with just one segment in Edit Mode.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_bendy-bones_b-bones-2.png).
The Bézier curve superposed to the chain, with its handles placed at bones' joints.

**Row 2**
**Column 1:**
Reference anchor: `fig-rig-bone-intro-same`. ^rst-8d62202a8ef67839

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_bendy-bones_b-bones-3.png).
The same armature in Object Mode.

**Column 2:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/bendy_bones.rst#L84).

In Fig. [fig-rig-bone-intro-bbone](bendy_bones.md#^rst-a1e984c33e42ade6) we connected three bones,
each one made of five segments.

Look at Fig. [fig-rig-bone-intro-same](bendy_bones.md#^rst-8d62202a8ef67839),
we can see how the bones' segments smoothly "blend" into each other, even for roll.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_bendy-bones_pose-mode.png).
An armature in Pose Mode, B-Bone visualization: Bone.003 has one segment,
Bone.004 has four, and Bone.005 has sixteen.

## Options

Section anchor. ^rst-5d6ddc6706664848

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_bendy-bones_options.png).
> Figure option: :align: right
Bendy Bones panel.

Reference anchor: `bpy.types.EditBone.bbone_segments`. ^rst-989f5c7dc0d39a1b

**Segments**
The number of segments, which the given bone is subdivided into.
Segments are small, rigid linked child bones that interpolate between the root and the tip.
The higher this setting, the smoother "bends" the bone, but the heavier the pose calculations.

Reference anchor: `bpy.types.EditBone.bbone_x`. ^rst-64ac8b070ff5ec48

Reference anchor: `bpy.types.EditBone.bbone_z`. ^rst-92860712f0dcc96f

**Display Size X, Z**
Controls the visible thickness of the bone segments when the armature is rendered in the *B-Bones* mode.

Reference anchor: `bpy.types.EditBone.bbone_mapping_mode`. ^rst-21d72cb20cc0b444

**Vertex Mapping**
Controls how vertices are weighted to the individual segments of a B-Bone for deformations:

**:Straight:**
A fast mapping that works well for B-Bones with a straight or gently curved rest pose.
**:Curved:**
A slower mapping that improves deformations for B-Bones with a strongly curved rest pose. This should
be used selectively when needed.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_bendy-bones_vertex-mapping.png).
> Figure option: :width: 300px
Straight vs Curved vertex mapping on a B-Bone with a strongly curved rest pose.

Reference anchor: `bpy.types.EditBone.bbone_curveinx`. ^rst-b376362180009672

Reference anchor: `bpy.types.EditBone.bbone_curveinz`. ^rst-a9818d7480ef61b8

**Curve In/Out X, Y, Z**
Applies offsets to the curve handle positions on the plane perpendicular to the bone's primary (Y) axis.
As a result, the handle moves per axis (XZ) further from its original location, causing the curve to bend.

Reference anchor: `bpy.types.EditBone.bbone_rollin`. ^rst-b5420e16be67defa

Reference anchor: `bpy.types.EditBone.bbone_rollout`. ^rst-67fca9293d83b66a

**Roll In, Out**
The roll value (or twisting around the main Y axis of the bone) is interpolated per segment,
between the start and end roll values.
It is applied as a rotational offset on top of the rotation defined by the handle bones.

Reference anchor: `bpy.types.EditBone.use_endroll_as_inroll`. ^rst-c67e731509d29bc8

**Inherit End Roll**
If enabled, the *Roll Out* value of the *Start Handle* bone (connected parent by default)
will be implicitly added to the *Roll In* setting of the current bone.

Reference anchor: `bpy.types.EditBone.bbone_scalein`. ^rst-13572ab1b3f94838

Reference anchor: `bpy.types.EditBone.bbone_scaleout`. ^rst-2dbe72a81d76c01a

**Scale In/Out X, Y, Z**
Scaling factors that adjust the thickness of each segment for the X and Z axes,
or introduce non-uniform spacing along the Y axis. Similar to *Roll* it is
interpolated per segment.

Since all segments are still uniformly scaled in the Y direction to fit the actual length of the curve,
only the ratio between *Scale In Y* and *Scale Out Y* actually matters.

Reference anchor: `bpy.types.EditBone.bbone_easein`. ^rst-4eba42817c8ef64b

Reference anchor: `bpy.types.EditBone.bbone_easeout`. ^rst-f6c71c7398a64aaf

**Ease In, Out**
The *Ease In/Out* number fields, change the "length" of the ["auto"](../../../../modeling/curves/structure.md#^rst-93a597c0d2327090) Bézier handle
to control the "root handle" and "tip handle" of the bone, respectively.
These values are proportional to the default length,
which of course automatically varies depending on [bone length](transform.md#^rst-f087d44671a09172),
angle with the reference handle, and so on.

Although easing is a scale-like value, the Edit Mode and Pose Mode versions of the values are added,
so they get corresponding start values of 1 and 0 by default.

**Table: Ease In/Out settings example, with a materialized Bézier curve. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_bendy-bones_curve-in-out-1.png).
> Figure option: :width: 320px
Bone.004 with default In and Out (1.0).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_bendy-bones_curve-in-out-2.png).
> Figure option: :width: 320px
Bone.004 with In at 2.0, and Out at 0.0.

Reference anchor: `bpy.types.EditBone.use_scale_easing`. ^rst-1cef894cd2dcda36

**Scale Easing**
If enabled, the final easing values are implicitly multiplied by the corresponding *Scale Y* values.

### Custom Handles

Section anchor. ^rst-e6c6e5ee3d3e13b7

B-Bones can use custom bones as their reference bone handles, instead of only using the connected parent/child bones.

Reference anchor: `bpy.types.EditBone.bbone_handle_type_start`. ^rst-24b277c875315334

Reference anchor: `bpy.types.EditBone.bbone_handle_type_end`. ^rst-9c0e298fc87a64d7

**Start/End Handle**
Specifies the type of the handle from the following choices:

**:Automatic:**
The connected parent (or first connected child) of the bone is chosen as the handle.
Calculations are done according to the *Absolute* handle type below.
**:Absolute:**
The Bézier handle is controlled by the **position** of the head (tail)
of the handle bone relative to the head (tail) of the current bone.
Note that for this to work, there must be a nonzero distance between these bones.
If the handle is also a B-Bone, additional processing is applied to further
smooth the transition, assuming that the bones in effect form a chain.
**:Relative:**
The Bézier handle is controlled by the **offset** of the head (tail) of the handle bone from its rest pose.
The use of this type is not recommended due to numerical stability issues near zero offset.
**:Tangent:**
The Bézier handle is controlled by the **orientation** of the handle bone, independent of its location.

Reference anchor: `bpy.types.EditBone.bbone_custom_handle_start`. ^rst-8f629fb37dc0bb58

Reference anchor: `bpy.types.EditBone.bbone_custom_handle_end`. ^rst-586b1ed2669707b4

**Custom Handle**
For types other than *Automatic*, a bone to use as handle has to be manually selected.
Switching to a custom handle type without selecting a bone can be used to effectively disable the handle.

It is valid for two bones to refer to each other as handles -- this correlation is applied
in connected chains with *Automatic* handles.

Reference anchor: `bpy.types.EditBone.bbone_handle_use_scale_start`. ^rst-c8e036882d2cf91b

Reference anchor: `bpy.types.EditBone.bbone_handle_use_scale_end`. ^rst-2f64f717ad9cfba2

Reference anchor: `bpy.types.EditBone.bbone_handle_use_ease_start`. ^rst-ade91a1ea74fc7d3

Reference anchor: `bpy.types.EditBone.bbone_handle_use_ease_end`. ^rst-fb48520600e2e1c4

**Scale X/Y/Z/Ease**
If enabled, the final Scale and/or Ease values are multiplied by the corresponding local scale
channels of the handle bone. This step is applied independently of *Scale Easing* and doesn't
interact with it, i.e. enabling *Y* and *Scale Easing* doesn't replace the *Ease* toggle.
These toggles are a more efficient replacement for up to eight trivial drivers passing segment scale data
from the handle bones into the B-Bone option properties.

**Tip: Keying Set**
The "BBone Shape" [Keying Set](../../../keyframes/keying_sets.md) includes all Bendy Bones properties.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_bendy-bones_settings-demo.png).
Visualization of the Bendy Bones properties.

From Left: 1) Curve X/Y offsets, 2) Scale In/Out, 3) Roll In/Out

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/bendy_bones.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/properties/bendy_bones.html)
