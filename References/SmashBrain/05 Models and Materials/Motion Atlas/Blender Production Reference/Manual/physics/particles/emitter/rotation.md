---
title: "Rotation"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/emitter/rotation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/rotation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/rotation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Rotation

Section anchor. ^rst-d5c7cd0836341602

**UI reference**
:Panel:     **Particle System → Rotation**
These parameters specify how the individual particles are rotated at the start of,
and during, their lifetime. You can visualize their orientation by setting *Display As*
to *Axis* in the [Viewport Display](display.md) panel.

**Orientation Axis**
Aligns the X axis of new particles to:

**None**
The global X axis.
**Normal**
The emitter's surface normal.
**Normal-Tangent**
The emitter's surface normal, additionally aligning the particle's Y axis to the positive V
direction in the emitter's active UV map. This makes it possible to deform the emitter
while keeping particle rotation consistent.
**Velocity / Hair**
The particle's initial velocity vector/hair growth direction.
**Global X, Y, Z**
One of the global axes.
**Object X, Y, Z**
One of the emitter's local axes.
**Randomize**
How much to randomize the particle's initial rotation (along all axes).
**Phase**
Initial rotation around the particle's X axis, going from -1 (-180°) to 1 (180°).
**Randomize Phase**
Maximum random rotation to add to the *Phase*, going from 0 (0°) to 2 (360°).
**Dynamic**
Whether the particles' rotation can change over time.

## Angular Velocity

Section anchor. ^rst-9f783c8c77563ed8

**UI reference**
:Panel:     **Particle System → Rotation → Angular Velocity**
Lets you configure if and how particles should spin over time.
*Dynamic* needs to be enabled for this to work.

**Axis**
The axis to spin around. If this is set to *Velocity*, *Horizontal*, or *Vertical*,
particles will additionally spin to keep the same orientation relative to their
direction of movement, even if *Amount* is zero.

**None**
Spinning is disabled.
**Velocity**
Spin around the particle's velocity vector.
**Horizontal**
Spin around the axis that's horizontal (lying in the global XY plane)
and perpendicular to the particle's velocity. Particles moving along the
global Z axis won't spin because no unique rotation axis exists in this case.
**Vertical**
Spin around the axis that's perpendicular to both the particle's velocity
and the above *Horizontal* axis. Particles moving along the global Z axis
won't spin.
**Global X, Y, Z**
Spin around the chosen global axis.
**Random**
Spin around a random axis.

**Hint**
If you use a [Curve Guide](../../forces/force_fields/types/curve_guide.md) and want the
particles to always point in the direction of the curve, you should set the
*Orientation Axis* to *Velocity / Hair*, enable *Dynamic*, and set the
*Angular Velocity Axis* to *Velocity*.

(For a regular object, you'd normally use the *Follow Curve* option of a
[Follow Path Constraint](../../../animation/constraints/relationship/follow_path.md) or the legacy
[Follow](../../../modeling/curves/properties/path_animation.md#^rst-acfe40f619a80bdf) option of the curve itself,
but these don't work for particles.)

**Amount**
How fast to spin around the *Axis*.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/rotation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/emitter/rotation.html)
