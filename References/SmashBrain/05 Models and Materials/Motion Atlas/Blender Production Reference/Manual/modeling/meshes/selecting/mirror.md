---
title: "Select Mirror"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/selecting/mirror.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/mirror.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/mirror.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.select_mirror`. ^rst-e708ecd9317af8d4

# Select Mirror

Section anchor. ^rst-77916195f5eb6df7

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Mirror**
:Shortcut:  **Shift-Ctrl-M**
Flips the selection to the opposite side of the mesh.

## Options

Section anchor. ^rst-c49407a0e5fe10be

**Axis**
The local axis around which to mirror. The mesh's [origin](../../../scene_layout/object/origin.md)
is used as the centerpoint.

**Extend**
Add to the selection instead of replacing it.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_mirror_extend.png).
From left to right: initial selection -- mirrored around the X axis -- with Extend.

It's possible to select multiple axes by holding **Shift**. If *Extend* is disabled,
this will mirror once across the combination of all the axes. If *Extend* is enabled,
this will mirror across each possible combination of the axes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_mirror_axis-xz-extend.png).
From left to right: initial selection -- mirrored around the X and Z axes -- with Extend.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/mirror.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/selecting/mirror.html)
