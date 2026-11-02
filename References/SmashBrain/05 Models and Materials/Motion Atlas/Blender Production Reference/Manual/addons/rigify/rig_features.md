---
title: "Generated Rig Features"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: addons/rigify/rig_features.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/rig_features.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/rig_features.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Generated Rig Features

Section anchor. ^rst-839e04838b452cf1

After human rig generation a new armature named `rig` will be added to your scene.
This is the character rig you have generated from the human meta-rig and will contain all the features.

## Common Features

Section anchor. ^rst-c3e274d6428408bc

Reference anchor: `rigify.rig_ui_template.RigBakeSettings`. ^rst-84226de5ed0af99d

Reference anchor: `rigify.rig_ui_template.RigUI`. ^rst-34fd99ed31945442

Reference anchor: `rigify.rig_ui_template.RigLayers`. ^rst-6d7c9cdd7468e137

### Rig UI Panels

Section anchor. ^rst-e84161ec2af5e303

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_rig-ui-panels.png).
> Figure option: :align: right
> Figure option: :width: 200px
The generated rig is accompanied by a script that implements a set of panels that appear in the Item
tab of the 3D view sidebar when a bone belonging to the generated rig is active.

#### Rig Bake Settings

Section anchor. ^rst-a552568f2e48d73d

This panel is displayed if the armature has an active [Action](../../animation/actions.md), and
is used by operators that apply an operation to multiple keyframes.

**Bake All Keyed Frames**
When enabled, the operator computes and keyframes its result on every frame that has a key for any of the
bones, as opposed to just relevant ones.
**Limit Frame Range**
When enabled, the operator is limited to a certain frame range.

**Start, End**
Specify the frame range to process.
**Get Frame Range**
Sets the baking frame range from the scene frame range.

#### Rig Main Properties

Section anchor. ^rst-07cf4b4deb565370

This panel shows properties and operators that are relevant to the selected bones.

#### Rig Layers

Section anchor. ^rst-909b7d1ddd2b2819

This panel contains buttons for toggling visibility of bone collections.

The layout and labels of the buttons are defined in the metarig
[Bone Collection UI](metarigs.md#^rst-4660989442174736) panel.

### Common Controls

Section anchor. ^rst-f4a208a3fc5573de

Rigify rigs are built from standardized components called sub-rigs, which are linked together in a parent-child
hierarchy. Although the precise behavior of each sub-rig is determined by its implementation, there are certain
conventions that are followed by many of them.

#### Root Bone

Section anchor. ^rst-a2bbf6446db485b1

Every Rigify rig has a bone called `root`, which serves as a parent for all bones of the rig.
It is assigned to a bone collection called `Root`. Unless the metarig has a custom bone
of that name, it is positioned at the origin of the rig object. Its widget looks like
a circle with four arrow shaped protrusions.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_arm-controls.png).
> Figure option: :align: right
> Figure option: :width: 200px
#### Limb Master

Section anchor. ^rst-0198a6fcc706100d

Many limb-like sub-rigs have a gear-shaped bone at their base.

This bone can in some cases be used to transform the whole sub-rig as a rigid unit, and is also used as a container
for its custom properties that are displayed in the *Rig Main Properties* panel. If you are looking in the Graph
editor for the animated values of the properties, this is most likely the bone to look at.

As an exception, if multiple controls of the sub-rig need their own copy of conceptually the same property,
it may be placed on those controls directly instead.

#### Tweak Controls

Section anchor. ^rst-812d209c29ec7de7

These controls look like blue spheres in the default color scheme, and are the final control layer above the
deformation bones themselves.

Tweaks are subordinate to the general IK or FK limb position but can be moved apart, twisted and scaled freely,
even reaching virtually impossible limb shapes.

**Rubber Tweak**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_rubber-tweak.png).
> Figure option: :align: right
> Figure option: :width: 200px
Some sub-rigs provide a slider in their *Rig Main Properties* when tweaks are selected, which controls
the smoothness of the Bendy Bone joint at that position. When zero, the joint deforms with a sharp bend,
while setting it to 1 makes the transition smooth for a more rubber hose cartoon like appearance.

#### Custom Pivots

Section anchor. ^rst-ead442ad516dea4d

