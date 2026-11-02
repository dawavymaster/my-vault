---
title: "Mesh Sequence Cache Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/modify/mesh_sequence_cache.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/mesh_sequence_cache.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/mesh_sequence_cache.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Mesh Sequence Cache Modifier
Reference anchor: `bpy.types.MeshSequenceCacheModifier`. ^rst-0da08002ceaf88aa

# Mesh Sequence Cache Modifier

Section anchor. ^rst-c557ef075c487be0

The Mesh Sequence Cache modifier loads data from [Alembic](../../../files/import_export/alembic.md)
and [USD](../../../files/import_export/usd.md) files.
It supports static meshes, but is mostly used to load animated meshes.
Despite its name, this modifier also supports curves. It also handles file sequences,
as well as meshes and curves with varying topology (like the result of fluid simulations).

When importing an [Alembic](../../../files/import_export/alembic.md) or
[USD](../../../files/import_export/usd.md) file,
Mesh Sequence Cache modifiers are automatically added to time-varying meshes.
For time-varying object transforms (so animation of rotation, location, or scale),
the [Transform Cache Constraint](../../../animation/constraints/transform/transform_cache.md#^rst-def7853bd6c64534) is used.
Files other than Alembic or USD, like MDD and PC2 files, can be loaded using
the [Mesh Cache modifier](mesh_cache.md).

## Options

Section anchor. ^rst-413baf9edf874905

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_mesh-sequence-cache_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
**Cache File**
Data-block menu to select the Alembic or USD file.

**File Path**
Path to Alembic or USD file.

**Object Path**
The path to the Alembic or USD object inside the archive or stage.

**Read Data**
Controls which mesh data is imported from the cache file.
You can selectively enable or disable the following:

- :Vertices: Reads vertex positions and (if animated) deformations for each frame.
- :Faces: Imports the mesh's face topology and structure.
- :UV: Loads UVs (texture coordinates) from the cache file.
- :Color: Imports vertex color attributes from the cache file, if present.
- :Attributes: Loads custom attributes (e.g., other data such as creases, custom normals, or generic attributes).

### Time

Section anchor. ^rst-d7e3331cb45d7367

**Sequence**
Whether or not the cache is separated in a series of files.

**Override Frame**
Whether to use a custom frame for looking up data in the cache file,
instead of using the current scene frame.

The *Frame* value is the time to use for looking up the data in the cache file,
or to determine which to use in a file sequence.

**Frame Offset**
Subtracted from the current frame to use for looking up the data in the cache file,
or to determine which file to use in a file sequence.

### Velocity

Section anchor. ^rst-0ca7016c3daaf1f7

**Velocity Attribute**
The name of the Alembic attribute used for generating motion blur data;
by default, this is `.velocities` which is standard for most Alembic files.

**Note: The *Velocity Attribute* option is currently for Alembic files only.**
**Velocity Unit**
Defines how the velocity vectors are interpreted with regard to time.

**:Frame:**
The velocity unit was encoded in frames and does not need to be scaled by scene FPS.
**:Second:**
The velocity unit was encoded in seconds and needs to be scaled by the scene FPS (1 / FPS).

**Note: The *Velocity Unit* option is currently for Alembic files only.**
**Velocity Scale**
Multiplier used to control the magnitude of the velocity vector for time effects such as motion blur.

**Note: The *Velocity Scale* option is currently for Alembic files only.**

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/mesh_sequence_cache.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/modify/mesh_sequence_cache.html)
