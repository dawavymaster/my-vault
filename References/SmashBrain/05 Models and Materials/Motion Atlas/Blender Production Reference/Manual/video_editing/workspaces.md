---
title: "Video Editing Workspaces"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/workspaces.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/workspaces.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/workspaces.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Video Editing Workspaces

Section anchor. ^rst-ea3670d04d35f936

Blender provides several workspaces for different stages of the video editing workflow.
These workspaces arrange the relevant editors for sequencing footage, compositing effects,
and rendering the final result.

## Compositing

Section anchor. ^rst-9b2d1fec44d45695

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_workspaces_compositing.png).
> Figure option: :align: center
> Figure option: :alt: Compositing workspace.
The Compositing workspace.

The *Compositing* workspace is intended for creating procedural effects for video sequences
using the [Compositor](../compositing/index.md).

It provides a node-based workflow for processing the output of the
[Video Sequencer](index.md), allowing effects such as color adjustments,
blurs, masks, and other image processing operations to be applied to the sequence.

See the [Compositor Strip](edit/montage/strips/compositor.md) and the
[Compositor Modifier](edit/montage/modifiers/compositor.md) for more information
about using the Compositor with the Video Sequencer.

## Rendering

Section anchor. ^rst-4531392ebd86b0af

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_workspaces_rendering.png).
> Figure option: :align: center
> Figure option: :alt: Rendering workspace.
The Rendering workspace.

The *Rendering* workspace is intended for previewing and rendering the final video sequence.

It provides access to the rendered result and output settings used when exporting the sequence.
Before rendering, configure the output resolution, frame range, file format, encoding,
and output path in the [Output Properties](../render/output/properties/index.md).

See [Rendering Animations](../render/output/animation.md) for information about rendering animations and video files.

## Video Editing

Section anchor. ^rst-e00b7ad91dded278

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_workspaces_video-editing.png).
> Figure option: :align: center
> Figure option: :alt: Video Editing workspace.
The Video Editing workspace.

The *Video Editing* workspace is the main workspace for assembling and editing a video sequence.

It contains the [Video Sequencer](index.md) for arranging video, image,
audio, and effect strips along the timeline, together with a preview for viewing the result.

This workspace is typically used for tasks such as trimming and moving strips,
adjusting timing, adding transitions and effects, mixing audio, and organizing the overall edit.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/workspaces.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/workspaces.html)
