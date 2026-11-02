---
title: "Options"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/texture_paint/tool_settings/options.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/tool_settings/options.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/tool_settings/options.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ImagePaint.dither`. ^rst-67e45f8dd1394586

Reference anchor: `bpy.types.ImagePaint.use_occlude`. ^rst-84c42736a9b17f37

Reference anchor: `bpy.types.ImagePaint.use_backface_culling`. ^rst-fc04cf56d882767a

# Options

Section anchor. ^rst-3ed6151c8292a2e9

**Bleed**
Seam Bleed extends the paint beyond UV island bounds to avoid visual artifacts
(like bleed for baking).
**Dither**
Amount of dithering when painting on 8-bit images.
**Occlude**
With Geometry occlusion active only exposed (not hidden by other mesh parts) pixels are affected.
This also allows for 3D stencils to be used to mask out areas of the surface too.
**Backface Culling**
With backface culling enabled you can only paint on the front side of faces.

**See also**
See the [Brush Display](../../brush/cursor.md#^rst-ea8a2cf62482fa2f) options.

Reference anchor: `bpy.types.ImagePaint.screen_grab_size`. ^rst-cf07958320363727

Reference anchor: `bpy.ops.image.project`. ^rst-aa15551ba6b7837a

## External

Section anchor. ^rst-9a2b820e5dea1e11

**Screen Grab Size**
Size of the captured image for reprojecting.
**Quick Edit**
Edit a snapshot of the viewport in an external image editor.
**Apply**
Project edited image back onto the object.
**Apply Camera Image**
Project an edited render from the active camera back onto the object.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/tool_settings/options.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/texture_paint/tool_settings/options.html)
