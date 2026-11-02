---
title: "Locked Track Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/tracking/locked_track.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/locked_track.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/locked_track.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Locked Track Constraint
Reference anchor: `bpy.types.LockedTrackConstraint`. ^rst-1d15b2b25ea9ea07

# Locked Track Constraint

Section anchor. ^rst-f65c9b34d184f5fd

The *Locked Track* constraint makes an object or bone point towards a certain target.
It's typically called "Look At" or "Aim" in other 3D software.

The word "locked" means that the object or bone can only rotate around one axis.
The orientation of this axis always stays the same, and the other two axes always
stay in their original plane.

One example use case is distant tree billboards, which should turn to face the camera
while also staying upright. Another example is a compass on a table with a nearby magnet:
the needle spins horizontally to point at the magnet, but it can never point up or down.

**Tip**
This constraint can be used in combination with other *Track* constraints. For example,
first add a [Damped Track](damped_track.md) constraint
to orient the X/Y plane based on one target, then add a *Locked Track* constraint to rotate
within that plane towards another target.

## Options

Section anchor. ^rst-6e27a3991b716cf0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_tracking_locked-track_panel.png).
Locked Track constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone to point towards.

**Track Axis**
The local axis of the owner that should point at the target.
For bones, this should typically be Y.

A negative axis will make the owner point away from the target instead.

**Locked Axis**
The local axis of the owner that should keep its orientation.
In other words, the only axis which the owner can rotate around.

**Important**
The *Track Axis* and the *Locked Axis* must be different. If they are the same,
the constraint will stop working and its icon will turn red.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-5cf23ce4e48bc887

[External video (not downloaded or viewed)](https://video.blender.org/w/5ce2dc9b-de49-4977-8e1f-9ddd5c2366d7)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/locked_track.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/tracking/locked_track.html)
