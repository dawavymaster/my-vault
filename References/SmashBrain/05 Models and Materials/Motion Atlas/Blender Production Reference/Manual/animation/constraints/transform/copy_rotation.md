---
title: "Copy Rotation Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/transform/copy_rotation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/copy_rotation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/copy_rotation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Copy Rotation Constraint
Reference anchor: `bpy.types.CopyRotationConstraint`. ^rst-f23195b013489c0c

# Copy Rotation Constraint

Section anchor. ^rst-0adfa8a93799be65

The *Copy Rotation* constraint forces an object or bone to match the rotation of a target.
As a side effect, it also removes shearing.

## Options

Section anchor. ^rst-aae30a6bdce6daef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_copy-rotation_panel.png).
Copy Rotation constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone whose rotation to copy.

**Order**
The [Euler](../../../glossary/index.md#^rst-494d7d2b51944dab) order to use during the copy operation.
Defaults to the order of the owner.

**Axis**
The axes for which to copy rotation angles.

**Invert**
The axes for which invert the sign (so an angle of 10° becomes -10° and vice versa).

**Mix**
Specifies how the target's current rotation (from all its constraints)
is combined with the owner's original rotation (from its preceding constraints).

**:Replace:**
The target's angles replace the owner's.
**:Add:**
The target angles are added to the owner's.
**:Before Original:**
The target's rotation is applied before the owner's. The result is the same as
the owner's rotation if it were a child of the target and there was no constraint.
**:After Original:**
The target's rotation is applied after the owner's. The result is the same as
the target's rotation if it were a child of the owner and there was no constraint.
**:Offset (Legacy):**
This replicates the behavior of the original Offset checkbox. It was intended
to be similar to *Before Original*, but does not work correctly with multiple axes
and is thus deprecated.

**[Target/Owner](../interface/common.md#^rst-304cd489af2ea94f)**
The spaces for retrieving the angles from the target and for applying them to the owner.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-98a96c380463da5f

[External video (not downloaded or viewed)](https://video.blender.org/w/e28df5a9-3947-4c26-8969-5c8e029cd52e)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/copy_rotation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/transform/copy_rotation.html)
