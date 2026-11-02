---
title: "Bone Positioning Guide"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: addons/rigify/bone_positioning.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/bone_positioning.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/bone_positioning.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Bone Positioning Guide

Section anchor. ^rst-0c5db8f865a09e51

## Face Bones

Section anchor. ^rst-ab1678108ec2f566

Start by identifying basic face landmarks to follow as guide for bones placement.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_face-landmarks.png).
> Figure option: :align: center
Basic Face Landmarks.

- Orange lines represent bones that should be placed in closed loops.
- Yellow lines represent bones whose position depends on surrounding bone loops.
- Red lines represent outer edge bones.
- Purple lines represent bridging bones used to cover deforming flesh.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_face-eyes-nose-landmarks.png).
> Figure option: :align: center
Eyes-Nose Landmarks.

The eyes-nose loop area is split in different parts identified by bone names. Follow the image to place the bones.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_face-eyes-nose-bones.png).
> Figure option: :align: center
Eyes-Nose Bone Positions.

**Tip: Brow Placement**
Keeping aligned the mid bones in "brow", "brow.b", "lid.t", "lid.b" and
cheek will give better results after rig generation.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_face-jaw-ear-bones.png).
> Figure option: :align: center
Jaw-Ear Bone Positions.

Also the jaw-ear area is split in different parts identified by bone names. Follow the image to place the bones.

**Tip: Jaw Placement**
Try to place "ear.L" bone covering the part of the ear attached to the mandible (lower jaw).
Do the same with temple bone trying to cover the part you don't want to move with the jaw,
this way you will also determine the jaw pivot position.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_face-lips-merge-point.png).
> Figure option: :align: center
Lips Merge Point.

**Warning**
While moving the face bones it is necessary to preserve merge points, i.e. whenever heads
or tails of two or more bones overlap at the same point, they should still do so after
repositioning. Tearing a merge point apart may result in multiple controls being created
instead of one, or even the generation of errors.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_face-stretcher-bones.png).
> Figure option: :align: center
Face Stretcher Bones.

After the main face bones are placed use the cheek bone to connect the eye-nose area to the jaw mouth area.
Then do the same with the brow area. This process will automatically define face muscles compression areas.

Position the eye bones in the eye pivot point facing right **toward** the face on the Y axis.
The length of the eye bones should correspond to the radius of the eye.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_face-eyes-pivot-position.png).
> Figure option: :align: center
Eyes Pivot Position.

**Tip: Eye Pivot**
If your eye has a spherical shape you can define its pivot by entering Edit Mode.
Select two opposite vertices on the center meridian -- or the opposite poles -- and
snapping the cursor to selection by pressing **Snap → Cursor To Selected**.
If your eye is a complete sphere and its location it's not applied, then you can just use its center of mass.

Finally position the teeth bones on your teeth geometry and the tongue bone chain as described in the figure.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_face-mouth-teeth-positions.png).
> Figure option: :align: center
Mouth and Teeth Positions.

**Tip: Tongue**
The tongue will work better if the bones are aligned at the symmetry line.

Before generating the rig ensure the face master bone is facing upward.

## Torso Bones

Section anchor. ^rst-31a239410db5e731

Start by identifying on your character basic torso zones to follow as guide for bones placement.

Head, chest and pelvis are rigid zones, so they require less bones.
Having a good edge loop placement around zone boundaries on your model
will help in having correct deformation after armature binding.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_torso-landmarks.png).
> Figure option: :align: center
Torso Landmarks.

Starting from the side view, place the main spine bones trying to use
one bone for the rigid areas and two for the flexible ones.
In addition to the main spine, the torso is provided with additional pelvis bones (to oppose the leg bending),
two breast controls and two shoulder bones.

Even if the pelvis bones will not appear in the final rig as controls, they will contribute to deformation.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_torso-bones.png).
> Figure option: :align: center
Torso Bones Positioning.

**Tip: Bone Placement**
Try to keep the spine as centered as possible inside the mesh bounding volume,
just apply a slight offset toward the back. In a similar way, consider the shoulder bones as general deformers;
placing it too forward -- where the collar bone should be -- could cause undesired deformations.

## Limbs Bones

Section anchor. ^rst-a547c26b5e5d66f7

While placing the arm bones try to start having a straight line that goes from
the shoulder to the hand in both front and top view. After this is done just add a slight bend to the elbow.
This can be easily done by going in the top view, entering armature Edit Mode and
sliding the bone junction between forearm and upper_arm slightly toward the world's Y axis.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_limbs-arm-bones.png).
> Figure option: :align: center
Arm Bones Positioning.

For the leg you can follow a similar process. Start by aligning the leg bones creating a straight line from
the hips to the ankle, then place the foot and the toe accordingly.
Remember to add a slight bend to the knee. This can be easily done by going in the side view,
entering armature Edit Mode and sliding the bone junction between thigh and shin slightly toward the world's Y axis.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_limbs-leg-bones.png).
> Figure option: :align: center
Leg Bones Positioning.

Finally align the heel bone by going in the front view and placing the head and tail to
fill the foot size from side to side. Then, in the side view,
align the bone at the point where the heel just touches the ground floor.

**Note**
From version 0.5 and above there is no more need of manual bone rolls alignment.
The generate function will take care of that for you by evaluating it from bend axis;
just insert a slight bend in your limb and it's done!
If you need more control on the orientation, follow the guidelines described in Advanced Usage.

## Fingers Bones

Section anchor. ^rst-feba209146dfd0c3

Start by placing, finger by finger, all the knuckles in place.

**Tip: Fingers Placement**
An easy and effective method to do this operation is to select on the mesh
the corresponding edge loop in Edit Mode and use the *Cursor to Selection* snap.
Then you can snap the bone to the corresponding loop using the *Selection to Cursor* snap.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_fingers-edge-loops.png).
> Figure option: :align: center
Knuckles Edge Loops and Cursor Snapping.

Finalize the positioning by taking care of bone rolls (the X axis is set as bend axis).

**Tip: Bone Roll**
Finger axis alignment can be easily be made consistent by selecting all the finger bones
and recalculating the bone rolls **Recalculate Roll → Global -Z Axis**.

Thumb may require more tweaking depending on your character's mesh topology,
usually **Recalculate Roll → Global +Y Axis** is a good starting point.

Once your bone rolls are consistent, try generating the rig and scaling the finger master controls.
This should cause the fingers to curl. If they are rotating on the wrong axis,
change the Bend Rotation Axis parameter on the first finger's parameters under Rigify Type.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_fingers-bend-axis.png).
> Figure option: :align: center
Fingers Bend Axis.

When the fingers are in place proceed placing the palm bones.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_bone-positioning_fingers-palm-alignment.png).
> Figure option: :align: center
Palm Alignment.

**Tip: Palm Placement**
Try to keep palm bones' heads at a little distance between each other.
This distance is required for Rigify to define the palm controls hierarchy.
Palm axis alignment can be easily done by selecting all the palm bones and
recalculating the bone rolls **Recalculate Roll → Global -Z Axis**.

**See also**
For more detailed information on bones and rolls refer to
the [Bone Structure](../../animation/armatures/bones/structure.md) and [armature-bone-roll](../../animation/armatures/bones/editing/bone_roll.md#^rst-1a891509be0775e3).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/bone_positioning.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/addons/rigify/bone_positioning.html)
