---
title: "Sidebar"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/sidebar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/sidebar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/sidebar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Sidebar

Section anchor. ^rst-1880f09df49a5375

## View

Section anchor. ^rst-04309b2deb384e6d

**UI reference**
:Panel:     **Sidebar region → View**
Reference anchor: `bpy.types.SpaceNodeEditor.show_backdrop`. ^rst-75220d8ec8f1a9fb

### Backdrop

Section anchor. ^rst-8b3f5bd76d6d7a9b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_sidebar_view.png).
> Figure option: :width: 200px
> Figure option: :align: right
Backdrop panel.

The backdrop displays the output of a *Viewer* node behind the node editor in the Compositor.
For example, pressing **Shift-Ctrl-LMB** on an Image node displays a preview of the image,
while pressing it on a Mix node shows the result of the mixing operation.

The backdrop can be toggled by enabling the checkbox in the *Backdrop* panel header
or by clicking the *Backdrop* button in the Compositor header.

The backdrop is useful for visually evaluating node results while editing,
allowing direct comparison between the node graph and its output.

Reference anchor: `bpy.types.SpaceNodeEditor.backdrop_channels`. ^rst-4f128e94a89fad45

**Channels**
Specifies which color channels of the backdrop image are displayed.

Reference anchor: `bpy.types.SpaceNodeEditor.backdrop_zoom`. ^rst-64c5dbaeb3049e87

**Zoom **Alt-V**, **V****
Adjusts the display size of the backdrop image.

Reference anchor: `bpy.types.SpaceNodeEditor.backdrop_offset`. ^rst-a557a1c5573cb5c4

**Offset X, Y**
Offsets the backdrop image in screen space.

Reference anchor: `bpy.ops.node.backimage_move`. ^rst-00148be7c7948349

**Move **Alt-MMB****
Interactively moves the backdrop image.

Reference anchor: `bpy.ops.node.backimage_fit`. ^rst-dca2323439792b89

**Fit**
Scales the backdrop image to fit the Compositor view.

## Options

Section anchor. ^rst-895e94fb0e7cd101

**UI reference**
:Panel:     **Sidebar region → Options**
### Performance

Section anchor. ^rst-19ae1a807748fc28

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_sidebar_options.png).
> Figure option: :width: 200px
> Figure option: :align: right
Performance panel.

This panel helps you tweak the performance of the Compositor.

> **Included source material:** [Performance](../render/eevee/render_settings/performance.md). Content remains in that linked source-shaped page; inclusion boundaries/options below are retained.
> Include option: :start-after: .. --- copy below this line ---
> Include option: :end-before: .. --- end copy above this line - compositor sidebar ---
Reference anchor: `bpy.types.RenderSettings.use_compositor_frames_cache`. ^rst-7b31bd5d4a215723

**Cache -- Frames**
Cache the results of the interactive compositor across multiple frames to
improve playback performance when revisiting previously evaluated frames.

Cached frames can be displayed in the Timeline by enabling
[bpy.types.SpaceDopeSheetEditor.show_cache](../editors/dope_sheet/navigating.md#^rst-f63a7d32a08c3377).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/sidebar.rst#L93).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/sidebar.rst#L94).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/sidebar.rst#L96).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/sidebar.rst#L97).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/sidebar.rst#L98).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/sidebar.rst#L99).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/sidebar.rst#L100).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/sidebar.rst#L101).

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/sidebar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/sidebar.html)
