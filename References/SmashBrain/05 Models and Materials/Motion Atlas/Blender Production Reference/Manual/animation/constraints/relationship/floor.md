---
title: "Floor Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/relationship/floor.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/floor.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/floor.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Floor Constraint
Reference anchor: `bpy.types.FloorConstraint`. ^rst-0b0f87548513b0bb

# Floor Constraint

Section anchor. ^rst-11114e85d924d798

The *Floor* constraint sets up a flat and infinitely large floor (or wall, or ceiling)
which the constrained object or bone cannot pass through.

Like other constraints, the *Floor* constraint only looks at the
[origin](../../../scene_layout/object/origin.md) for objects; their geometry is not taken into account.
This means that, if a cube's origin is at its center and a *Floor* constraint is added targeting a
floor plane, the cube will still be able to sink halfway into the plane.
The *Offset* can be used to mitigate this.

**See also**
[Limit Location Constraint](../transform/limit_location.md)
## Options

Section anchor. ^rst-f32aef9289545e41

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_relationship_floor_panel.png).
Floor constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone that defines the location, and optionally the rotation, of the floor.

**Offset**
Moves the virtual floor "up" or "down" by a certain distance. This makes it possible to,
say, make foot bones stay a certain distance above the floor geometry to leave room for
the actual feet.

**Min/Max**
The axis that's perpendicular to the floor and points towards its "walkable" area.
Setting this to Z creates a floor; X or Y creates a wall; and -Z creates a ceiling.

By default, these axes correspond to the global axes.

**Use Rotation**
Use the *Target*'s local axes for *Min/Max* instead of the global axes.

**[Target/Owner](../interface/common.md#^rst-304cd489af2ea94f)**
The spaces for evaluating and limiting the coordinates of the target and owner.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-b201954b720b4853

[External video (not downloaded or viewed)](https://video.blender.org/w/03319687-56a4-460c-8b82-42b80e5b7980)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/floor.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/relationship/floor.html)
