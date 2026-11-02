---
title: "Local View"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/navigate/local_view.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/local_view.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/local_view.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.view3d.localview`. ^rst-9983bec07d736021

Reference anchor: `editors-3dview-navigate-views-local`. ^rst-2109c92ebd06dcd7

# Local View

Section anchor. ^rst-f8cb0fe8ee75c839

## Toggle Local View

Section anchor. ^rst-ac94ed9626f60155

**UI reference**
:Mode:      All modes
:Menu:      **View → Local View → Toggle Local View**
:Shortcut:  **NumpadSlash**, **Slash**
Global view shows all 3D objects in the scene. Local view isolates the selected object(s)
so that they are the only ones visible in the viewport. This is useful for working on
objects that are obscured by others, or to speed up the viewport performance in heavy scenes.
Local view is contextual, meaning that it can be set per 3D Viewport.

You can toggle between *Global* and *Local View* by selecting the option
from the View menu or using the shortcut **NumpadSlash**.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_navigate_local-view_local1.png).
> Figure option: :width: 320px
Global View.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_navigate_local-view_local2.png).
> Figure option: :width: 320px
Local View.

**Note**
In Local View, the [3D Cursor](../3d_cursor.md) is not locked to the scene.
Instead, each view has an independent cursor location.

**Tip**
Accidentally pressing **NumpadSlash** can happen rather often if you are new to Blender,
so if a bunch of the objects in your scene seem to have mysteriously vanished,
try pressing **NumpadSlash** again.

Reference anchor: `bpy.ops.view3d.localview_remove_from`. ^rst-e76928c359b15fd9

### Remove from Local View

Section anchor. ^rst-c1e0bec87ae8d9fc

**UI reference**
:Mode:      All modes
:Menu:      **View → Local View → Remove from Local View**
:Shortcut:  **Alt-NumpadSlash**, **Alt-Slash**
Objects can be removed from Local View by selecting them and using the *Remove from Local View* operator.
If the last remaining object is removed, Blender will automatically return to the Global View.

**Hint**
This is useful when working with objects in dense scenes where painstakingly selecting objects to include in
the local view isn't practical, especially when they intersect or are obscured by objects you don't want
to include. In this case it's simpler to select many objects in a region and enter local view, then
remove the ones you don't need.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/local_view.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/navigate/local_view.html)
