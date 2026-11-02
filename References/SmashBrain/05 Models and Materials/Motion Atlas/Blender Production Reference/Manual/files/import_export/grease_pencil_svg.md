---
title: "Import/Export SVG as Grease Pencil"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/import_export/grease_pencil_svg.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/grease_pencil_svg.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/grease_pencil_svg.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Import/Export SVG as Grease Pencil

Section anchor. ^rst-805e60d9f8dcf110

The Scalable Vector Graphics (SVG) format is used for interchanging vector-based illustrations between applications
and is supported by vector graphics editors such as Inkscape and modern browsers, among others.

**Warning: The exporter only works in Object Mode.**
Reference anchor: `bpy.ops.wm.grease_pencil_import_svg`. ^rst-503c9eedea568f6d

## Import

Section anchor. ^rst-63a9da5c6d76a291

**UI reference**
:menu: **File → Import → SVG as Grease Pencil**
**Resolution**
Resolution for generated strokes.

**Scale**
Generated strokes scale.

**Scene Unit**
Apply current scene's unit (as defined by unit scale) to imported data.

**Center on Bounds**
Center the imported SVG on its bounding box.

Reference anchor: `bpy.ops.wm.grease_pencil_export_svg`. ^rst-c1885c72e1f588ea

## Export

Section anchor. ^rst-d5a5c2beea901480

**UI reference**
:menu: **File → Export → Grease Pencil as SVG**
### Scene Options

Section anchor. ^rst-62456093fe9d5d6d

**Object**
Determine which objects will be included in the export.

- :Active: Export only the active Grease Pencil object.
- :Selected: Export all selected Grease Pencil objects.
- :Visible: Export all visible Grease Pencil object in the scene.

### Export Options

Section anchor. ^rst-4eda4fbd02b7258e

**Frame**
Determine which frames will be included in the export.

- :Active: Export only the active keyframe.
- :Selected: Export all selected keyframes as SVG animation.
- :Scene: Export all frames as SVG animation.

**Sampling**
Precision for the stroke sampling. Low values mean a more accurate result.

**Fill**
When enabled, export the Grease Pencil strokes fill.

**Uniform Width**
When enabled, export strokes with constant thickness.

**Clip Camera**
When enabled and camera view is active, export only the strokes clipped from camera view.

**Note: The export of the Grease Pencil strokes is always from the view of the largest 3D Viewport in the current**
workspace.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/grease_pencil_svg.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/import_export/grease_pencil_svg.html)
