---
title: "Duplicate"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/editing/duplicate.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/duplicate.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/duplicate.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.armature.duplicate_move`. ^rst-70ca05c199da57d3

# Duplicate

Section anchor. ^rst-0ffe818d153de33a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Armature → Duplicate**
:Shortcut:  **Shift-D**
**Note**
This tool works on selected bones; selected joints are ignored.

As in mesh editing, by pressing **Shift-D** the selected bones will be duplicated.
The duplicates become the selected elements and they are placed in select mode,
so you can move them wherever you like.

If you select part of a chain, by duplicating it you will get a copy of the selected chain,
so the copied bones are interconnected exactly like the original ones.

The duplicate of a bone which is parented to another bone will also be parented to the same
bone, even if the root bone is not selected for the duplication. Be aware, though,
that if a bone is parented **and** connected to an unselected bone,
its copy will be parented, but **not** connected to the unselected bone
(see Fig. [fig-rig-bone-duplication](duplicate.md#^rst-69ae2dbaf7279313)).

Reference anchor: `fig-rig-bone-duplication`. ^rst-69ae2dbaf7279313

**Table: Duplication example. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_duplicate_example-1.png).
An armature with three selected bones and a selected single root.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_duplicate_example-2.png).
The three duplicated bones. Note that the selected chain is preserved in the copy,
and that Bone.006 is parented but not connected to Bone.001, as indicated by the black dashed line.
Similarly, Bone.007 is parented but not connected to Bone.003.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/duplicate.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/editing/duplicate.html)
