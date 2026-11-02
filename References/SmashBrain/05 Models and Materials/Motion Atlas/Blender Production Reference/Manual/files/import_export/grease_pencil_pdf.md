---
title: "Export Grease Pencil as PDF"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/import_export/grease_pencil_pdf.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/grease_pencil_pdf.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/grease_pencil_pdf.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.ops.wm.grease_pencil_export_pdf`. ^rst-92ac899ba0f28ab3

# Export Grease Pencil as PDF

Section anchor. ^rst-8e01363ec9863ef2

The Portable Document Format (PDF) is used to exchange documents that can be viewed with many applications, such as
PDF readers and modern browsers. Exporting Grease Pencil animations will create a separate page in the PDF document
for each frame selected.

**Warning: The exporter only works in Object Mode.**
## Scene Options

Section anchor. ^rst-6d00b6e423aab8be

**Object**
Determine which objects will be included in the export.

- :Active: Export only the active Grease Pencil object.
- :Selected: Export all selected Grease Pencil objects.
- :Visible: Export all visible Grease Pencil object in the scene.

## Export Options

Section anchor. ^rst-d5943b8eebed52a3

**Frame**
Determine which frames will be included in the export.

- :Active: Export only the active keyframe.
- :Selected: Export all selected keyframes as different PDF pages.
- :Scene: Export all frames as different PDF pages.

**Sampling**
Precision for the stroke sampling. Low values mean a more accurate result.

**Fill**
When enabled, export the Grease Pencil strokes fill.

**Uniform Width**
When enabled, export strokes with constant thickness.

**Note: The export of the Grease Pencil strokes is always from the view of the largest 3D Viewport in the current**
workspace.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/grease_pencil_pdf.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/import_export/grease_pencil_pdf.html)