Some bones that can be freely moved in space (like IK controls) can be optionally accompanied by a custom pivot
control. These controls usually look like a plain axes empty with the axis lines capped with squares or crosses,
like the one in the image above. The control can be freely moved to change the location of the pivot, and then
rotated or scaled to transform the target bone around the pivot.

#### IK and FK Switching

Section anchor. ^rst-c11353efdf30a5db

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_ik-fk-switch.png).
> Figure option: :align: right
> Figure option: :width: 200px
A number of rig types provides both IK and FK controls (red for IK and green for FK in the image above),
with an ability to switch and snap between them.

Switching is controlled by a slider in *Rig Main Properties*, usually blending between full IK at 0 and full FK at 1.

Snapping one type of controls to the shape of the other is done via buttons, which form a group of three
in their complete set:

- The main button will snap on the current frame, and auto-key the result if enabled.
- The *Action* button will bake the change on multiple keyframes, according to *Rig Bake Settings*.
- The *Clear* button will delete keyframes on the corresponding controls within the bake interval.

#### Parent Switching

Section anchor. ^rst-df3ada0b1515e782

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_parent-switch.png).
> Figure option: :align: right
> Figure option: :width: 200px
Some freely movable controls, e.g. usually the IK controls, can have a mechanism to switch their parent bone
between a set of choices, including the root bone, or none at all.

This mechanism is exposed in the *Rig Main Properties* panel through a row with three controls:

- A button that presents a dropdown menu, which allows switching the parent on the current frame while
preserving the bone position and orientation in the world space.
- A dropdown input field that directly exposes the switch property for keyframing and direct manipulation.
Changing the value can cause the bone position to jump.
- A button to apply the position preserving parent switch over the bake range of keyframes.

**Note**
When manually placing a Child Of constraint on the control bone, the built-in parent should be switched to none.

## Limbs

Section anchor. ^rst-9056ce1485303066

Limbs have a master bone and tweaks. Depending on the user defined meta-rig options,
multiple deform bone segments with tweaks will be created.

The IK control may have an optional custom pivot, as well as additional predefined pivots.

Rigify's limbs have the following controls in the Sidebar panel:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_limb-properties.png).
> Figure option: :align: right
> Figure option: :width: 200px
**FK Limb Follow **Slider****
When set to 1 the FK limb will not rotate with the torso and will retain is rotation
relative to the root bone instead.

**IK-FK **Slider****
Controls whether the limb follows IK or FK controls, blending between full IK at 0 and full FK at 1.

**IK<->FK Snapping **Buttons****
Snaps one type of controls to another.

**IK Stretch **Slider****
Blends between the limb stretching freely at 1, or having its maximum length constrained at 0.

**Toggle Pole **Switch****
When the toggle is Off, the IK limb will use the rotational pole vector (the arrow at the base of the limb).
Rotating/translating/scaling the arrow will control the IK limb base.

When the toggle is On, the classic pole vector will be displayed and used to orient the IK limb.
The arrow will continue to handle the scale and the location of the IK limb base.

Similar to *Parent Switching*, the row includes buttons to convert the current pose between types,
or bake the whole action.

**IK Parent **Switch****
Switches the effective parent of the main IK control.

**Pole Parent **Switch****
Switches the effective parent of the classic IK Pole control.

### Arms

