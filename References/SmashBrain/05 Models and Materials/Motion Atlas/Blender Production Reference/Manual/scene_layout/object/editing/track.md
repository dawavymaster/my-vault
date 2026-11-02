---
title: "Track"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/track.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/track.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/track.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.object.track_set`. ^rst-44f11776f43ab5f5

# Track

Section anchor. ^rst-bf30258f7cd08e36

**UI reference**
:Mode:      Object Mode
:Panel:     **Object → Track**
These tools add a tracking constraint to the selected objects;
the target object of the constraint will be the active object, which won't have a constraint added.

- [Damped Track Constraint](../../../animation/constraints/tracking/damped_track.md)
- [Track To Constraint](../../../animation/constraints/tracking/track_to.md)
- [Lock Track Constraint](../../../animation/constraints/tracking/locked_track.md)

Reference anchor: `bpy.ops.object.track_clear`. ^rst-c9d6e6c1ae5ec76d

## Clear Track

Section anchor. ^rst-cf092d28802d1249

Removes all Damped Track, Track To and Lock Track Constraints from the selected objects.

## Clear and Keep Transformation (Clear Track)

Section anchor. ^rst-a4bf1e6493eceede

Removes all Track Constraint from the selected objects, while keeping the final transform caused by them.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/track.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/track.html)
