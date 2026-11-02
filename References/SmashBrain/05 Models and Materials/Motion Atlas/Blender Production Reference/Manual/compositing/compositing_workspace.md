---
title: "Compositing Workspace"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/compositing_workspace.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositing_workspace.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositing_workspace.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Compositing Workspace

Section anchor. ^rst-9d12a62f963894e0

The default *Compositing* [workspace](../interface/window_system/workspaces.md)
is designed to provide an efficient layout for building and previewing compositing node setups.

It arranges commonly used editors so that node editing, visual feedback,
and animation control are available at the same time.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/workspace_compositing.png).
The default *Compositing* workspace.

## Image Editor

Section anchor. ^rst-116af71cb3dafd8c

At the top of the workspace is a large Image Editor, typically set to display
the output of a [Viewer node](types/output/viewer.md).
This provides immediate visual feedback of the current compositing result
as nodes are edited or adjusted.

The Image Editor can be switched to other image sources if needed,
but by default it is optimized for previewing the compositor output.
See [Image Editor](../editors/image/index.md) for more details.

## Properties Editor

Section anchor. ^rst-cc08ec23359d71a6

To the right of the Image Editor is the Properties Editor.
This editor provides access to settings that influence compositing, such as
render settings, color management, and output options.

Relevant panels include:

- [Color Management](../render/color_management/index.md)
- [Output Properties](../render/output/properties/index.md)

See [Properties Editor](../editors/properties_editor.md) for a full overview.

## Compositor

Section anchor. ^rst-2f601349ea56b0b8

Below the Image Editor is the Compositor editor, where node trees are created
and edited.
See [Compositor](index.md) for an introduction to node-based compositing.

The Compositor includes an [Asset Shelf](../interface/window_system/regions.md#^rst-4ae633f2a64f9d9e),
which allows compositing node group assets to be quickly dragged and dropped
into the node tree.
This makes it easy to reuse common effects, utilities, and production-ready node groups.

## Timeline

Section anchor. ^rst-a83a3c9e5f57f308

At the bottom of the workspace is the Timeline.
It allows scrubbing through frames, controlling playback,
and animating values that affect the compositing process.

This is especially useful when compositing image sequences or video,
or when animating node parameters.
See [Timeline](../editors/timeline.md) for more information.

Together, these editors form a workflow-focused layout that supports
interactive compositing, asset reuse, and time-based effects.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositing_workspace.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/compositing_workspace.html)
