---
title: "Transform Cache Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/transform/transform_cache.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/transform_cache.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/transform_cache.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Transform Cache Constraint
Reference anchor: `bpy.types.TransformCacheConstraint`. ^rst-def7853bd6c64534

# Transform Cache Constraint

Section anchor. ^rst-51265c9e09163cc1

The *Transform Cache Constraint* streams an animation from an
[Alembic](../../../files/import_export/alembic.md) or [USD](../../../files/import_export/usd.md)
file. For example, it can apply a baked rigid body simulation to an object.

The constraint is automatically added when importing such a file. However, it only applies
to transforms (location/rotation/scale of the whole object). For animations that cause
deformation, the [Mesh Sequence Cache Modifier](../../../modeling/modifiers/modify/mesh_sequence_cache.md) is used instead.

## Options

Section anchor. ^rst-d1f53f98dfb7a676

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_transform-cache_panel.png).
Transform Cache Constraint.

**Cache File**
Data-block menu to select the Alembic or USD file.

**File Path**
Path to the Alembic or USD file.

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

**Manual Scale**
Value by which to enlarge or shrink the object with respect to the world's origin.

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
**Object Path**
The path to the Alembic or USD object inside the archive or stage.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the object.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/transform_cache.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/transform/transform_cache.html)
