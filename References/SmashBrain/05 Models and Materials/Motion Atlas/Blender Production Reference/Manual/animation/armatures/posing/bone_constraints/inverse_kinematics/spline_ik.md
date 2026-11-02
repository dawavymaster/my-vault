---
title: "Spline IK"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/posing/bone_constraints/inverse_kinematics/spline_ik.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/bone_constraints/inverse_kinematics/spline_ik.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/bone_constraints/inverse_kinematics/spline_ik.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

# Spline IK

Section anchor. ^rst-c44b4a3e362eb5f2

Spline IK is a constraint which aligns a chain of bones along a curve. By leveraging the ease
and flexibility of achieving aesthetically pleasing shapes offered by curves and
the predictability and well-integrated control offered by bones,
Spline IK is an invaluable tool in the riggers' toolbox.
It is particularly well suited for rigging flexible body parts such as tails, tentacles,
and spines, as well as inorganic items such as ropes.

Full description of the settings for the spline IK can be found on
the [Spline IK](../../../../constraints/tracking/spline_ik.md) page.

## Basic Setup

Section anchor. ^rst-75330ab79ba0bfe3

The Spline IK Constraint is not strictly an *Inverse Kinematics* method (i.e. IK Constraint),
but rather a *Forward Kinematics* method (i.e. normal bone posing). However,
it still shares some characteristics of the IK Constraint,
such as operating on multiple bones, not being usable for Objects,
and being evaluated after all other constraints have been evaluated. It should be noted that
if a Standard IK chain and a Spline IK chain both affect a bone at the same time the Standard
IK chain takes priority. Such setups are best avoided though,
since the results may be difficult to control.

To setup Spline IK,
it is necessary to have a chain of connected bones and a curve to constrain these bones to:

1. With the last bone in the chain selected,
    add a [Spline IK](../../../../constraints/tracking/spline_ik.md)
    Constraint from the Bone Constraints tab in the Properties.
1. Set the *Chain Length* setting to the number of bones in the chain
    (starting from and including the selected bone) that should be influenced by the curve.
1. Finally, set the *Target* field to the curve that should control the curve.

Congratulations, the bone chain is now controlled by the curve.

## Settings and Controls

Section anchor. ^rst-556681080637087d

For the precise list of options, see [Spline IK](../../../../constraints/tracking/spline_ik.md) constraint.
This section is intended to introduce the workflow.

### Roll Control

Section anchor. ^rst-5b09fbd3edc06ce7

To control the [Roll](../../../../../glossary/index.md#^rst-27f726fe3180e0a8) of the Spline IK chain,
the standard methods of rotating the bones in the chain along their local Y axes still apply.
For example, start at the farthest bone and simply rotate the bones in the chain around their
local Y axes to adjust the roll of the chain from that point onward.

Applying Copy Rotation constraints on the bones also works.

**Note**
There are a couple of limitations to consider:

- Bones do not inherit a curve's [tilt](../../../../../modeling/curves/editing/control_points.md#^rst-f594509315f9bd02) value to control their roll.

- There is no way of automatically creating a twisting effect
where a dampened rotation is inherited up the chain.
Consider using [Bendy Bones](../../../bones/properties/bendy_bones.md) instead.

### Offset Controls

Section anchor. ^rst-6ec57964b8eab000

The entire bone chain can be made to follow the shape of the curve while still being able to
be placed at an arbitrary point in 3D space when the *Chain Offset* option is enabled.
By default, this option is not enabled,
and the bones will be made to follow the curve in its untransformed position.

### Length Control

Section anchor. ^rst-b765786953ae40a0

The *Y Scale Mode* setting can be used to choose the way bones are scaled length-wise.
The available options allow stretching the bone chain to fit the curve, using the pre-IK
scaling, or doing neither. In addition, the scale of the curve Object affects the result.

### Thickness Controls

Section anchor. ^rst-f1a4ab5876c15423

The thickness of the bones in the chain is controlled using the constraint's *XZ Scale Mode* setting.
This setting determines the method used for determining the scaling on
the X and Z axes of each bone in the chain.

The available modes are:

**None**
This option keeps the X and Z scaling factors as 1.0.
**Volume Preserve**
The X and Z scaling factors are taken as the inverse of the Y scaling factor (length of the bone),
maintaining the 'volume' of the bone.
**Bone Original**
This options just uses the X and Z scaling factors the bone would have after being evaluated in the standard way.

In addition to these modes, there is an option, *Use Curve Radius*.
When this option is enabled, the average radius of the radii of the points on the curve where
the joints of each bone are placed, are used to derive X and Z scaling factors.
This allows the scaling effects, determined using the modes above,
to be tweaked as necessary for artistic control.

## Tips for Nice Setups

Section anchor. ^rst-1ff7f17472739cd2

- For optimal deformations, it is recommended that the bones are roughly the same length,
and that they are not too long, to facilitate a better fit to the curve.
Also, bones should ideally be created in a way that follows the shape of the curve in its 'rest pose' shape,
to minimize the problems in areas where the curve has sharp bends
which may be especially noticeable when stretching is disabled.
- For control of the curve, it is recommended that hooks (in particular, Bone Hooks)
are used to control the control points of the curve, with one hook per control point.
In general, only a few control points should be needed for the curve
(e.g. one for every 3-5 bones offers decent control).
- The type of curve used does not really matter,
as long as a path can be extracted from it that could also be used by the Follow Path Constraint.
This really depends on the level of control required from the hooks.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/bone_constraints/inverse_kinematics/spline_ik.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/posing/bone_constraints/inverse_kinematics/spline_ik.html)
