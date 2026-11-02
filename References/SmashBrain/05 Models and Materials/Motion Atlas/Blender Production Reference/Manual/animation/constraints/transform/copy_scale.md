---
title: "Copy Scale Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/transform/copy_scale.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/copy_scale.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/copy_scale.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Copy Scale Constraint
Reference anchor: `bpy.types.CopyScaleConstraint`. ^rst-1b7e9d603972bb48

# Copy Scale Constraint

Section anchor. ^rst-dbbacfaad0996196

The *Copy Scale* constraint forces an object or bone to match the scale of a target.

## Options

Section anchor. ^rst-aae30a6bdce6daef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_copy-scale_panel.png).
Copy Scale constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone whose scale to copy.

**Axis**
The axes for which to copy scale factors.

**Power**
Raises the target's scales to the specified power. This is done before applying
the *Offset*.

**Make Uniform**
Instead of applying the scale for each individual axis, apply a uniform scale
to all axes that achieves the same overall change in volume.

**Offset**
When enabled, the target's current scale (from all its constraints) is not
copied over, but multiplied with the owner's original scale
(from its preceding constraints).

**Additive**
When *Offset* is enabled, don't use multiplication, but add the owner's scales minus 1.
This option is kept for backwards compatibility, but generally makes no sense and should not be used.

**[Target/Owner](../interface/common.md#^rst-304cd489af2ea94f)**
The spaces for retrieving the scales from the target and for applying them to the owner.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

**Tip**
Depending on the settings, *Power* can be used instead of *Influence* to get a better-looking result.

**Tip**
To copy the scale from one axis of the target to all axes of the owner,
disable the other axes, enable *Make Uniform*, and set *Power* to 3.

## Example

Section anchor. ^rst-98a96c380463da5f

[External video (not downloaded or viewed)](https://video.blender.org/w/2d3eab8a-cc80-4d90-a3f1-419e2aa063f3)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/copy_scale.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/transform/copy_scale.html)
