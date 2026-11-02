---
title: "Object Type Visibility"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/display/visibility.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/visibility.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/visibility.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.SpaceView3D.show_object_viewport`. ^rst-119e5b7ed91435ef

Reference anchor: `bpy.types.SpaceView3D.show_object_select`. ^rst-857e9c44b4943fd4

# Object Type Visibility

Section anchor. ^rst-dfd389f2f8db4e50

**UI reference**
:Mode:      All Modes
:Location:  **Header → Selectability & Visibility** ([icon omitted: vis_sel_11])
This popover lets you control the visibility and selectability of the various object types.
For example, you can hide all the Lights in the scene with one click.

The settings only apply to the current 3D Viewport. Object types marked as unselectable
can still be selected in other viewports and in the
[Outliner](../../outliner/introduction.md), for example.

**Note**
The object types apply to the evaluated geometry type rather than the original.
For example, a mesh object changed to a volume with geometry nodes will be visible
even if the *Mesh* option is unchecked.

**See also**
Outliner [Restriction Columns](../../outliner/interface.md#^rst-3808f514fa55eea1)
for making individual objects invisible or unselectable across all viewports.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/visibility.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/display/visibility.html)
