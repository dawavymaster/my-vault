---
title: "Checker Deselect"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/selecting/checker_deselect.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/checker_deselect.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/checker_deselect.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.select_nth`. ^rst-e8e59f7651ccff16

# Checker Deselect

Section anchor. ^rst-59aea74db2060eae

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Checker Deselect**
Deselects mesh elements in a repeating pattern, starting at the active element.
The type of element that gets deselected (vertices, edges, or faces) depends on the
current selection mode.

If there are multiple disconnected "islands" in the selection, this tool will only affect
the one containing the active element.

## Options

Section anchor. ^rst-4d27da80ca83ab36

**Deselected**
The number of elements to deselect at the start of each pattern repetition.
**Selected**
The number of elements to keep selected at the end of each pattern repetition.
**Offset**
The number of elements to skip in the pattern in its first repetition.

## Example

Section anchor. ^rst-d336e063751f0d96

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_checker-deselect-before.png).
Initial selection.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_checker-deselect-after-1.png).
Running with Deselected = 1 and Selected = 1.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_checker-deselect-after-2.png).
Deselected changed to 2.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/checker_deselect.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/selecting/checker_deselect.html)
