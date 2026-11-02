---
title: "Copy Transforms Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/transform/copy_transforms.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/copy_transforms.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/copy_transforms.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Copy Transforms Constraint
Reference anchor: `bpy.types.CopyTransformsConstraint`. ^rst-278cb1be7dfaa9cc

# Copy Transforms Constraint

Section anchor. ^rst-75c49941c0a40ca5

The *Copy Transforms* constraint forces an object or bone to match the location,
rotation, and scale of a target.

## Options

Section anchor. ^rst-616c905428bb9eb8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_copy-transforms_panel.png).
Copy Transforms constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone whose transforms to copy.

**Remove Target Shear**
Removes shearing from the Target's transformation before Mixing,
ensuring it consists purely of translation, rotation, and scale.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_copy-transforms_remove-target-shear.png).
If a child bone is rotated and its parent is non-uniformly scaled, it will get sheared,
and so will any object that copies its transformation (middle cube). Use *Remove Target Shear*
to fix this (right cube).

**Mix**
Specifies how the target's current transformation (from all its constraints) is combined with the
owner's original transformation (from its preceding constraints).

**:Replace:**
The target's transformation replaces the owner's.
**:Before Original (Full):**
The target's transformation is applied before the owner's. The result is the same as
the owner's transformation if it were a child of the target and there was no constraint.

If the "parent" is non-uniformly scaled and the "child" was originally rotated,
the constraint will cause shearing, just like the default
[Inherit Scale Full](../../armatures/bones/properties/relations.md#^rst-c58c74e73119653a) setting for bones.
**:Before Original (Aligned):**
Prevents shearing by scaling the "child" along its own axes instead of the axes of
the "parent," just like the [Inherit Scale Aligned](../../armatures/bones/properties/relations.md#^rst-c58c74e73119653a)
setting for bones.
**:Before Original (Split Channels):**
Calculates each transform "channel" -- location, rotation, and scale -- separately
from the others. This is the same as having a
[Copy Location](copy_location.md) constraint,
a [Copy Rotation](copy_rotation.md) constraint,
and a [Copy Scale](copy_scale.md) constraint
(all using *Offset*/*Before Original*). The result may be slightly different
with sheared inputs, however.

The difference with *Before Original (Aligned)* is that the child's location is only
affected by the parent's location, not by its rotation and scale.
**:After Original (Full/Aligned/Split Channels):**
Like *Before Original*, except the result is the transformation of the target
if it were a child of the owner.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_copy-transforms_mix-none.png).
No constraint.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_copy-transforms_mix-before-original-full.png).
With *Before Original (Full)*, the cone is scaled along the cube's Y axis, causing shearing.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_copy-transforms_mix-before-original-aligned.png).
With *Before Original (Aligned)*, the cone is scaled along its own Y axis, preventing shearing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_copy-transforms_mix-before-original-split-channels.png).
With *Before Original (Split Channels)*, the cone's location is independent of the cube's
rotation and scale.

**[Target/Owner](../interface/common.md#^rst-304cd489af2ea94f)**
The spaces for retrieving the transforms from the target and for applying them to the owner.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-acf76033c47df0ae

[External video (not downloaded or viewed)](https://video.blender.org/w/b18eea6f-c9a1-45a4-a83b-f2fffceedfd2)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/copy_transforms.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/transform/copy_transforms.html)
