---
title: "View Regions"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/navigate/regions.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/regions.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/regions.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# View Regions

Section anchor. ^rst-5a62a90547506cde

Reference anchor: `bpy.ops.view3d.clip_border`. ^rst-951bfea95190db17

## Clipping Region

Section anchor. ^rst-cdaf2ab92929056a

**UI reference**
:Mode:      All modes
:Menu:      **View → View Regions → Clipping Region...**
:Shortcut:  **Alt-B**
Allows you to define a clipping region to limit the 3D Viewport display to a portion of 3D space.
It can assist in the process of working with complex models and scenes.

Once activated, you have to draw a rectangle with the mouse.
It becomes a clipping volume of four planes:

- A right-angled [parallelepiped ](https://en.wikipedia.org/wiki/Parallelepiped)
(of infinite length) if your view is orthographic.
- A rectangular-based pyramid (of infinite height) if your view is in perspective.

Once clipping is used, you will only see what's inside the volume you defined.
Tools such as paint, sculpt, selection, transform snapping, etc.
will also ignore geometry outside the clipping bounds.

To delete this clipping, press **Alt-B** again.

### Example

Section anchor. ^rst-ba971f59e8c04cfe

**Table: Region/Volume clipping. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_navigate_regions_border1.png).
> Figure option: :width: 320px
Selecting a region.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_navigate_regions_border2.png).
> Figure option: :width: 320px
Region selected.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_navigate_regions_border3.png).
> Figure option: :width: 320px
View rotated.

The *Region/Volume clipping* image shows an example of using the clipping tool with a cube.
Start by activating the tool with **Alt-B**.
This will generate a dashed cross-hair cursor.
Click with the **LMB** and drag out a rectangular region.
Now clipping is applied against that region in 3D space.
Use the **MMB** to rotate
the view and you will see that only what is inside the clipping volume is visible.
All the editing tools still function as normal, but only within the clipping volume.

The dark gray area is the clipping volume itself.
Once clipping is deactivated with another **Alt-B**,
all of 3D space will become visible again.

Reference anchor: `bpy.ops.view3d.render_border`. ^rst-ed8c8889328ae049

Reference anchor: `bpy.ops.view3d.clear_render_border`. ^rst-ea17a2ce505d1bf1

Reference anchor: `editors-3dview-navigate-render-region`. ^rst-a2de2ac5f8bb6b54

## Render Region

Section anchor. ^rst-16f51c8d2912f60d

**UI reference**
:Mode:      All modes
:Menu:      **View → View Regions → Render Region...**
**View → View Regions → Clear Render Region**
- :Shortcut:  Mark: **Ctrl-B**
Clear: **Ctrl-Alt-B**

Allows you to limit rendering to a 2D rectangular area. If you're busy tweaking
just a small part of the scene, it can be quite wasteful to have the whole viewport in
[Rendered shading mode](../display/shading.md#^rst-1f1f186e9792d271) or make full-frame renders,
so this feature lets you save time.

You can define Render Regions in two different contexts:

- If you define one while in [Camera View](camera_view.md),
it will apply not just to the viewport, but also to the final render.
If you want to temporarily disable this region rather than clearing it entirely,
you can do so in the Output tab of the [Properties](../../../render/output/properties/format.md#^rst-63e82cd722eda79f) editor.
- If you define one while not in Camera View, it will only apply to the viewport.
If you want to temporarily disable this region rather than clearing it entirely,
you can do so in the [Sidebar](../sidebar.md#^rst-e1bad0fce62570d8).

Both Render Regions can exist at the same time.

**Table: Render region and associated render. — structured rows**
Table option: :widths: 65 35
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_navigate_regions_render-border-1.png).
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_navigate_regions_render-border-2.png).
**Note**
Render regions only apply to the viewport when using Cycles, not when using EEVEE.
However, they always affect the final render.

**See also**
[bpy.ops.view3d.zoom_border](navigation.md#^rst-ded072aa8db6802a).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/regions.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/navigate/regions.html)
