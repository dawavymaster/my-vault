---
title: "Wavefront OBJ"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/import_export/obj.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/obj.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/obj.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Wavefront OBJ

Section anchor. ^rst-d7c29efbe3a42311

**UI reference**
:Menu:      **File → Import/Export → Wavefront (.obj)**
OBJ format is a popular plain text format, however, it has only basic geometry and material support.

**Note**
There is no support for armatures, lights, cameras, empty objects, parenting, or transformations.
See [Compatibility](obj.md#^rst-7219ce77b6fe920c) for more information.

Reference anchor: `bpy.ops.wm.obj_import`. ^rst-508954b0db6ee684

## Importing

Section anchor. ^rst-2d49a428940f55e1

Import geometry and curves to the OBJ format.

If there is a matching `.MTL` for the OBJ then its materials will be imported too.

### General

Section anchor. ^rst-920b199835bdef3a

**Scale**
Value by which to scale the imported objects in relation to the world's origin.
**Clamp Bounding Box**
OBJ-files often vary greatly in scale, this setting clamps the imported file to a fixed size.
**Forward Axis, Up Axis**
Since many applications use a different axis for 'Up', these are axis conversion for these settings,
Forward and Up axes -- By mapping these to different axes you can convert rotations
between applications default up and forward axes.

Blender uses Y Forward, Z Up (since the front view looks along the +Y direction).
For example, it's common for applications to use Y as the up axis, in that case -Z Forward, Y Up is needed.

### Options

Section anchor. ^rst-ce7261f11ee54335

**Split By Object**
Import each OBJ "object name" group (`o`) as a separate object.
**Split By Group**
Import each OBJ "object name" group (`g`) as a separate object.
**Vertex Groups**
Import OBJ groups as vertex groups.
**Validate Meshes**
Check the imported mesh for corrupt data and fix it if necessary.
When disabled, erroneous data may cause crashes displaying or editing the meshes.
This option will make the importing slower but is recommended, as data errors are not always obvious.
**Detect Cyclic Curves**
Joins curve endpoints if overlapping control points are detected (if disabled, no curves will be cyclic).
**Path Separator**
Character used to separate an object's name into a hierarchical
structure using [Collections](../../scene_layout/collections/index.md).

### Materials

Section anchor. ^rst-24a8fe692e45d5a3

**Material Name Collision**
Behavior when the name of an imported material conflicts with an existing material.

- :Make Unique: Import each OBJ material as a unique Blender material.
- :Reference Existing: If a material with the same name already exists, reference that instead of importing.

Reference anchor: `bpy.ops.wm.obj_export`. ^rst-f1f5c9587ea3105b

## Exporting

Section anchor. ^rst-908b401cbcd25580

Export geometry and curves to the OBJ format.

### General

Section anchor. ^rst-931962695272c808

**Include: Selected Only**
Only export the selected objects. Otherwise export all objects in the scene.
**Scale**
Global scale to use on export.
**Forward Axis, Up Axis**
Since many applications use a different axis for 'Up', there are axis conversion settings,
Forward and Up axis -- By mapping these to different axis you can convert rotations
between applications default up and forward axis.

Blender uses Y Forward, Z Up (since the front view looks along the +Y direction).
For example, it's common for applications to use Y as the up axis, in that case -Z Forward, Y Up is needed.

#### Geometry Properties

Section anchor. ^rst-071de46183c0bd0a

**UV Coordinates**
Write out the active UV layers coordinates from Blender.
**Normals**
Write out Blender's face and vertex normals (depending on the faces smooth setting).

Mostly this isn't needed since most applications will calculate their
own normals but to match Blender's normal map textures you will need to write these too.
**Colors**
Write out the active vertex colors attribute layer, if present. Colors are exported in
"xyzrgb" OBJ extension format.
**Curves as NURBS**
Write out NURBS curves as OBJ NURBS rather than converting to geometry.
**Triangulated Mesh**
Write out quads as two triangles. Some programs only have very basic OBJ support and only support triangles.
**Apply Modifiers**
Export objects using the evaluated mesh, meaning the resulting mesh after all
[Modifiers](../../modeling/modifiers/index.md) have been calculated.
**Apply Transform**
Applies object *Location*, *Rotation*, and *Scale* to the mesh before export, writing vertices in world space.
When disabled, vertices are exported in local object space without applying transforms.
See [bpy.ops.object.transform_apply](../../scene_layout/object/editing/apply.md#^rst-ea468725f30de0fb) for more information on applying transforms.
**Properties**
For properties that have different settings for the viewport/final render pick which is used for output.
One example where this is important is the [Subdivision Surface Modifier](../../modeling/modifiers/generate/subdivision_surface.md).

- :Viewport: Use viewport properties.
- :Render: Use final render properties.

### Grouping

Section anchor. ^rst-6b348a6a043d635d

**Object Groups**
Write out each Blender object as an OBJ object.

**Note**
Note that as far as Blender is concerned there is no difference between OBJ Groups and Objects,
this option is only included for applications that treat them differently.
**Material Groups**
Generate an OBJ group for each part of a geometry using a different material.
**Vertex Groups**
Export the name of the vertex group of a face.
It is approximated by choosing the vertex group with the most members among the vertices of a face.
**Smooth Groups**
Write Blender's sharp edges as smooth groups.
**Smooth Group Bitflags**
Generate Bitflags for smooth Groups.

### Materials

Section anchor. ^rst-bea768111ee0cadc

Write out the MTL-file along with the OBJ. Most importers that support OBJ will also read the MTL-file.

**PBR Extensions**
Export MTL library using PBR extensions (roughness, metallic, sheen, clearcoat, anisotropy, transmission).
**Path Mode**
When referencing paths in exported files you may want some control as to the method used since absolute paths
may only be correct on your own system. Relative paths, on the other hand, are more portable
but mean that you have to keep your files grouped when moving about on your local file system.
In some cases, the path doesn't matter since the target application will search
a set of predefined paths anyway so you have the option to strip the path too.

- :Auto: Uses relative paths for files which are in a subdirectory of the exported location,
absolute for any directories outside that.
- :Absolute: Uses full paths.
- :Relative: Uses relative paths in every case (except when on a different drive on Windows).
- :Match: Uses relative / absolute paths based on the paths used in Blender.
- :Strip Path: Only write the filename and omit the path component.
- :Copy: Copy the file on exporting and reference it with a relative path.

### Animation

Section anchor. ^rst-8fe1eb80283d8b88

Exports a numbered OBJ for each frame from the start to the end frame.
Please be aware that this can take quite a long time.

**Frame Start, End**
The first and last frame to export, used to determine the range of exported frames.

### Compatibility

Section anchor. ^rst-7219ce77b6fe920c

NURBS surfaces, text3D and metaballs are converted to meshes at export time.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/obj.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/import_export/obj.html)
