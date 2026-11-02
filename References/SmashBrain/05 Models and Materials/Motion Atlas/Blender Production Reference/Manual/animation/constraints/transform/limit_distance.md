---
title: "Limit Distance Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/transform/limit_distance.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/limit_distance.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/limit_distance.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Limit Distance Constraint
Reference anchor: `bpy.types.LimitDistanceConstraint`. ^rst-6ad9d54d988d412f

# Limit Distance Constraint

Section anchor. ^rst-e72dfa4804384bc0

The *Limit Distance* constraint forces an object or bone to stay further from,
nearer to, or exactly at a given distance from a target. In other words,
the owner's location is constrained to be either outside, inside,
or on the surface of a sphere centered on the target.

**Important**
This constraint has no effect on [connected bones](../../armatures/bones/properties/relations.md#^rst-cb38f75c6df7d3c4)
as their position is determined by their parent bone.

## Options

Section anchor. ^rst-4d27da80ca83ab36

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_limit-distance_panel.png).
Limit Distance constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone to stay close to/keep away from.

**Distance**
The limit distance, i.e. the radius of the constraining sphere. It's calculated
automatically when selecting the first target.

**[icon omitted: x] (Reset Distance)**
Set the *Distance* to the current distance between owner and target.

**Clamp Region**
How to constrain the owner relative to the spherical boundary:

- :Inside: Keep the owner trapped within the sphere.
- :Outside: Prevent the owner from entering the sphere.
- :On Surface: Constrain the owner to the surface of the sphere.

**Affect Transform**
When the owner is manually moved around, restrict not just its
[visual](../introduction.md#^rst-9fa75e07651b9a89) position but also its
*Location* in the [Properties Editor](../../../editors/properties_editor.md)'s *Transform* panel.

**[Target/Owner](../interface/common.md#^rst-304cd489af2ea94f)**
The spaces for retrieving the position of the target and for applying the constrained result to the owner.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

**Tip**
Evaluating both owner and target in a [Custom Space](../interface/common.md#^rst-294b0ee156790d9f)
will automatically scale the *Distance* according to the scale of the space's object/bone.

## Example

Section anchor. ^rst-310d192402606c42

[External video (not downloaded or viewed)](https://video.blender.org/w/9e842440-3133-4550-be4f-8fe73d7dfee0)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/limit_distance.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/transform/limit_distance.html)
