---
title: "Stretch To Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/tracking/stretch_to.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/stretch_to.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/stretch_to.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Stretch To Constraint
Reference anchor: `bpy.types.StretchToConstraint`. ^rst-8977796d737750a5

# Stretch To Constraint

Section anchor. ^rst-e571b2e79f64b4bd

The *Stretch To* constraint makes an object or bone point at, and scale towards,
a target. Unlike the other "track" constraints, it can only do this using the local Y axis,
making it mainly useful for bones.

The constraint can also perform "volume preservation," making the owner thinner when the
target moves away and thicker when it comes closer. This is useful for stretching
and squashing of stylized characters, for example. However, because it simply
adjusts the X and Z scales according to the Y scale, it works for any type of object,
not just meshes.

## Options

Section anchor. ^rst-4d27da80ca83ab36

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_tracking_stretch-to_panel.png).
Stretch To constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone to stretch towards.

**Original Length**
The rest distance between owner and target, i.e.
the distance at which there is no stretching of the owner.

**[icon omitted: x] (Reset Original Length)**
Sets the *Original Length* to the current distance between owner and target.

Reference anchor: `constraints-stretch-to-volume-preservation`. ^rst-d7e81db1f3aedd76

**Volume Variation**
Exponent that either exaggerates (> 1) or reduces (< 1) the thickness change caused
by volume preservation. Setting this to 0 is the same as setting *Maintain Volume* to
*None*.

**Volume Min, Max**
Lower and upper limits for the thickness factor applied by volume preservation.

If *Maintain Volume* is set to XZ, the X and Z factors are each bound to the square
root of these limits. For example, if *Volume Max* is set to 4, both the X and Z scale
can grow to no more than twice their original value.

If *Maintain Volume* is set to X or Z, the factor for the chosen axis is bound to these
limits. In the above example, the axis could grow to no more than 4 times its original value
(while the other axis would not grow or shrink at all).

**Smooth**
A higher value will slow down the thickness change as it approaches the limits.
This prevents an abrupt stop once the limits are reached.

**Maintain Volume**
Whether to make the owner thicker/thinner as it contracts/stretches to meet the target.

- :XZ: Scale along both the X and Z axes.
- :X: Scale along the X axis only.
- :Z: Scale along the Z axis only.
- :None: Don't change the X and Z scales.

**See also**
[Maintain Volume Constraint](../transform/maintain_volume.md)
**Rotation**
How the owner should be rotated to track the target with its Y axis.

- :XZ: Tries to keep the local X axis close to its original orientation.
- :ZX: Tries to keep the local Z axis close to its original orientation.
**:Swing:**
Uses a [Swing](../../../glossary/index.md#^rst-265c0ca9a5c2daed) rotation, much like the [Damped Track Constraint](damped_track.md).

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-6df448eb276aa114

[External video (not downloaded or viewed)](https://video.blender.org/w/50ecc2bc-44e1-4c5f-a3fc-6353a4624f0d)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/stretch_to.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/tracking/stretch_to.html)
