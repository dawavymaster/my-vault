---
title: "Editing Bone Poses"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/posing/editing/index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Editing Bone Poses

Section anchor. ^rst-2597284f7402a502

Pose editing allows adjusting the position, rotation, and scale of bones to create
different poses without changing the armature's rest pose.

Most pose editing is performed by transforming selected bones, but additional
operators can be used to mirror, copy, apply, or clear transformations, as well
as create intermediate poses for animation. These tools are available from the
**Pose** menu.

When posing an armature, any objects deformed by it are updated in real time,
allowing the effect of each adjustment to be seen immediately. With complex rigs
or high-resolution meshes, this can reduce interactive performance. In those
cases, enabling *Delay Deform* in the armature's settings delays updating the
deformed objects until the transform operation is confirmed.

**Contents**
> Contents option: :maxdepth: 2
- [Transform](transform.md)
- [Clear Transform](clear.md)
- [Apply](apply.md)
- [Propagate](propagate.md)
- [Copy/Paste Pose](copy_paste.md)
- [Pose Library](pose_library.md)
- [Add IK to Bone](inverse_kinematics.md)
- [Flip Quats](flip_quats.md)
- [Show/Hide](show_hide.md)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/posing/editing/index.html)
