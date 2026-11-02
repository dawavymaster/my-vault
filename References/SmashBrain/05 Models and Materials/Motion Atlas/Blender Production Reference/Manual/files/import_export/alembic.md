---
title: "Alembic"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/import_export/alembic.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/alembic.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/alembic.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Alembic

Section anchor. ^rst-b1b0063404b61774

From the [Alembic home page ](https://www.alembic.io/):

Alembic is an open computer graphics interchange framework. Alembic distills complex, animated
scenes into a non-procedural, application-independent set of baked geometric results.
This 'distillation' of scenes into baked geometry is exactly analogous to the distillation of
lighting and rendering scenes into rendered image data.

Alembic is focused on efficiently storing the computed results of complex procedural geometric constructions.
It is very specifically **not** concerned with storing the complex dependency graph
of procedural tools used to create the computed results.
For example, Alembic will efficiently store the animated vertex positions and
animated transforms that result from an arbitrarily complex animation and simulation process
which could involve enveloping, corrective shapes, volume-preserving simulations,
cloth and flesh simulations, and so on.
Alembic will not attempt to store a representation of the network of computations (rigs, basically)
which are required to produce the final, animated vertex positions and animated transforms.

In brief, Alembic can be used to write an animated mesh to a drive, and read it back quickly and efficiently.
This means that a mesh can be animated with a very CPU-intensive rig and then 'baked' to an Alembic file.
Finally it can be load into the shot file for shading and lighting with only moderate CPU usage.

Due to the Open Source nature of the Alembic standard as well as
the C++ library implementing that standard, **Blender can be used in a hybrid pipeline**.
For example, other software, such as Houdini or Maya, can export files to Alembic,
which can then be loaded, shaded, and rendered in Blender.
It is also possible to animate characters (or other models) in Blender, export to Alembic, and
load those files into other software for further processing.

Reference anchor: `bpy.ops.wm.alembic_import`. ^rst-55057a9a268aa5e8

## Importing Alembic Files

Section anchor. ^rst-be0e302c761a3250

When importing an Alembic file, [Mesh Sequence Cache modifiers](../../modeling/modifiers/modify/mesh_sequence_cache.md)
are automatically added to time-varying meshes. For time-varying object transforms
(so animation of rotation, location, or scale)
the [Transform Cache Constraint](../../animation/constraints/transform/transform_cache.md#^rst-def7853bd6c64534) is used.

### General

Section anchor. ^rst-8c6d2f8048062252

**Scale**
Value by which to enlarge or shrink the objects with respect to the world's origin

### Options

Section anchor. ^rst-d8d8cce302d8c673

**Relative Path**
Select the file relative to the blend-file.

**Set Frame Range**
If checked, update scene's start and end frame to match those of the Alembic archive.

**Is Sequence**
Set to true if the cache is split into separate files.

**Validate Meshes**
Check the imported mesh for corrupt data and fix it if necessary.
When disabled, erroneous data may cause crashes displaying or editing the meshes.
This option will make the importing slower but is recommended, as data errors are not always obvious.

**Always Add Cache Reader**
Add cache modifiers and constraints to imported objects even if they are
not animated so that they can be updated when reloading the Alembic archive.

Reference anchor: `bpy.ops.wm.alembic_export`. ^rst-3d4cd5606a80b5e3

## Exporting to Alembic Files

Section anchor. ^rst-a6327b8cd67581ce

This section describes the effect of the different export options.

### General

Section anchor. ^rst-b841db94a04bd199

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/files_import-export_alembic_export-panel-general-options.png).
> Figure option: :align: right
General options.

**Scale**
This sets the global scale of the Alembic file. Keep it at the default value of 1.0 to use
Blender's units.

**Include -- Selection Only**
When enabled, exports only the selected objects. When disabled, all objects are exported.

### Scene

Section anchor. ^rst-7a3c61b95383d9b3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/files_import-export_alembic_export-panel-scene-options.png).
> Figure option: :align: right
Scene options.

**Frame Start, End**
Sets the frame range to export to Alembic. This defaults to the current scene frame range.

**Sub-frame Sampling**
These options control the sub-frame sampling of animations.

**Samples Transform**
Transform Samples sets the number of times per frame at which animated transformations
are sampled and written to Alembic.
**Geometry**
Geometry Samples sets the same, but then for animated geometry.
**Shutter Open, Close**
Shutter Open/Close define the interval [open, close] over which those samples are taken.
The valid range is -1 to 1, where -1 indicates the previous frame,
0 indicates the current frame, and 1 indicates the next frame.

For example, if information for detailed mesh motion blur is desired, some subframes around
the current frame can be written to Alembic by using a sample count of 5,
Shutter Open at -0.25 and Shutter Close at 0.25.
This mimics a "180 degree" shutter, opening 90 degrees before the frame
and closing 90 degrees after the frame.

**Use Instancing**
Exports data of [duplicated](../../scene_layout/object/editing/duplicate_linked.md)
or [instanced](../../scene_layout/object/properties/instancing/index.md) objects as Alembic instances;
speeds up the export and can be disabled for compatibility with other software.