Section anchor. ^rst-9d41aa31eeff76ea

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_hand-controls.png).
> Figure option: :align: right
> Figure option: :width: 200px
[Arms](rig_types/limbs.md#^rst-95e71dedfdaa0b6c) have the simplest control structure: the IK controls consist of the main IK
control, the optional custom pivot control, and the optional wrist control (the bent circle), which pivots around
the tail rather than the head of the hand bone.

There are no additional controls in the *Rig Main Properties* panel.

### Legs

Section anchor. ^rst-22bc5965efa39c42

[Legs](rig_types/limbs.md#^rst-890a76adfca799da) have a more complicated setup, which has:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_foot-controls.png).
> Figure option: :align: right
> Figure option: :width: 200px
**IK & FK Toe **Optional****
Two separate IK and FK controls for the toe (this is on by default in the bundled metarigs,
and is recommended for stable IK<->FK snapping).
**IK Heel**
A heel control which can be rotated to command forward or backward roll, sideways rock, or yaw of the heel.
**Toe Pivot **Optional****
An extra pivot control rotating around the base of the toe.
**Custom Pivot **Optional****
A custom pivot control.

The properties panel has two additional features:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_foot-properties.png).
> Figure option: :align: right
> Figure option: :width: 200px
**IK->FK Snap With Roll **Buttons****
Standard IK to FK snapping resets the transformations of all IK controls other than the main one. This is
not convenient to use in an animation that involves the use of the heel control, because roll and rock would
be folded into the transformation of the main control.

This alternative snapping operator tries to deduce the rotation of the heel control so as to keep the main
IK control parallel to the ground plane inferred from the *current* orientation of the IK control. The operator
has options to specify which rotational axes to use for the heel control rotation.

**Roll On Toe **Slider** **Optional****
If enabled in the sub-rig settings, this slider can be used to control whether the heel rotation (excluding
backward roll) is applied at the base or the tip of the toe.

## Fingers & Tentacles

Section anchor. ^rst-1f13c66c064aaef1

### Simple Tentacle

Section anchor. ^rst-d379e2a1e7ad0419

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_simple-controls.png).
The simplest type of rig for a finger or appendage in general is the
[simple tentacle](rig_types/limbs.md#^rst-895c1c527fbf78e1) sub-rig. It has only basic FK controls and tweaks,
with the only automation being the ability to copy certain axes of the local rotation of a FK control to the next one.

### Advanced Finger

Section anchor. ^rst-f22fcfb91ceb9a35

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_finger-controls.png).
For fingers specifically, Rigify has a dedicated [finger](rig_types/limbs.md#^rst-7c44723090b76d86) sub-rig type,
which provides:

**Master**
A master control (orange), which can be used to rotate the finger as a whole, as well as to bend it via Y scaling.
**FK Chain**
FK control chain (green) that can also operate as semi-tweaks through allowing translation.
**IK Control **Optional****
IK control for the tip (red).

**Note**
IK in this sub-rig is rudimentary and operates as an adjustment for FK. The intended way of use is to pose
the finger in FK, and then enable IK after using IK->FK snap if it is necessary to pin the tip of the finger
in place.

The properties panel has the following features:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_finger-properties.png).
> Figure option: :align: right
> Figure option: :width: 200px
**Finger IK **Slider** **Optional****
Slider controlling the influence of the IK.

**FK<->IK Snapping **Buttons** **Optional****
Snaps the IK control to the end of the finger, or adjusts the FK controls to the result of the IK correction.

**Curvature **Slider****
Has the same effect as *Rubber Tweak* on limbs, controlling the rubber hose cartoon effect.

### Spline Tentacle

Section anchor. ^rst-1a8620a1741faceb

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_spline-controls.png).
Spline Tentacle (Stretch To Fit, Manual Squash & Stretch)

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_spline-controls-tip.png).
Spline Tentacle (Direct Tip Control)

