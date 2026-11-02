---
title: "Damped Track Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/tracking/damped_track.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/damped_track.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/damped_track.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Damped Track Constraint
Reference anchor: `bpy.types.DampedTrackConstraint`. ^rst-99c3769526f2f10a

# Damped Track Constraint

Section anchor. ^rst-91336cb9ca5c1d51

The *Damped Track* constraint makes an object or bone point towards a certain target.
It's typically called "Look At" or "Aim" in other 3D software.

The word "damped" means that the constraint uses a pure [Swing](../../../glossary/index.md#^rst-265c0ca9a5c2daed) rotation
to minimize rolling around the tracking axis. This is in contrast to the
[Track To Constraint](track_to.md) which applies an "Up" axis
in addition to the tracking.

## Options

Section anchor. ^rst-d1f53f98dfb7a676

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_tracking_damped-track_panel.png).
Damped Track constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone to point towards.

**Track Axis**
The local axis of the owner that should point at the target.
For bones, this should typically be Y.

A negative axis will make the owner point away from the target instead.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-67c2cae1e5a76210

[External video (not downloaded or viewed)](https://video.blender.org/w/7a287522-9515-44f6-a4f2-34c5b5fb5f7a)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/damped_track.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/tracking/damped_track.html)
