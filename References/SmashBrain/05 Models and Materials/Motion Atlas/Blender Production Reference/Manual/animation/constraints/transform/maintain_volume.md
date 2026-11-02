---
title: "Maintain Volume Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/transform/maintain_volume.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/maintain_volume.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/maintain_volume.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Maintain Volume Constraint
Reference anchor: `bpy.types.MaintainVolumeConstraint`. ^rst-4461a32769de32c8

# Maintain Volume Constraint

Section anchor. ^rst-a163872c69939882

The *Maintain Volume* constraint ensures that an object or bone keeps its
original volume by automatically scaling down two axes when another axis
is scaled up (and vice versa). This can be useful for stretching and squashing
stylized characters, for example.

## Options

Section anchor. ^rst-3704ad8064961456

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_maintain-volume_panel.png).
Maintain Volume constraint.

**Mode**
Specifies how the constraint handles scaling of the non-free axes.

**:Strict:**
Adjusts the scales of the non-free axes so that the volume is always exactly maintained.
Scaling up the free axis will scale down both non-free axes. Scaling up a non-free axis
will scale down the other non-free axis.
**:Uniform:**
Unlike *Strict*, this mode only maintains the volume correctly as long as the object
is scaled equally along all three axes.

Scaling up the free axis alone will also scale down the non-free axes, but
in an exaggerated manner that results in a loss of volume. As such, this is
not recommended.

Scaling up a non-free axis has no effect on the other non-free axis. This
makes it possible to deviate from the target volume.
**:Single Axis:**
Similar to *Uniform*, except the mode only maintains the volume correctly as long
as the object is scaled purely along the free axis. Because only one axis needs to
be adjusted to keep the volume instead of three, this may reduce the number of
animation curves needed.

Changing the scale of a non-free axis again has no effect on the other non-free axis.

**Free Axis**
The axis that should keep its user-specified scale. The other two (non-free) axes will
be adjusted to maintain the volume.

**Volume**
The target volume as a ratio of the original volume (when all axes have a scale of 1).

If all three axes have a default scale of 2 and this should be maintained, *Volume* should
be set to 2×2×2 = 8.

**[Owner](../interface/common.md#^rst-304cd489af2ea94f)**
The space for determining and adjusting the scale of the owner.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-0c2134afaeaee99c

[External video (not downloaded or viewed)](https://video.blender.org/w/8f39c857-6e59-43d7-86a0-c0aa4549202f)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/maintain_volume.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/transform/maintain_volume.html)
