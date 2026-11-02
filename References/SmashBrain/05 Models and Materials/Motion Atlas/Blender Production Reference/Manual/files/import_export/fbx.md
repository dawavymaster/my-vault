---
title: "FBX"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/import_export/fbx.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/fbx.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/fbx.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# FBX

Section anchor. ^rst-15e8fc1b832a2ae7

The *FBX* (Filmbox) format is widely used for exchanging 3D data between applications,
especially for animated characters and complex scene data. It is supported by software
such as Autodesk Maya, 3ds Max, Cinema 4D, and game engines like Unity and Unreal Engine.

Blender's FBX importer supports a broad range of FBX features and is designed to be
fast, memory-efficient, and highly compatible with both modern and legacy FBX files.

Reference anchor: `bpy.ops.wm.fbx_import`. ^rst-22f350f46e765df6

## Import

Section anchor. ^rst-72b4a211e9e6fe71

### General

Section anchor. ^rst-1b5e3286c177b338

**Scale**
Value by which to scale the imported objects in relation to the world's origin.

**Custom Properties**
Import user properties as [Custom Properties](../custom_properties.md).

**Enums As Strings**
Store custom property enumeration values as strings.

### Geometry

Section anchor. ^rst-a8edc9848285cc78

**Custom Normals**
Import [custom normals](../../modeling/meshes/structure.md#^rst-16b24155fe7ed35b),
if available (otherwise Blender will compute them).

**Subdivision Data**
Import FBX subdivision information as
[Subdivision Surface Modifiers](../../modeling/modifiers/generate/subdivision_surface.md).

**Vertex Colors**
Import vertex color attributes.

- :None: Do not import color attributes.
- :sRGB: Vertex colors in the file are in sRGB [Color Space](../../glossary/index.md#^rst-cfa5ec2cb224adbe)
- :Linear: Vertex colors in the file are in Linear [Color Space](../../glossary/index.md#^rst-cfa5ec2cb224adbe)

### Materials

Section anchor. ^rst-6d5a601da39ea2fe

**Material Name Collision**
Behavior when the name of an imported material conflicts with an existing material.

- :Make Unique: Import each FBX material as a unique Blender material.
- :Reference Existing: If a material with the same name already exists, reference that instead of importing.

### Animation

Section anchor. ^rst-ab73517eccbb33df

**Offset**
Offset to apply to animation timestamps, in frames.

**Layered Animation Support**
:class: note
Each FBX "take" is imported as a separate [Action](../../animation/actions.md),
with each animated object assigned to its own [Action Slot](../../animation/actions.md#^rst-8be9d41ca67b8fb0).

### Armature

Section anchor. ^rst-b24ed9a6b7660db9

**Ignore Leaf Bones**
Ignore the last bone at the end of each chain (used to mark the length of the previous bone).

## Export

Section anchor. ^rst-4614f5f9af1e1312

To export FBX files use the [FBX Add-on](fbx_legacy.md#^rst-e0de38616a562d2e).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/fbx.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/import_export/fbx.html)
