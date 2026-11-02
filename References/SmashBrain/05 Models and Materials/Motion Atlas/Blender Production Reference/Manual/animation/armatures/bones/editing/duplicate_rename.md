---
title: "Duplicate and Rename"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/editing/duplicate_rename.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/duplicate_rename.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/duplicate_rename.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.armature.duplicate_rename`. ^rst-356ea655d5e27e9d

# Duplicate and Rename

Section anchor. ^rst-1df902bb29aab7b8

**UI reference**
:Mode:      Edit Mode
:Menu:      **Armature → Duplicate and Rename**
Duplicates the selected bones and automatically renames the copies by replacing part of their names.

This operator behaves similarly to [bpy.ops.armature.duplicate_move](duplicate.md#^rst-70ca05c199da57d3),
preserving parenting and connectivity relationships between duplicated bones where possible.

The duplicated bones become selected and can immediately be repositioned.

This is useful for creating mirrored rigs, duplicated bone chains, or alternative naming variants.

## Options

Section anchor. ^rst-f32aef9289545e41

**Flip Names**
Attempts to automatically flip directional suffixes in duplicated bone names.

For example, names ending in `.L` may be renamed to `.R`.

This is useful for creating mirrored left/right bone chains.

**Search**
Text to search for in the original bone names.

Matching text is replaced in the duplicated bone names.

**Replace**
Replacement text inserted in place of the search term.

If left empty, the matching search term is removed from the duplicated bone names.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/duplicate_rename.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/editing/duplicate_rename.html)
