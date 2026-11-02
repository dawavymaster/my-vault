---
title: "Restore Curve Segment Length"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/utility/restore_curve_segment_length.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/utility/restore_curve_segment_length.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/utility/restore_curve_segment_length.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Restore Curve Segment Length
# Restore Curve Segment Length

Section anchor. ^rst-3369ff31aada4eb7

The *Restore Curve Segment Length* node restores the original length of each curve segment
based on a reference position, typically from a pre-deformation state.
It is useful for correcting unwanted stretching or compression that occurs after
curve deformations, simulations, or procedural modifications.

[External video (not downloaded or viewed)](https://video.blender.org/w/vCkQDxPe65KBTEHwfHUivN)
## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Curves**
The input geometry containing the curves whose segment lengths should be restored.

**Selection**
A boolean field selecting which points or segments are affected.
Unselected elements remain unchanged.

**Factor**
Controls the overall influence of the length restoration.
A value of 0.0 leaves the curves as they are, while 1.0 fully restores the original segment lengths.

**Reference Position**
The reference position of the curve points before deformation.
This is used to compute the original segment lengths that the node will attempt to restore.

**Pin at Parameter**
Specifies a parameter along each curve to act as a fixed anchor point during restoration.
The operation adjusts other points relative to this pinned location, preventing unwanted shifting.

## Outputs

Section anchor. ^rst-150843fd17d35476

**Curves**
The resulting geometry with restored per-segment lengths, based on the provided reference positions.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/utility/restore_curve_segment_length.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/utility/restore_curve_segment_length.html)
