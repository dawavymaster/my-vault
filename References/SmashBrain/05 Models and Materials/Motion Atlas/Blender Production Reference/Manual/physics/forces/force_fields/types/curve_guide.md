---
title: "Curve Guide"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/forces/force_fields/types/curve_guide.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/forces/force_fields/types/curve_guide.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/forces/force_fields/types/curve_guide.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Force Fields; Curve Guide
# Curve Guide

Section anchor. ^rst-6ac53b9a6babe8bf

**UI reference**
:Panel:     **Physics → Force Fields**
:Type:      Curve Guide
The *Curve Guide* is used to force particles to follow a certain
path defined by a [Curve Object](../../../../modeling/curves/index.md).
A typical scenario would be to move a red blood cell inside a vein,
or to animate the particle flow in a motor.
You can also use *Curve Guide* to shape certain hair strands.

**Note**
You can also use the [Particle Edit Mode](../../../particles/mode.md) to define a path.

Since you can animate curves as a soft body or any other usual way,
you may build very complex animations while keeping great control and keeping the simulation time to a minimum.

To make particles point in the direction of the curve, you need to set their *Orientation Axis*
to *Velocity / Hair*, enable *Dynamic*, and set their *Angular Velocity Axis* to *Velocity*,
all in the [Rotation](../../../particles/emitter/rotation.md) settings of the particle system.
The [Follow Path Constraint](../../../../animation/constraints/relationship/follow_path.md) and the curve's legacy
[Follow](../../../../modeling/curves/properties/path_animation.md#^rst-acfe40f619a80bdf) option won't work for this.

A *Curve Guide* force affects all particles on the same layer, independently from their distance to the curve.
If you have several guides in a layer,
their fields add up to each other (the way you may have learned it in your physics course).
But you can limit their influence radius by changing the *Minimum Distance* (see below).

A particle follows a *Curve Guide* during its lifetime,
the velocity depends on its lifetime and the length of the path.

**Note**
The Curve Guide does not affect [soft bodies](../../../soft_body/index.md).

## Options

Section anchor. ^rst-ce7261f11ee54335

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_forces_force-fields_types_curve-guide_panel.png).
UI for a Curve Guide force field.

Reference anchor: `bpy.types.FieldSettings.guide_free`. ^rst-396c32b78b55a59c

**Free**
Fraction of particle life time, that is not used for the curve.

**Falloff Power**
This setting governs the strength of the guide between *Min Distance* and *Max Distance*.
A falloff of 1 means a linear progression.

Reference anchor: `bpy.types.FieldSettings.use_guide_path_add`. ^rst-d24a12bc256b5e0b

**Additive**
If you use *Additive*, the speed of the particles is also evaluated depending on the falloff.

Reference anchor: `bpy.types.FieldSettings.use_guide_path_weight`. ^rst-d320f3e79a6736bd

**Weights**
Use Curve weights to influence the particle influence along the curve.

Reference anchor: `bpy.types.FieldSettings.guide_clump_amount`. ^rst-afb5dbbb298024f9

**Clumping Amount**
The particles come together at the end of the curve (1) or they drift apart (-1).

Reference anchor: `bpy.types.FieldSettings.guide_clump_shape`. ^rst-aef7516cd1cd3c86

**Shape**
Defines the form in which the particles come together.
+0.99: the particles meet at the end of the curve.
0: linear progression along the curve. -0.99: the particles meet at the beginning of the curve.

Reference anchor: `bpy.types.FieldSettings.guide_minimum`. ^rst-72250a2d21b23cb8

**Min Distance**
The distance from the curve, up to where the force field is effective with full strength.
If you have a falloff of 0, this parameter will have no effect,
because the field is effective with full strength up to *Max Distance* (or the infinity).
*Min Distance* is shown with a circle at the endpoints of the curve in the 3D Viewport.

**Max Distance**
The maximum influence radius. Shown by an additional circle around the curve object.

### Kink

Section anchor. ^rst-7ff291a273e6faac

**Warning**
This feature is broken in the current version, see Bug Report #46776.

Reference anchor: `bpy.types.FieldSettings.guide_kink_type`. ^rst-85e9bd3dddd92bc6

**Type**
Changes the shape that the particles can take.

:None:

**Todo: Add this information.**
:Braid:

**Todo: Add this information.**
- :Curl: The radius of the influence depends on the distance of the curve to the emitter.
- :Radial: A three-dimensional, standing wave.
- :Roll: A one-dimensional, standing wave.
:Rotation:

**Todo: Add this information.**
- :Wave: A two-dimensional, standing wave.

It is not so easy to describe the resulting shapes, so have a look at the example below.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_forces_force-fields_types_curve-guide_kink.jpg).
> Figure option: :width: 400px
Kink options of a curve guide. From left to right: Radial, Wave, Braid, Roll.
[Animation ](https://vimeo.com/1866538).

Reference anchor: `bpy.types.FieldSettings.guide_kink_axis`. ^rst-bb7a3e3561056455

**Axis**
Which axis to use for the offset.

Reference anchor: `bpy.types.FieldSettings.guide_kink_frequency`. ^rst-3286a8bb31d82b09

**Frequency**
The frequency of the offset.

Reference anchor: `bpy.types.FieldSettings.guide_kink_shape`. ^rst-a3af6186eb262c89

**Shape**
Adjust the offset to the beginning/end.

Reference anchor: `bpy.types.FieldSettings.guide_kink_amplitude`. ^rst-877bf31189a6e405

**Amplitude**
The Amplitude of the offset.

## Examples

Section anchor. ^rst-68790f2ca8f0787c

[External video (not downloaded or viewed)](https://video.blender.org/w/9d3c912f-041d-480a-a357-c906042aa0eb)
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_forces_force-fields_types_curve-guide_example.png).
> Figure option: :align: center
> Figure option: :width: 560px
Curve Guide force field.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/forces/force_fields/types/curve_guide.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/forces/force_fields/types/curve_guide.html)