**Custom Properties**
When enabled (which it is by default), custom properties are exported to Alembic as well.
The following custom property types are supported:

  - Numbers (`int`, `float`) and strings. These are exported as arrays of
a single element, so `47` will be exported as [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/alembic.rst) to Alembic,
and `"Agent"` to [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/alembic.rst). This matches the behavior of
many other DCCs (Digital Content Creator).

  - Lists of numbers and strings. These are exported as-is, so [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/alembic.rst) is exported as [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/alembic.rst).

  - Matrices and nested arrays of numbers. These are flattened into one long list,
so a 3×2 matrix of numbers will become a list of 6 numbers. Similarly,
nested lists [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/alembic.rst) will be exported as [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/alembic.rst).

  - Numbers can be animated as well.

**Flatten Hierarchy**
When disabled, parent/child relations between objects are exported too. Any parent object that
is not exported itself, but with children that *are* exported, is replaced by an empty.
When enabled, parent/child relations are not exported, and transformations are all written in world coordinates.

**Settings**
Determines visibility of objects, modifier settings,
and other areas where there are different settings for viewport and rendering.

- :Render: Use Render settings for object visibility, modifier settings, etc.
- :Viewport: Use Viewport settings for object visibility, modifier settings, etc.

### Geometry

Section anchor. ^rst-c9b258196d8e57d3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/files_import-export_alembic_export-panel-geometry-options.png).
> Figure option: :align: right
Geometry options.

**UV Coordinates**
When enabled, UV maps are exported. Although the Alembic standard only supports
a single UV map, Blender exports all UV maps in a way that should be readable by other software.

**Merge UVs**
When enabled, UVs sharing the same vertex and location will be merged into a single UV.
The exported file can be slightly smaller.

**Normals**
When enabled, an object's [Normals](../../glossary/index.md#^rst-26d54bb961ac832a) are exported.
See [Custom Split Normals of Meshes](alembic.md#^rst-09affb6c2e063158) below for more information.

**Color Attributes**
When enabled, exports Color Attributes.

**Face Sets**
Exports the material names per face. The material data is not exported but only material names.

**Subdivisions**
**Apply**
Applies any [Subdivision Surface modifiers](../../modeling/modifiers/generate/subdivision_surface.md)
before writing to Alembic.
**Use Schema**
Writes polygonal meshes using the "SubD" Alembic schema, rather than the "PolyMesh" schema.
This sets an import option for the program, with which the file is opened,
to apply its form of a non-destructive subdivision.

**Triangulate**
Triangulates the mesh before writing to Alembic. For more detail on the specific option see
the [Triangulate modifier](../../modeling/modifiers/generate/triangulate.md).

### Particle Systems

Section anchor. ^rst-e5f442c5d8ae16a8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/files_import-export_alembic_export-panel-particle-systems.png).
> Figure option: :align: right
Particle Systems options.

Alembic has no support for Particle Systems, in the same way that it does not support armatures.

**Export Hair**
Hair is exported as animated zero-width curves.

**Export Particles**
Particles are exported as animated points.

## Custom Split Normals of Meshes

Section anchor. ^rst-09affb6c2e063158

Blender supports the import and export of [custom normals](../../modeling/meshes/structure.md#^rst-16b24155fe7ed35b) to
Alembic files. As a basic rule of thumb, a completely smooth mesh will be exported without normals
and thus produce the smallest Alembic file. This is reflected in the importer; an Alembic mesh
without normals is loaded as a smooth mesh.

On export, for every mesh:

- If it has *Custom Loop Normals* then the loop normals are exported.
- If one or more polygons are marked flat then loop normals are also exported.
- Otherwise, no normals are exported.

On import, when the Alembic mesh contains:

- Loop normals (`kFacevaryingScope`) are used as custom loop normals.
- Vertex normals (`kVertexScope` or `kVaryingScope`) are convert to loop normals, and handle as above.
- If there are no normals then the mesh is marked as smooth.
- Unsupported normal types (`kConstantScope`, `kUniformScope`, `kUnknownScope`) are handled as *no normals*.

When an imported mesh does not contain normals, the final look can be controlled using the
[Normal's Shading](../../modeling/meshes/structure.md#^rst-eb74db47519453d6).

## Handling Time

Section anchor. ^rst-4b37c7a4c2abe4f8

Unlike Blender and many other applications and file formats, Alembic files don't have any concept of frames.
Alembic works purely with time, and values that are sampled over time. For example,
there is no way to distinguish 30 FPS with 2 samples per frame, and 60 FPS with 1 sample per frame.
This has caused many developers to just
[hard-coded 24 FPS ](https://projects.blender.org/blender/blender/issues/55288)
when reading Alembic files.

Blender uses the current scene frame rate to convert a frame number (in Blender) to a time
in seconds (in Alembic). As a result, you can import an Alembic file that was produced at 120 FPS into
a Blender scene that is 30 FPS and still not see any time stretching.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/alembic.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/import_export/alembic.html)
