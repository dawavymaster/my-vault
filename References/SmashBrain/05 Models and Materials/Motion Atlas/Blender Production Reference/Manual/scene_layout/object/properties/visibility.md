---
title: "Visibility"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/properties/visibility.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/visibility.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/visibility.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Visibility

Section anchor. ^rst-b7eb24e095c502d7

**UI reference**
:Mode:      Object Mode
:Panel:     **Properties → Object Properties → Visibility**
The Visibility panel controls how objects are interacted with in the viewport and in the final render.
These visibility options can also be set in the [Outliner](../../../editors/outliner/editing.md).

Reference anchor: `bpy.types.Object.hide_select`. ^rst-6e8068dd1f01b60d

**Selectable**
The object is able to be selected in the 3D Viewport.

Reference anchor: `bpy.types.Object.hide_viewport`. ^rst-250545779afb3f86

Reference anchor: `bpy.types.Object.hide_render`. ^rst-815123ad24f688bf

**Show In**
**Viewports**
The object will be displayed in the 3D Viewport.

**Renders**
The object is able to be in the final render, note that it will still be visible in rendered shading view.

**See also**
Cycles has additional [Visibility properties](../../../render/cycles/object_settings/object_data.md#^rst-076f065345a828f1)
and also Grease Pencil objects have additional [Visibility properties](../../../grease_pencil/properties/object.md#^rst-2a3b0803c41af7b0).

Reference anchor: `bpy.types.Object.is_holdout`. ^rst-1af645ec7fbdbf2c

**Mask**
**Holdout**
Render objects as a holdout or matte, creating a hole in the image with zero [Alpha](../../../glossary/index.md#^rst-d714d34d3fc1b4f7),
to fill out in [compositing](../../../compositing/index.md) with real footage or another render.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/visibility.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/properties/visibility.html)
