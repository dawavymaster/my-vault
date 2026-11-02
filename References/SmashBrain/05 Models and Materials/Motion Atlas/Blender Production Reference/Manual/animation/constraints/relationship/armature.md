---
title: "Armature Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/relationship/armature.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/armature.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/armature.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Armature Constraint
Reference anchor: `bpy.types.ArmatureConstraint`. ^rst-94d49488730c55c9

# Armature Constraint

Section anchor. ^rst-0997cee3cc0cdcd6

The *Armature* constraint transforms an "owner" object or bone based on the
weighted pose transformations of one or more "target" bones. It's similar to the
[Armature Modifier](../../../modeling/modifiers/deform/armature.md), which performs this operation for
every vertex in a mesh.

Unlike the modifier, the constraint also uses bones whose
[Deform](../../armatures/bones/properties/deform.md) option is disabled.

**See also**
The [Child Of Constraint](child_of.md) is an alternative if
there's only one parent. Unlike with the *Armature* constraint, this parent
can also be an object.

## Options

Section anchor. ^rst-413baf9edf874905

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_relationship_armature_panel.png).
Armature constraint.

**Preserve Volume**
Prevents the owner from shrinking when the target bones rotate relative to each other.

**Use Envelopes**
Uses [Envelopes](../../armatures/bones/properties/deform.md#^rst-3fc9ff6d00e7412d) to weaken the influence of
target bones that are further away. For best results, set the *Weight*
of all bones to 1.0.

**Note**
Unlike the modifier, the constraint does not automatically detect nearby bones.
Every bone has to be added manually.

**Use Current Location **Bone constraint only****
By default, the constraint uses the rest location of the owner bone to
find nearby envelopes and [B-Bone](../../armatures/bones/properties/bendy_bones.md)
segments. This option uses the bone's current location instead (so including
the pose transformation and prior constraints).

Objects don't have a rest location, so for them, the constraint always uses
the current location.

**Add Target Bone**
Adds a new entry to the *Bones* list.

**Normalize Weights**
Normalizes the *Weights* in the *Bones* list so they add up to 1.0.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

### Bones

Section anchor. ^rst-da8741579fac389f

The list of target bones used to transform the owner.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The armature object containing the bone. Unlike the modifier, the constraint can use bones
from different armatures.

**Sub-Target**
The name of the bone.

Reference anchor: `bpy.ops.constraint.remove_target`. ^rst-5e641ce5864cf770

**[icon omitted: x] (Remove Target)**
Removes the entry from the list.

**Weight**
Weight associated with the bone. With the modifier, this weight would come from a vertex
group instead.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/armature.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/relationship/armature.html)
