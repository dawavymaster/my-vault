---
title: "STL"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/import_export/stl.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/stl.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/stl.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# STL

Section anchor. ^rst-094f1c7a3b7985b0

**UI reference**
:Category:  Import-Export
:Menu:      **File → Import/Export → Stl (.stl)**
The STL-file format is useful if you intend to import/export the files for CAD software.
It is also commonly used for loading into 3D printing software.

Reference anchor: `bpy.ops.wm.stl_import`. ^rst-355deab13af6c669

## Importing

Section anchor. ^rst-649cd30bf7025ae0

### General

Section anchor. ^rst-292c0540ddd2d304

**Scale**
Value by which to scale the imported objects in relation to the world's origin.
**Scene Unit**
Apply current scene's unit (as defined by unit scale) to imported data.
**Forward / Up Axis**
Since many applications use a different axis for pointing upwards, these are axis conversion for these settings,
Forward and up axes -- By mapping these to different axes you can convert rotations
between applications default up and forward axes.

Blender uses Y forward, Z up (since the front view looks along the +Y direction).
For example, it is common for applications to use Y as the up axis, in that case -Z forward, Y up is needed.

### Options

Section anchor. ^rst-574fa9b6f10f5212

**Facet Normals**
Use (import) facet normals (note that this will still give flat shading).
**Validate Mesh**
Check the imported mesh for corrupt data and fix it if necessary.
When disabled, erroneous data may cause crashes displaying or editing the meshes.
This option will make the importing slower but is recommended, as data errors are not always obvious.

## Exporting

Section anchor. ^rst-e2dbdad55db3a737

### General

Section anchor. ^rst-ca11e9a1ac88cca1

**Format: ASCII**
Exports the stl-file in ASCII format rather than as a binary format
**Batch**
Export each object as a separate STL file.
**Include: Selection Only**
When checked, only selected objects are exported.
Instanced objects, for example collections that are instanced in the scene,
are considered 'selected' when their instancer is selected.
**Scale**
Value by which to scale the exported objects in relation to the world's origin.
**Scene Unit**
Apply current scene's unit (as defined by unit scale) to exported data.
**Forward, Up**
Since many applications use a different axis for 'Up', these are axis conversion for these settings,
Forward and Up axes -- By mapping these to different axes you can convert rotations
between applications default up and forward axes.

Blender uses Y Forward, Z Up (since the front view looks along the +Y direction).
For example, it's common for applications to use Y as the up axis, in that case -Z Forward, Y Up is needed.

### Geometry

Section anchor. ^rst-7bfa78ca638e6857

**Apply Modifiers**
Export objects using the evaluated mesh, meaning the resulting mesh after all
[Modifiers](../../modeling/modifiers/index.md) have been calculated.

**Properties**
For properties that have different settings for the viewport/final render pick which is used for output.
One example where this is important is the [Subdivision Surface Modifier](../../modeling/modifiers/generate/subdivision_surface.md).

- :Viewport: Use viewport properties.
- :Render: Use final render properties.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/stl.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/import_export/stl.html)
