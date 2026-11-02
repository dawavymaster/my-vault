---
title: "Stanford PLY"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/import_export/ply.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/ply.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/ply.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Stanford PLY

Section anchor. ^rst-c3bced81ff3209ce

**UI reference**
:Category:  Import-Export
:Menu:      **File → Import/Export → Stanford (.ply)**
Use the operator to import ASCII or binary PLY-files, you can select multiple files at once.
For exporting, you can choose to enable or disable the modifiers during the export
and you can choose which data you want to export (UV textures, Color Attributes, ...).

Reference anchor: `bpy.ops.wm.ply_import`. ^rst-679b0ac2e72a4c7c

## Import

Section anchor. ^rst-e4f1185ba0c0ec9a

### General

Section anchor. ^rst-4ca8419d5dcce407

**Scale**
Value by which to scale the imported objects in relation to the world's origin.
**Scene Unit**
Apply current scene's unit (as defined by unit scale) to imported data.
**Forward Axis, Up Axis**
Since many applications use a different axis for 'Up', these are axis conversion for these settings,
Forward and Up axes -- By mapping these to different axes you can convert rotations
between applications default up and forward axes.

Blender uses Y Forward, Z Up (since the front view looks along the +Y direction).
For example, it's common for applications to use Y as the up axis, in that case -Z Forward, Y Up is needed.

### Options

Section anchor. ^rst-2eeea708d680af69

**Merge Vertices**
Attempts to combine co-located vertices where possible.
**Import Vertex Colors**
The color space that the color data in the ply-file was saved in.

- :None: Does not import vertex color data.
- :sRGB: Vertex colors in the file are in sRGB [Color Space](../../glossary/index.md#^rst-cfa5ec2cb224adbe)
- :Linear: Vertex colors in the file are in Linear [Color Space](../../glossary/index.md#^rst-cfa5ec2cb224adbe)

Reference anchor: `bpy.ops.wm.ply_export`. ^rst-b82b12ead2cb30b4

## Export

Section anchor. ^rst-f0fe9523873e1e1d

### General

Section anchor. ^rst-3a63bf4580726fed

**Format: ASCII**
Formats the file using the simple a ASCII format.
This option might be helpful if the program that
will later import the file does not support the binary file format.
**Include: Selected Only**
Only selected objects are exported.
Instanced objects, for example collections that are instanced in the scene,
are considered 'selected' when their instancer is selected.
**Scale**
Value by which to scale the exported objects in relation to the world's origin.
**Forward Axis, Up Axis**
Since many applications use a different axis for 'Up', these are axis conversion for these settings,
Forward and Up axes -- By mapping these to different axes you can convert rotations
between applications default up and forward axes.

Blender uses Y Forward, Z Up (since the front view looks along the +Y direction).
For example, it's common for applications to use Y as the up axis, in that case -Z Forward, Y Up is needed.

### Geometry

Section anchor. ^rst-bf1c890116669ce4

**UV Coordinates**
Write out the active UV layers coordinates from Blender.
**Vertex Normals**
Write out Blender's face and vertex normals (depending on the faces smooth setting).

Mostly this isn't needed since most applications will calculate their
own normals but to match Blender's normal map textures you will need to write these too.
**Vertex Colors**
The color space that the color data in the ply-file was saved in.

- :None: Does not import vertex color data.
- :sRGB: Vertex colors in the file are in sRGB [Color Space](../../glossary/index.md#^rst-cfa5ec2cb224adbe)
- :Linear: Vertex colors in the file are in Linear [Color Space](../../glossary/index.md#^rst-cfa5ec2cb224adbe)
**Triangulated Mesh**
All [N-gons](../../glossary/index.md#^rst-c760deee63cd5803) with four or more vertices will be triangulated.
Meshes in the scene will not be affected.
Behaves like [Triangulate Modifier](../../modeling/modifiers/generate/triangulate.md) with the following settings:

  - N-gon Method: "Beauty"
  - Quad-method: "Shortest Diagonal"
  - Min vertices: 4
**Apply Modifiers**
Export objects using the evaluated mesh, meaning the resulting mesh after all
[Modifiers](../../modeling/modifiers/index.md) have been calculated.
**Properties**
For properties that have different settings for the viewport/final render pick which is used for output.
One example where this is important is the [Subdivision Surface Modifier](../../modeling/modifiers/generate/subdivision_surface.md).

- :Viewport: Use viewport properties.
- :Render: Use final render properties.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/ply.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/import_export/ply.html)
