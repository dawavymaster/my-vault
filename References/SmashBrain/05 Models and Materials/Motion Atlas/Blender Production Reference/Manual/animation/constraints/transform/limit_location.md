---
title: "Limit Location Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/transform/limit_location.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/limit_location.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/limit_location.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Limit Location Constraint
Reference anchor: `bpy.types.LimitLocationConstraint`. ^rst-306f9b96bbeafb75

# Limit Location Constraint

Section anchor. ^rst-a56363ae59b5f56b

The *Limit Location* constraint forces an object or bone to stay above a coordinate,
below a coordinate, or between two coordinates along one or more axes.

Like other constraints, *Limit Location* only looks at the [origin](../../../scene_layout/object/origin.md)
for objects; their geometry is not taken into account. This means that, if a cube's origin
is at its center and a *Limit Location* constraint is added for the coordinates of a
floor plane, the cube will still be able to sink halfway into the plane.

**Important**
This constraint has no effect on [connected bones](../../armatures/bones/properties/relations.md#^rst-cb38f75c6df7d3c4)
as their position is determined by their parent bone.

**See also**
[Floor Constraint](../relationship/floor.md)
## Options

Section anchor. ^rst-a9237cc17d1cd679

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_limit-location_panel.png).
Limit Location constraint.

**Minimum/Maximum X, Y, Z**
The number fields determine the boundaries for each axis.
The checkboxes determine whether each boundary applies.

**Note**
If a *Minimum* is higher than the corresponding *Maximum*,
the constraint uses the *Maximum* for both.

**Affect Transform**
When the owner is manually moved around, restrict not just its
[visual](../introduction.md#^rst-9fa75e07651b9a89) position but also its
*Location* in the [Properties Editor](../../../editors/properties_editor.md)'s *Transform* panel.

**[Owner](../interface/common.md#^rst-304cd489af2ea94f)**
The space for determining and limiting the position of the owner.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-b201954b720b4853

[External video (not downloaded or viewed)](https://video.blender.org/w/3a78daa9-3786-4510-98ae-f0045f692f5b)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/limit_location.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/transform/limit_location.html)
