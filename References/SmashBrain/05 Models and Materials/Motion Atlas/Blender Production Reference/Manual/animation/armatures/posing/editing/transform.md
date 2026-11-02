---
title: "Transform"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/posing/editing/transform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/transform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/transform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Transform

Section anchor. ^rst-ac450ee1feb6a30b

In *Pose Mode*, bones are transformed similarly to objects in *Object Mode*.
The standard transform operators (Move, Rotate, Scale, and others) are available
from **Pose → Transform**, but they operate within the armature's
hierarchy and each bone's local space.

## Bone Parenting

Section anchor. ^rst-0d28c37bc770233b

Bone transformations are evaluated relative to the armature's rest pose and are
affected by [bone parenting](../../bones/properties/relations.md#^rst-f1f2d5aecd7dac47). Transforming a
parent bone also affects all of its children.

## Transform Center

Section anchor. ^rst-67f9516ab1d5ef64

The default pivot point for a single selected bone is its root.

When multiple bones are selected, most pivot point modes use the median point of
the selection. The *3D Cursor* pivot instead uses the position of the 3D Cursor.

## Local Space

Section anchor. ^rst-ab6c389e3137dcb8

In the armature's rest pose, every bone has a location and rotation of zero and
a scale of `1.0`. Transformations in *Pose Mode* are applied relative to this
rest pose using each bone's own local coordinate system.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_posing_editing_introduction_local-rotation.png).
A rotation constrained to the local Y axis with two bones selected.

The displayed local axes are drawn relative to the armature's origin,
while each bone is transformed in its own local space.

Using local axis constraints allows each selected bone to rotate around its own
axes independently. For example, pressing **R Y Y** rotates the selected
bones around their individual local Y axes, making it easy to twist multiple
bones at the same time.

## Align to Transform Orientation

Section anchor. ^rst-98ca9863830d1b16

**UI reference**
:Mode:      Pose Mode
:Menu:      **Pose → Transform → Align to Transform Orientation**
> **Included source material:** [Align to Transform Orientation](../../../../scene_layout/object/editing/transform/align_transform_orientation.md). Content remains in that linked source-shaped page; inclusion boundaries/options below are retained.
> Include option: :start-after: .. --- intro-start ---
> Include option: :end-before: .. --- intro-end ---

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/transform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/posing/editing/transform.html)
