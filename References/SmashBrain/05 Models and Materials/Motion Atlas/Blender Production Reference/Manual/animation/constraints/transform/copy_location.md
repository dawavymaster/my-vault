---
title: "Copy Location Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/transform/copy_location.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/copy_location.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/copy_location.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Copy Location Constraint
Reference anchor: `bpy.types.CopyLocationConstraint`. ^rst-e932187acdcaa770

# Copy Location Constraint

Section anchor. ^rst-4fccda808867e080

The *Copy Location* constraint forces an object or bone to match the location of a target.

**Important**
This constraint has no effect on [connected bones](../../armatures/bones/properties/relations.md#^rst-cb38f75c6df7d3c4)
as their position is determined by their parent bone.

## Options

Section anchor. ^rst-aa9d41cc8179030d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_copy-location_panel.png).
Copy Location constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone whose location to copy.

**Axis**
The axes for which to copy location coordinates.

**Invert**
The axes for which invert the sign (so a coordinate of 10 becomes -10 and vice versa).

**Offset**
When enabled, the target's current position (from all its constraints) is not copied over,
but added to the owner's original position (from its preceding constraints).

**[Target/Owner](../interface/common.md#^rst-304cd489af2ea94f)**
The spaces for retrieving the coordinates from the target and for applying them to the owner.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Examples

Section anchor. ^rst-cf8cdbfdffe6a31c

### Bones and Vertex Groups

Section anchor. ^rst-57434e80d0167aeb

This video shows the effect of the *Head/Tail* setting when targeting a bone,
as well as the *Vertex Group* setting when targeting a mesh.

[External video (not downloaded or viewed)](https://video.blender.org/w/2f3dc43b-ef61-42ae-9d8e-7924a1758411)
### Solar System

Section anchor. ^rst-942adf1a7b24b5b6

In the animation below, the camera follows the moon as it orbits the Earth,
switches to following the Earth as it orbits the Sun, and finally moves to a fixed
location for showing the Sun. This is done using two *Copy Location* constraints --
one for the moon and one for the Earth -- with animated *Influence* values for
smoothly disabling one while enabling the other.

[External video (not downloaded or viewed)](https://video.blender.org/w/ff427260-9631-40d9-bd39-65f21f95e9ad)
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/copy_location.rst#L66).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/copy_location.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/transform/copy_location.html)
