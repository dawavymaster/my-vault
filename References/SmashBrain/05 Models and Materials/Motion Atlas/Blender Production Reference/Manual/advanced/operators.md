---
title: "Operators"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/operators.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/operators.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/operators.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Operators

Section anchor. ^rst-9d8c401a99940099

Reference anchor: `bpy.ops.wm.operator_cheat_sheet`. ^rst-1b1b5eb6353b6afa

## Operator Cheat Sheet

Section anchor. ^rst-eb42163b4fb7544c

**UI reference**
:Menu:      **Help → Operator Cheat Sheet**
:Context:   Enable [Developer Extras](../editors/preferences/interface.md#^rst-2b58ff2e7ebff4e9)
Creates a text file in the Text Editor that gives a list of all operators
and their default values in Python syntax, along with the generated docs.
This is a good way to get an overview of all Blender's operators.

**See also**
[Blender's API documentation ](https://docs.blender.org/api/current/)

## System Operators

Section anchor. ^rst-179523c2d976b432

Reference anchor: `bpy.ops.script.reload`. ^rst-ace8857948a3177e

### Reload Scripts

Section anchor. ^rst-7e4b9345a2a08da7

**UI reference**
:Mode:      All Modes
:Menu:      **Topbar → Blender → System → Reload Scripts**
Reloads all scripts found in the scripts data folder;
any changes that have been made in the Text Editor will be lost!

Reference anchor: `bpy.ops.wm.memory_statistics`. ^rst-5acba60698d75db7

### Memory Statistics

Section anchor. ^rst-7f5b89a4e06b8f6a

**UI reference**
:Mode:      `--debug-memory`
:Menu:      **Topbar → Blender → System → Memory Statistics**
This operator which can be found by searching "Memory Statistics"
with the [Operator Search](../interface/operators.md#^rst-f6bd213212351fe0)
will print useful information about memory objects, their size and user count.

**Important**
To fully use this operator run Blender from the console with `--debug-memory`.

Reference anchor: `bpy.ops.wm.debug_menu`. ^rst-52ece85c7aaf4a4a

### Debug Menu

Section anchor. ^rst-c8b36a35d8616063

**UI reference**
:Mode:      All Modes
:Menu:      **Topbar → Blender → System → Debug Menu**
This operator brings up a menu to set Blender into a certain debug mode.

See the
[source code ](https://projects.blender.org/blender/blender/src/branch/main/source/blender/blenkernel/BKE_global.hh)
for a description of what each value does.

**Tip**
Developers can search the code for `G.debug_value` to find other possible uses for this operator.

**Note**
Additional debug options are available by launching Blender in debug mode or setting [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/operators.rst).

Reference anchor: `bpy.ops.wm.redraw_timer`. ^rst-9f3ada216ba8a729

### Redraw Timer

Section anchor. ^rst-7c288eb3f6d600c1

**UI reference**
:Mode:      All Modes
:Menu:      **Topbar → Blender → System → Redraw Timer**
This operator brings up a menu with a list of tests
to benchmark UI render times along with undo/redo functions.

Reference anchor: `bpy.ops.screen.spacedata_cleanup`. ^rst-a4fac933791ca23a

### Clean Up Space-Data

Section anchor. ^rst-8e957f555f082b19

**UI reference**
:Mode:      All Modes
:Menu:      **Topbar → Blender → System → Clean Up Space-data**
Removes unused settings for invisible editors.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/operators.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/operators.html)
