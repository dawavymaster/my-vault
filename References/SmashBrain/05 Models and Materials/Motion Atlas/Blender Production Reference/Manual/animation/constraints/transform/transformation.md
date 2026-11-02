---
title: "Transformation Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/transform/transformation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/transformation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/transformation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Transformation Constraint
Reference anchor: `bpy.types.TransformConstraint`. ^rst-7f4fdc388883c8e1

# Transformation Constraint

Section anchor. ^rst-ced0b211d5a6c79e

This constraint is more complex and versatile than the other "transform" constraints.
It lets you set the location, rotation or scale of an object/bone based on the
location, rotation or scale of another, mixing and matching axes as you see fit.
An example could be to set a gear's X rotation based on the Y coordinate of
a rail next to it.

The constraint works with input and output value ranges, one for each axis.
It first clamps the input value to the *Map From* range, then offsets and scales it
to the corresponding *Map To* range. This lets you, say, map a Y coordinate
in the range (-3m, 3m) to an X rotation in the range (0, 180°).

## Options

Section anchor. ^rst-44d340da7e05782a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_transformation_panel.png).
Transformation constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone to retrieve the transformation from.

**Extrapolate**
By default, the input and output values are clamped to the *Min/Max* values.
When you enable *Extrapolate*, they're allowed to go beyond these limits.
This is illustrated with the graphs below, where the X axis represents the input
(*Map From* set to *Min* = 1 and *Max* = 4) and the Y axis represents the output
(*Map To* set to *Min* = 1 and *Max* = 2).

Reference anchor: `fig-constraints-transformation-extrapolate`. ^rst-1ade6c5d797383b9

**Table: The Extrapolate option. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_transformation_extrapolate-1.png).
Extrapolate disabled: the output values are limited to the Map To range.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_transformation_extrapolate-2.png).
Extrapolate enabled: the output values can extend beyond the limits.

**[Target/Owner](../interface/common.md#^rst-304cd489af2ea94f)**
The spaces for retrieving the transformation from the target and for applying it to the owner.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

### Map From

Section anchor. ^rst-31592de5691e102f

The transformation to read from the *Target*.

**Location, Rotation, Scale**
The type of transformation to read.

**Mode **Rotation****
The type of rotation to use, including different [Euler](../../../glossary/index.md#^rst-494d7d2b51944dab) orders,
[Quaternion](../../../glossary/index.md#^rst-84e3bf87d14aad72), and other [Rotation Channel Modes](../../drivers/drivers_panel.md#^rst-1e34e9b63ac1928c).
Defaults to using the [Euler](../../../glossary/index.md#^rst-494d7d2b51944dab) order of the constraint owner.

In the *Quaternion* mode, the channels are converted to weighted angles in the same way as
the swing angles of the [Swing and X/Y/Z Twist](../../drivers/drivers_panel.md#^rst-1e34e9b63ac1928c) modes.

**X/Y/Z Min, Max**
The input value range for each axis.

### Map To

Section anchor. ^rst-a94341b493fe5084

The transformation to apply to the owner.

**Location, Rotation, Scale**
The type of transformation to apply.

**Order **Rotation****
Which [Euler](../../../glossary/index.md#^rst-494d7d2b51944dab) order to use. Defaults to the order of the constraint owner.

**X/Y/Z Source Axis**
For each of the three output axes, lets you choose the input axis that it should take
its value from. You can select the same input axis multiple times.

**Min, Max**
The output value range for each axis.

**Mix**
Specifies how the result of the constraint is combined with the existing transformation.
The set of available choices varies based on the type of transformation.

**Replace**
The result of the constraint replaces the existing transformation.
**Multiply **Scale****
The new values are multiplied with the existing axis values.
**Add **Location** **Rotation****
The new values are added to the existing axis values.
**Before Original **Rotation****
The new rotation is added before the existing rotation, as if it were applied to
a parent of the constraint owner.
**After Original **Rotation****
The new rotation is added after the existing rotation, as if it were applied to
a child of the constraint owner.

**Note**
- For historical reasons, the *Mix* mode defaults to *Add* for location and rotation,
and *Replace* for scale.
- When using the rotation of the target as input,
whatever the real values are, the constraint will always "take them back" into the (-180 to 180) range.
E.g. if the target has a rotation of 420 degrees around its X axis,
the values used as *X* input by the constraint will be:

$((420 + 180) modulo 360) - 180 = 60 - 180 = -120$

As such, this constraint is not really suited for transforming an object based on a gear's rotation.
Rotating a gear based on an object's transformation works fine, however.
- Similarly, when using the scale transform properties of the target as input,
whatever the real values are, the constraint will always take their absolute values (i.e. invert negative ones).
- When a *Min* value is higher than its corresponding *Max* one,
both are considered equal to the *Max* one. This means you cannot create "reversed" mappings.

## Example

Section anchor. ^rst-792e4a2de5197205

In the following example, we add a constraint to a gear that sets its X rotation based on the
Y position of a rail:

- Target: Rail object

- Map From: Location

- Y Min: -3m
- Y Max: 3m

- Map To: Rotation

- X Source Axis: Y
- X Min: 0°
- X Max: 180°

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_example_before.png).
Before moving the rail.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_example_after.png).
After moving the rail.

By default, the gear will stop rotating if the rail goes outside the (-3m, 3m) range.
You can enable *Extrapolate* to change this.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/transformation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/transform/transformation.html)