The [spline tentacle](rig_types/limbs.md#^rst-bcc0c2493d150f46) is an advanced rig for a flexible appendage (tentacle)
based on the [Spline IK](../../animation/constraints/tracking/spline_ik.md) constraint. The IK control bones manage
control points of a Bezier spline curve, which in turn is followed by the IK chain.

The tentacle can be generated in three major modes:

**Stretch To Fit**
In this simplest mode all bones of the sub-rig deform chain follow the curve and squash & stretch to match
its length.
**Manual Squash & Stretch**
This mode is almost the same, but the chain does not automatically scale to match the curve length.
Instead, it tries to cover as much as possible of the curve given its manually scaled length.
If the curve is too short, the chain will overhang it and straighten out, but this can result in jitter.
**Direct Tip Control**
This mode is more similar to the behavior of IK limbs: the final bone of the chain is directly controlled by
the tip IK control, while the other bones of the chain stretch and follow the curve to bridge the gap.

The tentacle sub-rig has the following control bones:

**Master**
The tentacle has the same gear master control as other limbs (seen as a line in the images).
**IK Start**
The IK control at the base of the tentacle, which can be used to control the base twist and sideways scale, and
is one of the potential switchable parents for other IK controls.

In the *Manual Squash & Stretch* mode it controls uniform scale of the tentacle in all directions.
**IK Start (Extra) **Optional****
Extra start controls, optional and hidden by default. Switchable parents default to the *IK Start* control.
The scale of the control may optionally affect the thickness of the chain via the radius of the curve point.
**IK Middle**
Controls for the middle of the curve. The switchable parents default to *Master*, but may be set to
*IK Start* or *IK End* controls.
The scale of the control may optionally affect the thickness of the chain via the radius of the curve point.
**IK End (Extra) **Optional****
Extra end controls, optional and hidden by default. Switchable parents default to the *IK End* control.
The scale of the control may optionally affect the thickness of the chain via the radius of the curve point.

The *Direct Tip Control* mode adds one more extra end control next to the middle ones that cannot be hidden.
**IK End**
Controls the last control point of the curve, and is one of the potential parents for the other chain controls.

In the *Direct Tip Control* mode also directly controls the last bone of the chain.
**IK End Twist **Optional****
This control is visually attached to the last bone of the chain, and must use Euler rotation.

  - *Stretch To Fit*: it controls the twist of the tip of the tentacle, interpolated to nothing at the base.
  - *Manual Squash & Stretch*: it also controls the scaling of the tip of the tentacle.
  - *Direct Tip Control*: the control does not exist.
**FK Chain **Optional****
If enabled, the rig has an alternative fully FK control chain.

The properties panel has the following features:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_spline-properties.png).
> Figure option: :align: right
> Figure option: :width: 200px
**Start/End Controls **Optional****
If extra controls exist, this property controls how many of them are visible and active.

When a control is disabled, it is snapped to a position extremely close to the corresponding end control point,
thus effectively neutralizing its effect. Thus, changing the setting during an animation can cause jumps.

The plus and minus buttons can help with maintaining a continuous transition in an animation by keyframing the
change in the property value with Constant interpolation, and also snapping and keyframing the control itself
to its 'hidden' position.

**End Twist Estimate **Optional****
In the *Direct Tip Control* mode the twist at the end of the tentacle is deduced from the free form orientation
of the tip control, rather than using a separate twist control with constrained Euler rotation. However, for
technical reasons, that can only give values within the 180 degrees range of neutral.

A long tentacle can accept more twist than 180 degrees, so a workaround is necessary. This property allows
specifying an approximate estimate of the twist value (effectively shifting the neutral position), and the
rig then applies the automatic correction within 180 degrees of this value.

**IK-FK, IK<->FK Snapping **Optional****
If the FK controls are enabled, these provide standard IK-FK switching and snapping.

However, unlike other limbs, for this rig automatic IK to FK snapping can only be approximate and requires
manual tuning. For this reason, buttons for baking the snapping over a range of keyframes are not provided.

**Parent Switch**
Switches the parent of the selected IK control.

## Spine, Head & Tail

Section anchor. ^rst-c69d12fb1809c3ee

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_spine-controls.png).
> Figure option: :align: right
> Figure option: :width: 200px
### Spine

Section anchor. ^rst-c6934ff3f7776a75

The [spine](rig_types/spines.md#^rst-dd41acb44f457597) sub-rig provides a cube shaped torso control with
switchable parent, and bent circle shaped hip and chest controls subordinate to it. For low level deformation
tweak controls are provided.

The torso control can optionally be accompanied with a custom pivot control. The rig can also optionally
provide a full set of FK controls that are subordinate to the normal simplified ones, but above tweaks.

The rig properties panel for the spine controls usually includes options for the head and/or tail as well.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_head-controls.png).
> Figure option: :align: right
> Figure option: :width: 200px
### Head

Section anchor. ^rst-e262b3ddac28b09d

The [head](rig_types/spines.md#^rst-89f55b026c8fe551) sub-rig attaches to the end of the spine, and provides
rotational controls for the head and neck, as well as tweaks for fine control of the neck.

If the neck is three or more bones long, an additional tweak-like translational
neck bend control is provided (the widget looks like a circle with arrows).

The properties panel contains the following options:

**Neck Follow **Slider****
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_head-properties.png).
> Figure option: :align: right
> Figure option: :width: 200px
This slider controls the rotations isolation for the neck bones.
The neck will follow the orientation of the Torso when set to 0, and the Chest when set to 1.

