---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/scene/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/scene/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/scene/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Scenes are a way to organize your work. Each blend-file can contain multiple scenes,
which may share other data such as objects, materials, and collections.

A scene defines the visible objects, camera view, lighting setup,
and render settings that make up a specific part of a project.
For example, a single blend-file may include multiple scenes for different shots,
lighting setups, or stages of a production pipeline.

Scene management and library linking are based on Blender's
[Library and Data System](../../files/index.md).
If you are not familiar with the concepts of data-blocks, linking, and appending,
it is recommended to read that page first.

## Scenes as Assets

Section anchor. ^rst-f183358a489d87fb

Scenes can also be marked and used as [Assets](../../files/asset_libraries/index.md).
This allows them to appear in the [Asset Browser](../../editors/asset_browser.md) for reuse across projects.

Scene assets are a convenient way to manage prebuilt scene templates, lighting rigs, or shot setups.
They store all relevant data (such as cameras, lights, and render settings) and can be dragged into any open Blender
file.

When a scene asset is dragged into another window (except the Asset Browser itself),
Blender performs one of the following actions:

- **Link or Append:** Imports the scene into the current blend-file as a linked or appended data-block.
- **Activate:** Sets the imported (or linked) scene as the *active* one in the window.

Scene assets generate preview images automatically by rendering from the active camera in *Solid View* mode.
For this to work, the scene must contain an active camera.

Typical uses for scene assets include:

- Creating reusable lighting or studio setups.
- Storing shot layouts for multi-shot projects.
- Maintaining consistent render settings across files.
- Building base templates for new projects or departments.

## Scenes in the Video Sequencer

Section anchor. ^rst-185ad168fd8edd0f

Scenes can also be used as [Scene Strips](../../video_editing/edit/montage/strips/scene.md) in the
[Video Sequencer](../../editors/video_sequencer/index.md).
This allows you to composite or edit multiple scenes together in one timeline.

For example, each shot of an animation can be stored in its own scene,
and then combined in a master scene that uses scene strips to sequence them in order.
This workflow is useful for multi-shot projects, trailers,
or layout editing without the need to render intermediate files.

When used as strips, scenes are rendered dynamically during playback or rendering,
and they share the same data-blocks unless they were created as full copies.

## Controls

Section anchor. ^rst-128519e08370a317

**UI reference**
:Menu:      **Topbar → Scene**
You can select and create scenes with the *Scene* data-block menu in the
[Topbar](../../interface/window_system/topbar.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_scene_introduction_menu.png).
> Figure option: :align: right
> Figure option: :alt: Scene data-block menu
Scene data-block menu.

**Scenes**
A list of available scenes in the current blend-file.

**Add**
**New**
Creates an empty scene with default values.
**Copy Settings**
Creates an empty scene but copies render and world settings from the active scene.
**Linked Copy**
Creates a new scene that shares all data with the current one.
The new scene contains links to the same collections, objects, and data-blocks as the original.
Changes made in one scene automatically affect the other, since they reference the same data.
**Full Copy**
Creates a fully independent scene with unique copies of all objects and their data.
This is useful for variations or alternate versions of a scene that should not affect the original.

**Note**
The *Add Scene* options determine which data are copied and which are shared (linked).
Objects reference *Object Data* such as meshes or lights, and scenes can share or duplicate this relationship.

Reference anchor: `bpy.ops.scene.delete`. ^rst-ec74de4209918bbb

**[icon omitted: x] (Delete Scene)**
Deletes the current scene data-block.
Note that Blender always requires at least one scene in a file; you cannot delete the last remaining one.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/scene/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/scene/introduction.html)
