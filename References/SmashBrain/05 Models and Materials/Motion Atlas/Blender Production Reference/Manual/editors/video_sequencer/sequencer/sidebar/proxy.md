---
title: "Proxy"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/video_sequencer/sequencer/sidebar/proxy.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/sidebar/proxy.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/sidebar/proxy.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Proxy

Section anchor. ^rst-ba4bbdb11f644e60

As projects involve increasingly high-resolution footage,
the performance of the video preview can decrease drastically.
To combat this, Blender can generate proxies -- copies of the original footage stored at a
lower quality and/or resolution -- to maintain a smooth editing experience without
compromising visual fidelity in the end result.

The quickest way to set up proxies for videos is to simply select a
[Proxy Render Size](../../preview/sidebar.md#^rst-039b627fdc55b3be)
in the *View* tab (visible when the editor is in *Preview* or
*Sequencer & Preview* mode). This will automatically enable the selected
proxy resolution in all the strips and start generating the downscaled video files.

You can use the *Proxy* tab if you want to configure proxies in more detail
(or create proxies for image sequences).

## Proxy Settings

Section anchor. ^rst-83b4605380f01e29

**UI reference**
:Panel:     **Sidebar region → Proxy → Proxy Settings**
Contains scene-wide proxy settings.

Reference anchor: `bpy.types.SequenceEditor.proxy_storage`. ^rst-38c724756bc19fa0

**Storage**
How proxies are stored for the project.

- :Per Strip: Each strip can specify where to store its proxies (see below).
- :Project: All proxies are stored in one directory.

Reference anchor: `bpy.types.SequenceEditor.proxy_dir`. ^rst-aebba05fc90c5a8e

**Proxy Directory**
The location to store the proxies for the project.

Reference anchor: `bpy.ops.sequencer.enable_proxies`. ^rst-e2f1aa6bef018942

**Set Selected Strip Proxies**
Shows a pop-over that lets you choose the resolution(s) to generate
and whether to overwrite existing proxy files. Once you confirm with the *Set* button,
your choices are applied to the selected strips. You can view and tweak the
settings for individual strips in the *Strip Proxy & Timecode* panel (see below).

In the *Preview* mode, where the *Proxy* tab is not available,
this is instead done through the menu **View → Proxy → Setup**.

Reference anchor: `bpy.ops.sequencer.rebuild_proxy`. ^rst-127c793f9778e7a9

**Rebuild Proxy and Timecode Indices**
Generates proxies and time indices for the selected strips.

In the *Preview* mode, where the *Proxy* tab is not available,
this is instead done through the menu **View → Proxy → Rebuild**.

Reference anchor: `bpy.types.StripProxy`. ^rst-7f02b1d17663a771

Reference anchor: `bpy.types.MovieStrip.use_proxy`. ^rst-f08adbf40c491002

## Strip Proxy & Timecode

Section anchor. ^rst-a7031e7be92092ec

**UI reference**
:Panel:     **Sidebar region → Proxy & Timecode → Strip Proxy & Timecode**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_video-sequencer_sequencer_sidebar_proxy-panel.png).
> Figure option: :align: right
Contains strip-specific proxy settings. The checkbox in the header can be used to
enable/disable proxy generation.

**Custom Proxy**
**Directory**
By default, all generated proxy videos are stored to
the folder `<path of original footage>/BL_proxy/<clip name>`,
but this can be changed to a custom directory using this option.
**File**
Allows you to use preexisting proxies.

Reference anchor: `bpy.types.StripProxy.build`. ^rst-3dd9a7d249ebef21

**Resolutions**
The resolution(s) of the proxy videos to generate; multiple sizes can be selected.

Reference anchor: `bpy.types.StripProxy.use_overwrite`. ^rst-fe0906da900f8bdc

**Overwrite**
Whether to overwrite existing proxy files or keep them.

Reference anchor: `bpy.types.StripProxy.quality`. ^rst-0c16ea01ecdcd5af

**Quality**
Controls the level of lossy compression applied to the image, expressed as a percentage.
Lossy compression reduces file size by discarding some image data, which may result in a loss of detail.

  - **0%**: Maximum compression, producing the smallest file size but the most noticeable quality loss.
  - **100%**: No compression, preserving full image quality at the cost of a larger file size.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/sidebar/proxy.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/video_sequencer/sequencer/sidebar/proxy.html)
