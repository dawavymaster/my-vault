---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/layers/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/layers/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/layers/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.ops.scene.view_layer`. ^rst-961e6870455d160c

Reference anchor: `bpy.types.ViewLayer`. ^rst-0f9533ad1b8b97d2

# Introduction

Section anchor. ^rst-47ce73d5d77298bc

View Layers allow you to separate a render into multiple layers, which can then be composited together.
This is useful for rendering scene elements independently—such as characters, lighting variations, or background
elements—without duplicating the entire scene or re-rendering everything after each change.

For example, you can:

- Apply different compositing effects to foreground and background elements.
- Render characters separately from the environment for post-processing.
- Generate multiple lighting passes without modifying the original scene setup.

View Layers also improve performance and flexibility during iteration by letting you re-render only the layers
that have changed.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_view-layers_introduction_collections.png).
View Layers and collections.

Each View Layer references a combination of [Collections](../../scene_layout/collections/introduction.md),
which define the visibility, selectability, and contribution of scene objects in the final render.
Multiple View Layers can use the same or different collections, allowing for tailored layer setups.

## Selecting View Layers

Section anchor. ^rst-1e6939cc3690b6f7

At the top of the *View Layer Properties* tab is a list of all View Layers in the active scene.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_layers_introduction_list.png).
View Layers list.

Reference anchor: `bpy.types.ViewLayer.name`. ^rst-1868989388293b48

**Name**
The name of the active View Layer. Click to edit.

Reference anchor: `bpy.ops.scene.view_layer_add`. ^rst-f2d4c195a9952052

**Add View Layer**
Adds a new View Layer to the scene.

  - **New**: Adds an empty View Layer.
  - **Copy Settings**: Duplicates the current View Layer, including collection visibility and overrides.
  - **Blank**: Adds a new View Layer with all collections disabled.

Reference anchor: `bpy.ops.scene.view_layer_remove`. ^rst-4f91943fe531517b

**Remove View Layer**
Deletes the selected View Layer from the scene.

**Note**
Each scene must contain at least one View Layer.

## Usage

Section anchor. ^rst-d2b0227732647ade

### Visibility Management

Section anchor. ^rst-54e1a373c870eae6

Each [Scene](../../scene_layout/scene/introduction.md) consists of one or more
[Collections](../../scene_layout/collections/collections.md).
Collections can be enabled or disabled per View Layer, allowing you to control what appears in each layer's render.

This makes it easy to separate lighting, characters, props, or effects into their own passes.

Collection visibility for each View Layer can be adjusted in the [Outliner](../../editors/outliner/editing.md#^rst-0523528e205e539b) or [Collection View Layer Properties](../../scene_layout/collections/collections.md#^rst-fa5e93f5fa3c4cfa).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_view-layers_introduction_outliner.png).
View Layer collections in the Outliner.

From the Outliner, you can:

- Enable or disable collections per View Layer.
- Set holdout and indirect-only options (Cycles only).
- Manage what objects contribute to the render or compositing.

### Rendering & Compositing

Section anchor. ^rst-3db138312f611637

When a scene is rendered, each View Layer is available in the
[Compositor](../../compositing/introduction.md) using they [Render Layers Node](../../compositing/types/input/scene/render_layers.md).
This allows you to process each layer independently, combining or adjusting them to create the final output.

Each View Layer can output multiple [Render Passes](passes.md) including:

- Combined (final image)
- Diffuse, Glossy, Transmission components
- Shadow, Mist, Ambient Occlusion
- Cryptomatte and Object/Material/ID Masks
- Data passes like Normal, UV, and Depth

These passes make it possible to perform detailed color grading,
masking, relighting, and other post-processing operations in a non-destructive workflow.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/layers/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/layers/introduction.html)
