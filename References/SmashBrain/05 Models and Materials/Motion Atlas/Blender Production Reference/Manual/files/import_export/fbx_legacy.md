---
title: "FBX (Legacy)"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/import_export/fbx_legacy.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/fbx_legacy.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/fbx_legacy.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# FBX (Legacy)

Section anchor. ^rst-f60b0586a35d263d

The *FBX* (Filmbox) format is widely used for exchanging 3D data between applications,
especially for animated characters and complex scene data. It is supported by software
such as Autodesk Maya, 3ds Max, Cinema 4D, and game engines like Unity and Unreal Engine.

The exporter can bake mesh modifiers and animation into the FBX so the final result looks the same as in Blender.

**Note**
- Bones would need to get a correction to their orientation
(FBX bones seem to be -X aligned, Blender's are Y aligned),
this does not affect skinning or animation, but imported bones in other applications will look wrong.
- Animations (FBX AnimStacks, Blender actions) **are not linked** to their object,
because there is no real way to know which stack to use as 'active' action for a given object, mesh or bone.
This may be enhanced to be smarter in the future, but it's not really considered urgent,
so for now you'll have to link actions to objects manually.
- Armature instances **are not supported**.

**Note**
- Bones' orientation importing is complex, you may have to play a bit with
related settings until you get the expected results.
- Animation support is minimal currently, we read all curves as if they were 'baked' ones
(i.e. a set of close keyframes with linear interpolation).
- Imported actions are linked to their related object, bone or shape key, on a 'first one wins' basis.
If you export a set of them for a single object, you'll have to reassign them yourself.

**Note: Saving Just Animations**
The FBX file format supports files that only contain takes.
It is up to you to keep track of which animation belongs to which model.
The animation that will be exported is the currently selected action within the Action editor.
To reduce the file size, turn off the exporting of any parts you do not want and disable *All Actions*.
For armature animations typically you just leave the armature enabled which is necessary for
that type of animation. Reducing what is output makes the export and future import much faster.
Normally each action will have its own name but the current or
only take can be forced to be named "Default Take". Typically, this option can remain off.

**Note**
Blender now only supports complex node-based shading.
FBX having a fixed pipeline-like support of materials, this importer / exporter converts between them.

## Import (Legacy)

Section anchor. ^rst-d6c91bf11dd2fd91

**UI reference**
:Menu:      **File → Import → FBX (.fbx) (Legacy)**
**Important**
The functionality of this importer is deprecated,
use the new [FBX Importer](fbx.md#^rst-22f350f46e765df6) instead.

### Include

Section anchor. ^rst-9993026f8d3e116d

**Import Normals**
**Todo: Add this information.**
**Import Subdivision Surface**
Import FBX subdivision information as subdivision surface modifiers.
**Import User Properties**
Import user properties as custom properties.
**Import Enums as Strings**
Store custom property enumeration values as strings.
**Image Search**
**Todo: Add this information.**
### Transform

Section anchor. ^rst-cdbed4b63e6ed56f

**Scale**
Value by which to scale the imported objects in relation to the world's origin.
**Decal Offset**
**Todo: Add this information.**
**Manual Orientation**
**Todo: Add this information.**
**Forward / Up Axis.. todo:: Add this information.**
Since many applications use a different axis for 'Up', these are axis conversion for these settings,
Forward and Up axes -- By mapping these to different axes you can convert rotations
between applications default up and forward axes.

Blender uses Y Forward, Z Up (since the front view looks along the +Y direction).
For example, it's common for applications to use Y as the up axis, in that case -Z Forward, Y Up is needed.

**Apply Transform**
Bake space transform into object data, avoids getting unwanted rotations
to objects when target space is not aligned with Blender's space.

**Warning**
Experimental option, use at own risk, known to be broken with armatures/animations.

**Use Pre/Post Rotation**
**Todo: Add this information.**
### Materials

Section anchor. ^rst-94bdfa3ea5175093

**Material Name Collision**
Behavior when the name of an imported material conflicts with an existing material.

- :Make Unique: Import each FBX material as a unique Blender material.
- :Reference Existing: If a material with the same name already exists, reference that instead of importing.

### Animation

Section anchor. ^rst-1a87d64e931538fd

**Animation Offset**
Offset to apply to animation timestamps, in frames.

### Armature

Section anchor. ^rst-6b5c1e137896e805

**Ignore Leaf Bones**
Ignore the last bone at the end of each chain (used to mark the length of the previous bone).
**Force Connect Children**
**Todo: Add this information.**
**Automatic Bone Orientation**
**Todo: Add this information.**
**Primary/Secondary Bone Axis**
**Todo: Add this information.**
Reference anchor: `bpy.ops.export_scene.fbx`. ^rst-e0de38616a562d2e

## Export

Section anchor. ^rst-778cf7d4b043d2e4

**UI reference**
:Menu:      **File → Export → FBX (.fbx)**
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

**Embed Textures**
**Todo: Add this information.**
**Batch Mode**
When enabled, export each group or scene to a file.

**Group/Scene**
Choose whether to batch export groups or scenes to files.
Note, when Group/Scene is enabled, you cannot use the animation option *Current Action*
since it uses scene data and groups are not attached to any scenes.
Also note, when Group/Scene is enabled you must include the armature objects
in the group for animated actions to work.
**Batch Own Directory**
When enabled, each file is exported into its own directory,
this is useful when using the *Copy Images* option. So each directory contains
one model with all the images it uses. Note, this requires a full Python installation.
If you do not have a full Python installation, this button will not be shown.

### Include

Section anchor. ^rst-b602113284a006de

**Selected Objects**
Only export the selected objects. Otherwise export all objects in the scene.
Note, this does not apply when batch exporting.
**Active Collection**
**Todo: Add this information.**
**Object Types**
Enable/Disable exporting of respective object types.
**Custom Properties**
**Todo: Add this information.**
### Transform

Section anchor. ^rst-827c5ad24f1c5a4b

**Scale**
Scale the exported data by this value. 10 is the default
because this fits best with the scale most applications import FBX to.
**Apply Scaling**
**Todo: Add this information.**
**Forward / Up**
Since many applications use a different axis for 'Up', these are axis conversions for Forward and
Up axes -- By mapping these to different axes you can convert rotations between applications
default up and forward axes.

Blender uses Y Forward, Z Up (since the front view looks along the +Y direction).
For example, it's common for applications to use Y as the up axis, in that case -Z Forward, Y Up is needed.
**Apply Unit**
**Todo: Add this information.**
**Apply Transform**
Applies object *Location*, *Rotation*, and *Scale* to the mesh before export, writing vertices in world space.
When disabled, vertices are exported in local object space without applying transforms.
See [bpy.ops.object.transform_apply](../../scene_layout/object/editing/apply.md#^rst-ea468725f30de0fb) for more information on applying transforms.

### Geometry

Section anchor. ^rst-27d17b00f266b15d

**Smoothing**
Export smoothing information.

If the importer supports custom split normals, using *Normals Only* is generally the most accurate.

- :Normals Only: Export only custom split normals, without writing any face or edge smoothing flags.
- :Face: Export smoothing using the face smoothing flags (Blender's "smooth" shading per face).
- :Edge: Export smoothing using edge sharpness. Sharp edges are used to define smoothing boundaries.
**:Smoothing Groups:**
Write face smoothing groups,
which defines shading by grouping faces together—faces in the same group are shaded smoothly,
while faces in different groups create hard edges.
Useful for preserving shading in applications that rely on this method.
**Export Subdivision Surface**
**Todo: Add this information.**
**Apply Modifiers**
Export objects using the evaluated mesh, meaning the resulting mesh after all
[Modifiers](../../modeling/modifiers/index.md) have been calculated.
**Loose Edges**
**Todo: Add this information.**
**Triangulate Faces**
Convert all faces to triangles.
This also causes shared meshes on linked objects to become independent copies.
Useful for applications that cannot handle non-triangle faces and/or shared meshes.
**Tangent Space**
**Todo: Add this information.**
### Armatures

Section anchor. ^rst-6454bba6f8297dc7

**Primary/Secondary Bone Axis**
**Todo: Add this information.**
**Armature FBXNode Type**
**Todo: Add this information.**
**Only Deform Bones**
**Todo: Add this information.**
**Add Leaf Bones**
**Todo: Add this information.**
### Bake Animation

Section anchor. ^rst-ea63c96b02760d07

**Todo: Add this information.**
**Key All Bones**
**Todo: Add this information.**
**NLA Strips**
**Todo: Add this information.**
**All Actions**
Export all actions compatible with the selected armatures
start/end times which are derived from the keyframe range of each action.
When disabled only the currently assigned action is exported.
**Force Start/End Keying**
**Todo: Add this information.**
**Sampling Rate**
**Todo: Add this information.**
**Simplify**
**Todo: Add this information.**
## Compatibility

Section anchor. ^rst-9756e7e40c1c9fa8

### Import

Section anchor. ^rst-79cbab92b38c4b45

Note that the importer is a new addition and lacks many features the exporter supports.

- binary FBX files only.
- Version 7.1 or newer.

#### Missing

Section anchor. ^rst-b3a73227e7a0321f

- Mesh: shape keys.

### Export

Section anchor. ^rst-75aa86da9706f014

NURBS surfaces, text3D and metaballs are converted to meshes at export time.

#### Missing

Section anchor. ^rst-ccb65b1e7b178cea

Some of the following features are missing because they
are not supported by the FBX format, others may be added later.

- Object instancing -- exported objects do not share data,
instanced objects will each be written with their own data.
- Material textures
- Vertex shape keys -- FBX supports them but this exporter does not write them yet.
- Animated fluid simulation -- FBX does not support this kind of animation.
You can however use the OBJ exporter to write a sequence of files.
- Constraints -- The result of using constraints is exported as a keyframe animation
however the constraints themselves are not saved in the FBX.
- Instanced objects -- At the moment instanced objects are only written in static scenes
(when animation is disabled).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/fbx_legacy.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/import_export/fbx_legacy.html)
