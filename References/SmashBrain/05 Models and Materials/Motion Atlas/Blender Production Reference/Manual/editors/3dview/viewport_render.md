---
title: "Viewport Render"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/viewport_render.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/viewport_render.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/viewport_render.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Viewport Render

Section anchor. ^rst-e389d4d231265fd4

Viewport rendering lets you create quick preview renders from the current viewpoint
(rather than from the active camera, as would be the case with a regular render).

You can use *Viewport Render* to render both images and animations.

Below is a comparison between the Viewport render and a final render using
the Cycles Renderer.

**Table: Model by © 2016 pokedstudio.com — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_viewport-render_example-workbench-render.jpg).
> Figure option: :width: 320px
Viewport render using Solid Mode.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_viewport-render_example-eevee-render.jpg).
> Figure option: :width: 320px
Viewport render using Material Preview Mode.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_viewport-render_example-cycles-render.jpg).
> Figure option: :width: 320px
Full render.

**Note**
Viewport rendering only works for the Workbench and EEVEE render engines.
It's not supported for Cycles.

**Tip**
Disable overlays to get a render without "clutter" like rigs, empties and so on.

## Settings

Section anchor. ^rst-05bcc1c470c7a9ae

For the most part, *Viewport Render* uses the current viewport settings.
Some settings are located in the properties of the render engine
that is used to render the view.

Solid mode uses the render settings of Workbench;
Material Preview mode uses the render settings of EEVEE.

Additionally, some output settings are used too:

- Resolution
- Aspect
- Output path
- File format

## Rendering

Section anchor. ^rst-4851432086462273

Activating *Viewport Render* will render from the current active view.
This means that if you are not in an active camera view,
a virtual camera is used to match the current perspective.
To get an image from the camera point of view,
enter the active camera view with **Numpad0**.

As with a normal render, you can abort it with **Esc**.

Reference anchor: `bpy.ops.render.opengl`. ^rst-2a45594346385d20

**Render a Still Image**
To render a still image, use **3D Viewport → View → Render Viewport Preview**.
**Render an Animation**
To render an animation, use **3D Viewport → View → Render Playblast**.
**Render Keyframes**
To render an animation, but only those frames that have a keyframe, use
**3D Viewport → View → Render Playblast on Keyframes**. This only renders those frames for which
the selected objects have an animation key. The other frames are still written to the output, but will simply
repeat the last-rendered frame.

For example, when a six-frame animation is rendered, and the selected objects have a key on frames 3 and 5, the
following frames will be output:

1. The 1st frame is always rendered.
1. The 1st frame is repeated because there is no key on this frame.
1. The 3rd frame is rendered.
1. The 3rd frame is repeated because there is no key on this frame.
1. The 5th frame is rendered.
1. The 5th frame is repeated because there is no key on this frame.

**Tip**
You can limit the viewport render to a particular region with
[Render Regions](navigate/regions.md#^rst-a2de2ac5f8bb6b54).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/viewport_render.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/viewport_render.html)
