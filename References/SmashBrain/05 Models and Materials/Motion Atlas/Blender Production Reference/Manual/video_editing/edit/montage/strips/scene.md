---
title: "Scene Strip"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/scene.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/scene.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/scene.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.SceneStrip`. ^rst-72b4f98248c784ef

# Scene Strip

Section anchor. ^rst-4d9dcbffaa1796ab

Scene strips are a way to insert the render output of another scene into your sequence.
Instead of rendering out a video, then inserting the video file, you can insert the scene directly.

The strip length will be determined based on the animation settings in that scene.

**Note**
Scene strips cannot be used to reference the sequence's own scene; a secondary scene must be used instead.

## Adding Scene Strips

Section anchor. ^rst-dbe6c1013508214f

Existing scenes can be added from the **Add → Scene → "Scene Name"**.
Additionally, any scene asset in the current file or in an [Asset Library](../../../../files/asset_libraries/introduction.md)
will also show up in the **Add → Scene**. If a scene asset is assigned to a [Catalog](../../../../files/asset_libraries/catalogs.md), the catalog hierarchy will show up as a sub-menu. When adding a scene asset as a
strip, the scene is always appended/duplicated.

New scenes can also be created directly from the add menu with **Add → Scene → Empty Scene**.

### Options
**Start Frame**
The first frame to start the scene strip.
**Channel**
The channel to place the strip in.
**Replace Selection**
Replace the active strip with the new scene strip.

When creating a new scene you have the following options:

**Type**
How the new scene is created.

- :New: Add new Strip with a new empty Scene with default settings.
- :Copy Settings: Add a new Strip, with an empty scene, and copy settings from the current scene.
- :Linked Copy: Add a Strip and link in the collections from the current scene (shallow copy).
- :Full Copy: Add a Strip and make a full copy of the current scene.

## Options

Section anchor. ^rst-ed58d13783a661b2

**Scene**
A [ui-data-block](../../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) to select or create the scene to render from.

**View Layer**
[View Layer](../../../../render/layers/introduction.md#^rst-0f9533ad1b8b97d2) from the selected scene used for rendering.

**Input**
Input type to use for the Scene strip.

**:Camera:**
Use the Scene's 3D camera as input.
**:Sequencer:**
Use the scene's Sequencer timeline as input, allowing one scene to reuse
another scene's edit (instead of taking the render output from the scene).

This is similar to how [Meta Strips](../meta.md) work,
with the added advantage of supporting multiple instances of the same data.

**Camera**
This can be used to override the scene's camera with any other object.

It is useful to support switching views within a single scene.

**Show**
**Annotations**
Shows [Annotations](../../../../interface/annotate_tool.md) while in non-render
[Preview Shading Modes](../../../../editors/video_sequencer/preview/sidebar.md#^rst-ba28dfb9550d62b4)
i.e. *Solid* or *Wireframe* mode.
**Transparent**
Creates a transparent background.
This is useful for doing overlays like rendering out Grease Pencil films via the Sequencer.

### Sound

Section anchor. ^rst-dd2edf7a437dd142

Reference anchor: `bpy.types.SceneStrip.volume`. ^rst-b42823c01ee92da5

**Strip Volume**
Volume of the audio taken from the chosen scene.

## Limitations

Section anchor. ^rst-90f99d3d0fa25660

Scene strips do not render individual [Render Passes](../../../../render/layers/passes.md);
only the *Combined* render pass will be used.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/scene.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/scene.html)
