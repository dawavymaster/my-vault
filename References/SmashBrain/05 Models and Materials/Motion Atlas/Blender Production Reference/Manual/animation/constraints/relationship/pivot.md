---
title: "Pivot Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/relationship/pivot.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/pivot.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/pivot.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Pivot Constraint
Reference anchor: `bpy.types.PivotConstraint`. ^rst-43e1f8ca49b0c0be

# Pivot Constraint

Section anchor. ^rst-19cee91128335674

The *Pivot* constraint makes an object or bone rotate around a point other than
its [origin](../../../scene_layout/object/origin.md). This can be a point that's relative
to the same or another object/bone, or a point that's fixed in space.

## Options

Section anchor. ^rst-55abe5d995302860

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_relationship_pivot_panel.png).
Pivot constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone to use as the pivot point. Can be left empty,
in which case the pivot point is either relative to the constraint owner itself
or not relative to anything (fixed in space).

**Use Relative Offset **No Target set****
Whether the *Pivot Point* coordinates are relative to the constraint owner
or absolute in the world. If a *Target* is set, the coordinates are always relative.

**Pivot Point X, Y, Z**
The coordinates of the pivot point.

**Rotation Range**
Euler axis and direction for which the constraint should be active.

**:Always:**
Apply pivoting for every possible owner rotation.
**:-X/-Y/-Z Rotation:**
Only apply pivoting if the owner's X/Y/Z rotation is negative or zero.
**:X/Y/Z Rotation:**
Only apply pivoting if the owner's X/Y/Z rotation is positive or zero.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-af179b7d4b787d09

[External video (not downloaded or viewed)](https://video.blender.org/w/1505f963-e5b7-4c31-96e8-d33ff09db532)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/pivot.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/relationship/pivot.html)
