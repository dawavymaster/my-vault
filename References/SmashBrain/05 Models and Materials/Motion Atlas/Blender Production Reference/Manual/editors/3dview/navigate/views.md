---
title: "Contextual Views"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/navigate/views.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/views.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/views.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Contextual Views

Section anchor. ^rst-af50ce17d7129e77

By default, the 3D Viewport displays the scene from a single viewpoint.
Using *Quad View* allows viewing the scene from multiple perspectives at the same time,
providing additional spatial context while modeling, sculpting, or editing.

Reference anchor: `bpy.ops.screen.region_quadview`. ^rst-c208e71814a647d5

## Quad View

Section anchor. ^rst-20a98a4d1a27bab4

**UI reference**
:Mode:      All modes
:Menu:      **View → Area → Toggle Quad View**
:Shortcut:  **Ctrl-Alt-Q**
Toggling *Quad View* splits the 3D Viewport into four regions:
three orthographic views (Top, Front, and Right by default)
and one perspective (User) view.

This layout makes it easier to understand the spatial relationships between objects
and to make precise adjustments along specific axes.

The size of each view can be adjusted by clicking and dragging from the center point
where the four regions meet.

**Note**
Quad View is different from [splitting the area](../../../interface/window_system/areas.md)
and aligning views manually. In Quad View, all four regions are part of the same
3D Viewport and therefore share display settings such as shading mode, overlays,
and visibility options.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_navigate_views_quad.png).
Quad View.

### Options

Section anchor. ^rst-ce7261f11ee54335

**UI reference**
:Mode:      All modes
:Menu:      **Sidebar → View → Quad View**
**Lock Rotation**
Prevents changes to the orientation and perspective of the orthographic side views.
When enabled, navigation in one view will not rotate or switch the others.
Note, enabling this option resets the three views to their default orientations (Top, Front, and Right).

Reference anchor: `bpy.types.RegionView3D.show_sync_view`. ^rst-6b1336338b597a54

**Sync Zoom/Pan**
Synchronizes zooming and panning between the orthographic side views.
This option requires *Lock Rotation* to be enabled.

Reference anchor: `bpy.types.RegionView3D.use_box_clip`. ^rst-57ef2c30853b035d

**Clip Contents**
Clips objects to the visible region defined by the orthographic views.
Geometry outside the combined viewing volume is hidden, making it easier
to inspect interior details or work on dense scenes.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/views.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/navigate/views.html)
