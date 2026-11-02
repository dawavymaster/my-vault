---
title: "Sidebar Region"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/clip/sidebar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/clip/sidebar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/clip/sidebar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Sidebar Region

Section anchor. ^rst-77a20c4288c3a928

## Footage

Section anchor. ^rst-76a418fdc7381f69

Reference anchor: `bpy.types.MovieClipProxy`. ^rst-aae2f1ea3581b61b

### Proxy/Timecode

Section anchor. ^rst-451e0802216cdb40

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_clip_sidebar_proxy-panel.png).
> Figure option: :align: right
High-resolution video files can impact Blender's performance, slowing down scrubbing and other operations.
To counter this, you can generate one or more proxies, which are copies of the original footage
stored at a lower resolution and/or quality. These proxies can then be used as a less resource-heavy
stand-in while working on the scene.

**Build Original**
The proxy resolution(s) to generate based on the original, distorted footage.
**Build Undistorted**
The proxy resolution(s) to generate based on the undistorted footage
(that is, with the [Lens settings](../../movie_clip/tracking/clip/sidebar/track/camera.md#^rst-56649c5d4b4cdded) applied
to undo the distortion in the recording).
**Quality**
Controls the level of lossy compression applied to the image, expressed as a percentage.
Lossy compression reduces file size by discarding some image data, which may result in a loss of detail.

  - **0%**: Maximum compression, producing the smallest file size but the most noticeable quality loss.
  - **100%**: No compression, preserving full image quality at the cost of a larger file size.
**Proxy Custom Directory**
By default, proxies are stored to a `BL_proxy` subfolder next to the original file.
Use this option to specify a different location.
**Build Proxy/Timecode**
Generates proxies based on the settings above, as well as timecode files.
Instead of using this button, you can also click
**Clip → Proxy → Rebuild Proxy and Timecode Indices**.
**Proxy Render Size**
Which proxy size to use for display. Depending on the
[Render Undistorted](display/clip_display.md#^rst-276cf8de727f6c0a) setting,
Blender will use either the Original proxy or the Undistorted proxy.

### Footage Settings

Section anchor. ^rst-b2b38642e95320e3

See [Image Settings](../image/image_settings.md).

Reference anchor: `clip-properties-animation`. ^rst-9bcfbb6f41dd8eb7

### Animation

Section anchor. ^rst-27d21277c411b56c

Controls animation data for movie clip properties, including active [Actions](../../animation/actions.md)
and their assigned [Slot](../../animation/actions.md#^rst-8be9d41ca67b8fb0).

See [animation-actions-slots-manual-assign](../../animation/actions.md#^rst-ee6cfb3601c9bdd7) for more information.

## Track

Section anchor. ^rst-74c5ee0a510e1d32

See [Track](../../movie_clip/tracking/clip/sidebar/track/index.md).

## Stabilization

Section anchor. ^rst-ffbb9e5b7b4a26be

See [2D Stabilization](../../movie_clip/tracking/clip/sidebar/stabilization/index.md).

## View

Section anchor. ^rst-99b6e0787caa9abe

Reference anchor: `editors-clip-2d_cursor`. ^rst-91ff1522b0e72b0f

### 2D Cursor

Section anchor. ^rst-c993094401063ce0

The 2D Cursor is the dashed crosshair in the main region. It can be used as a
transformation [pivot point](../3dview/controls/pivot_point/index.md)
by selecting the corresponding option in the editor's header.

Note that the 2D Cursor is only available in Mask mode, not in Tracking mode.

Reference anchor: `bpy.types.SpaceClipEditor.cursor_location`. ^rst-5df215f4f58cc7ae

**Location X, Y**
The relative location of the 2D Cursor, going from (0, 0) for the bottom left
corner to (1, 1) for the top right corner.

You can also position the 2D Cursor by clicking **Shift-RMB**
in (or around) the video.

### Annotations

Section anchor. ^rst-94b1e83813ee58b6

See [Annotations](../../interface/annotate_tool.md).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/clip/sidebar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/clip/sidebar.html)
