---
title: "Animation Player"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/output/animation_player.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/animation_player.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/animation_player.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.ops.render.play_rendered_anim`. ^rst-343d3268b5621d1c

# Animation Player

Section anchor. ^rst-f475cf25195bc518

**UI reference**
:Menu:      **Topbar → Render → View Animation**
:Shortcut:  **Ctrl-F11**
The animation player is a utility typically used for previewing rendered animations,
supporting all image and video formats also supported by Blender.
This is a convenient way to play back image sequences at the correct frame rate.

Launching the animation player opens a new window,
playing back images or a video located at the render output of the current scene.
You can also drop images or movie files in a running animation player.
It will then restart the player with the new data.

**Tip**
An external player can also be used instead of the one included in Blender.
To do this, select it in the [Preferences](../../editors/preferences/file_paths.md).

## Player Options

Section anchor. ^rst-989172345d96858f

**Ping Pong**
When enabled, playback loops forwards than backwards.
**X/Y Flip**
Flip the image horizontally or vertically.

*Viewing the animation from a different perspective can help you see the animation with "fresh eyes".*

## Hotkeys

Section anchor. ^rst-8e33c43d4814c108

The following table shows the available hotkeys for the animation player.

### Playback
**Table — structured rows**
Table option: :header-rows: 1
**Row 1**
**Column 1:**
Action
**Column 2:**
Hotkey
**Row 2**
**Column 1:**
Start/Pause:
**Column 2:**
**Spacebar**
**Row 3**
**Column 1:**
Start playback (when paused):
**Column 2:**
**Return**
**Row 4**
**Column 1:**
Quit:
**Column 2:**
**Esc**

### Timeline
**Table — structured rows**
Table option: :header-rows: 1
**Row 1**
**Column 1:**
Action
**Column 2:**
Hotkey
**Row 2**
**Column 1:**
Scrub in time:
**Column 2:**
**LMB**
**Row 3**
**Column 1:**
Step back one frame:
**Column 2:**
**Left**
**Row 4**
**Column 1:**
Step forward one frame:
**Column 2:**
**Right**
**Row 5**
**Column 1:**
Step back 10 frames:
**Column 2:**
**Down**
**Row 6**
**Column 1:**
Step forward 10 frames:
**Column 2:**
**Up**
**Row 7**
**Column 1:**
Manual frame stepping:
**Column 2:**
**NumpadPeriod**

### Playback Options
**Table — structured rows**
Table option: :header-rows: 1
**Row 1**
**Column 1:**
Action
**Column 2:**
Hotkey
**Row 2**
**Column 1:**
Backward playback:
**Column 2:**
**Shift-Down**
**Row 3**
**Column 1:**
Forward playback
**Column 2:**
**Shift-Up**
**Row 4**
**Column 1:**
Slow down playback:
**Column 2:**
**NumpadMinus**
**Row 5**
**Column 1:**
Speed up playback:
**Column 2:**
**NumpadPlus**
**Row 6**
**Column 1:**
Toggle looping:
**Column 2:**
**Numpad0**
**Row 7**
**Column 1:**
Toggle frame skipping:
**Column 2:**
**A**
**Row 8**
**Column 1:**
Toggle ping-pong:
**Column 2:**
**P**

### Display
**Table — structured rows**
Table option: :header-rows: 1
**Row 1**
**Column 1:**
Action
**Column 2:**
Hotkey
**Row 2**
**Column 1:**
Toggle Playhead (Indicator):
**Column 2:**
**I**
**Row 3**
**Column 1:**
Flip image on the X axis:
**Column 2:**
**F**
**Row 4**
**Column 1:**
Flip image on the Y axis:
**Column 2:**
**Shift-F**
**Row 5**
**Column 1:**
Hold to show frame numbers:
**Column 2:**
**Shift**
**Row 6**
**Column 1:**
Zoom in:
**Column 2:**
**Ctrl-NumpadPlus**
**Row 7**
**Column 1:**
Zoom out:
**Column 2:**
**Ctrl-NumpadMinus**

### Frame Rate
**Table — structured rows**
Table option: :header-rows: 1
**Row 1**
**Column 1:**
Action
**Column 2:**
Hotkey
**Row 2**
**Column 1:**
60 fps
**Column 2:**
**Numpad1**
**Row 3**
**Column 1:**
50 fps
**Column 2:**
**Numpad2**
**Row 4**
**Column 1:**
30 fps
**Column 2:**
**Numpad3**
**Row 5**
**Column 1:**
25 fps
**Column 2:**
**Numpad4**
**Row 6**
**Column 1:**
24 fps
**Column 2:**
**Shift-Numpad4**
**Row 7**
**Column 1:**
20 fps
**Column 2:**
**Numpad5**
**Row 8**
**Column 1:**
15 fps
**Column 2:**
**Numpad6**
**Row 9**
**Column 1:**
12 fps
**Column 2:**
**Numpad7**
**Row 10**
**Column 1:**
10 fps
**Column 2:**
**Numpad8**
**Row 11**
**Column 1:**
 \ 6 fps
**Column 2:**
**Numpad9**
**Row 12**
**Column 1:**
 \ 5 fps
**Column 2:**
**NumpadSlash**

## Frame Cache

Section anchor. ^rst-b93a91f95ec0e1fe

Image files are cached during playback for faster access.

While loading images is rarely a bottleneck,
there are situations where high resolution images may slow down playback causing frame skipping.

**See also**
[Memory Cache Limit](../../editors/preferences/system.md#^rst-e039d7054e028a31) preference to control this limit,
which may be increased to cache more images during playback.
[command-line-args-animation-playback-options](../../advanced/command_line/arguments.md#^rst-88256c8be4b60ed6) to specify this value when launching from the command line.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/animation_player.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/output/animation_player.html)
