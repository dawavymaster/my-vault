---
title: "Hide Gesture Tools"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/tools/hide_tools.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/hide_tools.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/hide_tools.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Hide Gesture Tools

Section anchor. ^rst-a25b31e7e07c0b25

**UI reference**
:Mode:      Sculpt Mode
Hide gesture tools hide all selected vertices within the selection area and any of their connected
edges and faces.
Holding **Ctrl** while performing the selection reveals the vertices, edges, and faces.

Pressing **LMB** with any of these tools without also dragging reveals all elements of a mesh.

All hide gesture tools can be activated in the Toolbar and are comprised of the following:

Reference anchor: `tool-box-hide`. ^rst-18b55d889679258d

## Box Hide

Section anchor. ^rst-48d5e59165ad08a7

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Box Hide**
Hides vertices and connected edges and faces based on a
[box gesture](../introduction/gesture_tools.md#^rst-6cc32754e5a6837d).

Reference anchor: `tool-lasso-hide`. ^rst-cc18e54ef4e14867

## Lasso Hide

Section anchor. ^rst-e0e3f15ba94f948a

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Lasso Hide**
Hides vertices and connected edges and faces based on a
[lasso gesture](../introduction/gesture_tools.md#^rst-37b4bdc4d24a6844).

Reference anchor: `tool-line-hide`. ^rst-7a90b616a255cc99

## Line Hide

Section anchor. ^rst-4f85afbc3a06017e

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Line Mask**
Hides vertices and connected edges and faces based on a
[line gesture](../introduction/gesture_tools.md#^rst-4559df84ae8ee654).

Reference anchor: `tool-polyline-hide`. ^rst-cbeafa72f897668a

## Polyline Hide

Section anchor. ^rst-53875ecc7a825f27

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Polyline Mask**
Hides vertices and connected edges and faces based on a
[polyline gesture](../introduction/gesture_tools.md#^rst-4599857eed675784).

**Note**
The Polyline Hide tool does not support showing all vertices via pressing **LMB**.

## Tool Settings

Section anchor. ^rst-b3ea34cb93e95c80

**Visibility Area**
Determines whether all vertices inside or outside the selected area should be affected.

**:Inside:**
All vertices and connected elements inside the selection area will be hidden.
**:Outside:**
All vertices and connected elements outside the selection area will be hidden.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/hide_tools.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/tools/hide_tools.html)