**Head Follow **Slider****
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_tail-controls.png).
> Figure option: :align: right
> Figure option: :width: 200px
This slider controls the rotations isolation for the head.
The head will follow the orientation of the Torso when set to 0, and the Chest when set to 1.

### Tail

Section anchor. ^rst-c88fcd40001984f1

The [tail](rig_types/spines.md#^rst-0ad6f9e2eb01b0fa) sub-rig attaches to the start of the spine, and provides
FK controls for the tail, as well as a master control that replicates its local rotation around certain axes
to all individual bones.

The properties panel contains the following options:

**Tail Follow **Slider****
This slider controls the rotations isolation for the tail.
The tail will follow the orientation of the Torso when set to 0, and the Hips when set to 1.

## Face

Section anchor. ^rst-5961d6b516238532

**Note**
This describes the new-style modular face produced by the Upgrade Face operator button.

### Basic Concepts

Section anchor. ^rst-1767e06e074a54e0

#### Skin Bone Chains

Section anchor. ^rst-1364cbeb64ae5d25

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_face-chains.png).
> Figure option: :align: right
> Figure option: :width: 300px
The foundation of the Rigify face is a network of Bendy Bone [chains](rig_types/skin.md#^rst-1f070a90594ac202) with
controls placed at every bone end. These controls affect all bones that meet at that specific point.

When the controls are merely translated, the B-Bone chains retain the normal automatic bezier handle behavior.
Local rotation and/or scaling of the controls are applied on top of that.

In case of [certain chains](rig_types/skin.md#^rst-103ea2c544bba9f4), the transformation of the end and/or middle
controls is interpolated to other controls located between them. In such cases the controls often have different
colors and/or shapes.

Additionally, certain controls have [arbitrary constraints](rig_types/skin.md#^rst-0fe1fd6ba7550212) that partially copy
transformation from nearby control points.

#### Specialized Controllers

Section anchor. ^rst-3a543a186dc86397

Certain areas of the face, like eyes or mouth, have additional specialized controllers that apply custom behavior
on top of the chains and their controllers within the relevant area.

### Eyes

Section anchor. ^rst-0fc17a382a44db09

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_eye-controls.png).
> Figure option: :align: right
> Figure option: :width: 300px
The [eyes](rig_types/face.md#^rst-69f9a5bb7d393349) have the following controls in addition to the eyelid chains:

**Master**
This large circular control can be used to transform the whole eye as one unit.
**Common Target**
This large control enveloping all individual eye targets has a switchable parent and can
be used to specify the point that the eyes should look at.
**Eye Target**
These small circle controls within the common target control specify the point targeted by each
individual eye. Their local scale can also be used to affect the iris or pupil of the eye,
depending on how it was weight painted.

The rig properties panel contains the following options:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_eye-properties.png).
> Figure option: :align: right
> Figure option: :width: 200px
**Eyelids Follow **Slider****
Controls how much the rotation of the eyeball affects the eyelids. Depending on the sub-rig generation
options, this slider can be split to separately control the horizontal and vertical directions.

**Eyelids Attached **Slider** **Optional****
If enabled in the sub-rig generation options, this slider can be used to disable the mechanism that
forces the eyelids to conform to the sphere of the eye.

**Parent **Parent Switch****
Selects the parent for the common target control.

### Mouth

Section anchor. ^rst-b82c7c44dac81edd

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_mouth-controls.png).
> Figure option: :align: right
> Figure option: :width: 300px
The [mouth](rig_types/face.md#^rst-2c6483da999f6d2f) has the following controls:

**Jaw Master**
Controls rotation of the jaw, directly affecting the main jaw deform bone, as well
as chains fully belonging to the jaw. Chains forming the lip loop(s) are adjusted to
open the mouth as the jaw rotates or moves.
**Mouth Master**
This control uniformly transforms the lips without moving the jaw.

The rig properties panel contains the following options:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_rigging_rigify_rig-features_mouth-properties.png).
> Figure option: :align: right
> Figure option: :width: 200px
**Mouth Lock **Slider****
This slider can be changed from 0 to 1 in order to suppress opening of the mouth
when the jaw rotates or moves.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/rig_features.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/addons/rigify/rig_features.html)
