---
title: "Common"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/interface/common.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/interface/common.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/interface/common.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Common

Section anchor. ^rst-53fb7431c3d0c67d

Reference anchor: `rigging-constraints-interface-common-target`. ^rst-656bd2cb12df401d

## Target

Section anchor. ^rst-5b88b513674e697d

The *Target* is the object which the constraint should refer to.
For example, the [Copy Location Constraint](../transform/copy_location.md) copies the location of the
target object to the constrained object.

Initially, the *Target* is empty and the constraint's icon is red, indicating it's inactive:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_interface_common_target.png).
Once a target is selected, the icon will turn gray and the constraint will start working.

By default, the constraint uses the location of the target's [Origin](../../../glossary/index.md#^rst-66082f6ece3280b6),
but if the target is a [Mesh](../../../glossary/index.md#^rst-b9903d1e2147ce02) or [Lattice](../../../glossary/index.md#^rst-8397fcb30d8d3bf7), it's possible to change this by
selecting a [Vertex Group](../../../glossary/index.md#^rst-59d86f3d99f14e54). The constraint will then use the weighted average of
the target's vertex positions.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_interface_common_target-vertex-group.png).
Alternatively, if the target is an [Armature](../../../glossary/index.md#^rst-39e06164987ccc18), it's possible to select a [Bone](../../../glossary/index.md#^rst-736466c83ee47015)
and choose an interpolated position between its [Head](../../../glossary/index.md#^rst-482faec66df856e3) and [Tail](../../../glossary/index.md#^rst-dbe797b65eed8806).
The [icon omitted: ipo_bezier] button enables following the curved shape of
[Bendy Bones](../../armatures/bones/properties/bendy_bones.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_interface_common_target-bone.png).
Reference anchor: `rigging-constraints-interface-common-space`. ^rst-304cd489af2ea94f

Reference anchor: `bpy.types.constraint.owner_space`. ^rst-7d836af9a281826b

Reference anchor: `bpy.types.constraint.target_space`. ^rst-f69aa7eeda4459a9

## Space

Section anchor. ^rst-3aa5c55f800fe38d

The *Target Space* is the reference frame for retrieving the location coordinates,
rotation angles, and scale factors of the *Target*. The *Owner Space* is the
reference frame for applying those numbers to the object or bone that owns the constraint.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_interface_common_space.png).
Using *World Space* for both *Target* and *Owner* places the constrained object
at the same location as the target regardless of their parents.

Reference anchor: `rigging-constraints-interface-common-space-types`. ^rst-294b0ee156790d9f

### Space Types

Section anchor. ^rst-ddb5adeafe7eb5aa

**World Space**
Use the transformation relative to the world axes.

**Custom Space**
Use the transformation relative to an arbitrary object or bone.

**Pose Space **Bones Only****
Use the transformation relative to the armature object.

**Local Space**
For an object, use the transformation relative to its parent.

For a bone, use the transformation relative to its rest state, after that rest state was
transformed by the bone's ancestors. (If the bone has no other constraints, this is its
transformation as shown in the [Properties Editor](../../../editors/properties_editor.md) while in Pose Mode.)

**Warning**
For objects without a parent, *Local Space* has a special meaning that's kept for backwards
compatibility. This behavior may be removed in the future and shouldn't be relied on;
use *World Space* instead.

**Local with Parent **Bones Only****
Use the transformation relative to the bone's rest state. Unlike *Local Space*, this includes
the rotation and location difference caused by rotating any ancestor bone.

**Local Space (Owner Orientation) **Bone Targets Only****
This space is intended to be used with the *Owner* set to *Local Space*. It retrieves the *Local Space*
of the Target bone, adjusted to work with the rest orientation of the Owner bone. The result is that,
if the parent bones of both the Target and the Owner are in their rest pose, the Owner will
undergo the same transformation as the Target *in armature space*. The following image
demonstrates this:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_interface_common_space_local-owner-orientation.png).
  - The left hand armature contains the Target bone which we rotate manually.
  - The middle armature has a constraint that copies the *Local Space* rotation of the Target bone.
If the Target bone is rotated around its Y axis, this Owner bone rotates by the same amount around
*its own* Y axis.
  - The right hand armature has a constraint that copies the *Local Space (Owner Orientation)* rotation
of the Target bone. If the Target bone is rotated around its Y axis, the Owner bone rotates around
*that same* axis in armature space. Initially this is the same as using *Pose Space* or even
*World Space*, but if the parent bones are rotated as well, the result will be different.

Reference anchor: `bpy.types.constraint.influence`. ^rst-e330c41721f9e171

## Influence

Section anchor. ^rst-083f4651dd9cddf9

The *Influence* is a strength multiplier for the constraint.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_interface_common_influence.png).
By default, it's 1, meaning that (for example) a *Copy Location* constraint fully overrides
the object's original location.

Setting it to 0 is the same as disabling or even deleting the constraint.

Setting it between 0 and 1 will give an interpolated result. For example, a value of 0.5 would
place the object halfway between its previous location and the location of the *Target*.

The *Influence* can be keyframed, meaning constraints can be turned on and off over the course
of an animation.

Reference anchor: `bpy.ops.constraint.disable_keep_transform`. ^rst-e37ded5115f89057

**[icon omitted: cancel] Disable and Keep Transform**
[Applies](header.md#^rst-a03cd68e22fe276c) the result of the constraint to the object's/bone's
own transformation, but instead of deleting the constraint, disables it by setting the *Influence* to 0.
As with applying, this may not work perfectly if the constraint is not the first in the stack.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/interface/common.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/interface/common.html)
