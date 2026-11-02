---
title: "Grab"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/grab.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/grab.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/grab.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Grab

Section anchor. ^rst-28d1cd3e466090b9

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
Drag geometry across the screen, following the cursor.
*Grab* only moves the vertices that are under the brush radius at the start of the stroke.
This is an essential sculpting brush to be used frequently to build shapes and adjust proportions.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_grab_example.jpg).
**Note**
The effect is similar to moving geometry in Edit Mode with Proportional Editing enabled,
except that *Grab* can make use of other Sculpt Mode options and brush settings.

## Brush Settings

Section anchor. ^rst-62fa2299370c423f

### General

Section anchor. ^rst-b664add41aa65661

**Size**
Pressure Sensitivity is not supported for this brush type. More info at [Size](../../brush/brush_settings.md#^rst-126f9068700da9ee).

**Strength**
Pressure Sensitivity is not supported for this brush type. More info at [Strength](../../brush/brush_settings.md#^rst-0ff5e442b3ac9440).

**Normal Radius**
For this brush, this setting is a purely visual change.
It does not alter the brush behavior. More info at [Normal Radius](../../brush/brush_settings.md#^rst-02a5ed5f54f38e61).

**Auto-Smooth**
This setting is not supported. More info at [Auto-Smooth](../../brush/brush_settings.md#^rst-f401eb954b560846).

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-1cc6f7ef2d58ad9f

Reference anchor: `bpy.types.Brush.use_grab_active_vertex`. ^rst-0f01003f941441b9

**Grab Active Vertex**
Applies the maximum strength of the brush to the highlighted active vertex,
making it easier to manipulate low-poly models or meshes with modifiers.

Enabling this option also enables a white wireframe overlay within the brush radius.
This helps to visualize the real base geometry that is being manipulated
while sculpting with [Modifiers](../../../modeling/modifiers/index.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_grab_active_vertex.jpg).
Reference anchor: `bpy.types.Brush.use_grab_silhouette`. ^rst-fe5658200cb7afa1

**Grab Silhouette**
Preserves the object's silhouette shape by only grabbing vertices on one side of the mesh curvature.
The shape of the silhouette is determined by the orientation of the 3D Viewport and the start of the stroke.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_grab_silhouette.jpg).
Note how in the image only the bottom side of the leg is pulled down, despite the size of the brush.

**Tip**
This setting is also useful for grabbing a single side of a crease
and pushing it further inwards, creating a more pinched crease.

## Additional Workflows

Section anchor. ^rst-8e7480537d8e9bea

2D Grab Brush
If the [Falloff Shape](../../brush/falloff.md#^rst-3eb1034fc149e23b) is set to *Projected*,
the brush can grab infinitely deep into the viewport.
This is especially useful for much broader changes to a sculpt.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_grab_projected.jpg).
The stroke can also be started outside of the mesh (like in empty 3D space)
and grab the vertices within the brush radius.
This can be useful for sculpting flat and tube-like meshes.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/grab.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/grab.html)
