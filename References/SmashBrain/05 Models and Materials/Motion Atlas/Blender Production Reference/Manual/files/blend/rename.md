---
title: "Rename"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/blend/rename.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/blend/rename.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/blend/rename.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Rename

Section anchor. ^rst-0ffb6df9741d868e

Reference anchor: `tools_rename-active`. ^rst-05bee83636b3374d

## Rename Active Item

Section anchor. ^rst-00ac527cdb8b169c

**UI reference**
:Menu:      **Edit → Rename Active Item**
:Shortcut:  **F2**
The *Rename Active Item* operator renames the active
[Bone](../../animation/armatures/bones/index.md),
[Node](../../interface/controls/nodes/index.md),
[Object](../../scene_layout/object/index.md) and
[Sequence Strip](../../video_editing/edit/montage/strips/index.md).

When the operator is executed, a pop-up dialog appears.
The text field shows the name of the current item and can be overwritten to rename the item.
**Return** confirms the name while **Esc** cancels the operator.

Reference anchor: `bpy.ops.wm.batch_rename`. ^rst-2f125ba98d6ea264

## Batch Rename

Section anchor. ^rst-dce8db2207792cb4

**UI reference**
:Menu:      **Edit → Batch Rename**
:Shortcut:  **Ctrl-F2**
The *Batch Rename* operator can rename many data-block names at once.
This uses a pop-up dialog with operations and their options to change the name.
These actions are applied in order, from first to last.

**Data Source**
Where to look for the data-blocks that are intended to be renamed.

- :Selected: Operates on the currently selected objects.
- :All: Operates on all data in the blend file.

**Data Type**
The [data-block type](../data_blocks.md#^rst-f5ffaa2abf71128f) to perform the batch rename operations on.

### Operations

Section anchor. ^rst-6aeaadf70303a79b

The *Batch Rename* has several sub Operations to change the data names.
The default operation is *Find/Replace* however, other operations can be added
to change the data names further.
Below all the operations gives a message in the status bar on how many data-blocks were renamed.

#### Find/Replace

Section anchor. ^rst-38b29e77ee65aa3e

*Find/Replace* searches for a particular text in the names and optionally replaces it with a new text.
[Regular Expressions ](https://en.wikipedia.org/wiki/Regular_expression)
can be used as a powerful way to tailor the *Find*/*Replace* texts
and can be enabled using the icon to the right of the text fields.

**Find**
The text to search for in names.
**Replace**
The text to replace for in matching names found from the *Find* text.
**Case Sensitive**
Search results must exactly match the case of the *Find* text.

**Tip**
When using regular expressions, capture groups can be referenced in the
replacement text using backslash notation (e.g. `\1`, `\2`).
For example, using [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/blend/rename.rst) as the *Find* pattern and
`sphere.\1` as the *Replace* pattern will transform `cube.001` into
`sphere.001`.

#### Set Name

Section anchor. ^rst-12eb931a6229e523

*Set Name* works the most similar to [Rename Active Item](rename.md#^rst-00ac527cdb8b169c)
by renaming the current data-block without having to do a find and replace operation.

**Method**
**:New:**
Disregards the current name replacing it with the "new" name.
**:Prefix:**
Adds text to the beginning of the current name.
This is useful for tools that look for special text in the prefix of a data-block name.
**:Suffix:**
Adds text to the end of the current name.
This is useful for tools that look for special text in the suffix of a data-block name.
**Name**
Defines the new name or the text to add as a prefix/suffix.

#### Strip Characters

Section anchor. ^rst-e2642baa73390d7f

*Strip Characters* cleans up names by removing certain
character types from either the beginning or the end of the name.

**Characters**
**:Spaces:**
Strips any space characters from the name, e.g. "Living Room   " becomes "Living Room".
**:Digits:**
Strips any numerical characters from the name, e.g. `cube.001` becomes `cube.`.
**:Punctuation:**
Strips any punctuation characters ([inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/blend/rename.rst) etc.) from the name, e.g. `cube?` becomes `cube`.

**Tip**
Multiple character types can be removed at once by **Shift-LMB** on the types.

**Strip From**
- :Start: Strips any leading characters in the name.
- :End: Strips any trailing characters in the name.

#### Change Case

Section anchor. ^rst-8daa196c71453ad9

*Change Case* modifies the case of names to be one of the following:

**Convert To**
- :Upper Case: Changes all text to be in upper case, e.g. `cube.001` becomes `CUBE.001`.
- :Lower Case: Changes all text to be in lower case, e.g. `CUBE.001` becomes `cube.001`.
- :Title Case: Changes all text to be in title case, e.g. `living room` becomes `Living Room`.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/blend/rename.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/blend/rename.html)
