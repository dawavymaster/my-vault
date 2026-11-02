---
title: "Track To Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/tracking/track_to.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/track_to.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/track_to.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Track To Constraint
Reference anchor: `bpy.types.TrackToConstraint`. ^rst-a29be2a3eb59b163

# Track To Constraint

Section anchor. ^rst-12362223f2c6d43b

The *Track To* constraint makes an object or bone point towards a certain target,
then roll to make a certain local axis point upwards.
It's typically called "Look At" or "Aim" in other 3D software.

If the constraint owner is almost directly above the target, the roll around
the tracking axis will become unstable. For this scenario, it's recommended to
use the [Damped Track Constraint](damped_track.md) instead.

## Options

Section anchor. ^rst-d1f53f98dfb7a676

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_tracking_track-to_panel.png).
Track To constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone to point towards.

**Track Axis**
The local axis of the owner that should point at the target.
For bones, this should typically be Y.

A negative axis will make the owner point away from the target instead.

**Up**
The local axis of the owner that should point upwards in the world.

**Important**
The *Track Axis* and the *Up* axis must be different. If they are the same,
the constraint will stop working and its icon will turn red.

**Target Z**
Align the owner's *Up* axis as closely as possible to the target's Z axis
instead of the global one.

**[Target/Owner](../interface/common.md#^rst-304cd489af2ea94f)**
The spaces for evaluating the target and owner transforms.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-ffe2761295d434c8

[External video (not downloaded or viewed)](https://video.blender.org/w/891bf27f-f782-4908-bfa0-f99e5dc46107)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/track_to.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/tracking/track_to.html)
