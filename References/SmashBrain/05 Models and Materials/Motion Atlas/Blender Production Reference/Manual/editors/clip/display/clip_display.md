---
title: "Clip Display"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/clip/display/clip_display.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/clip/display/clip_display.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/clip/display/clip_display.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `clip-editor-clip-display-label`. ^rst-3660342a6bf93fd2

# Clip Display

Section anchor. ^rst-583a31dfac682022

This pop-over contains various display settings for both Tracking mode and Mask mode.

Reference anchor: `bpy.types.SpaceClipEditor.show_red_channel`. ^rst-475b39b1ed2b4cf1

Reference anchor: `bpy.types.SpaceClipEditor.show_green_channel`. ^rst-8fd3fdd75e4279f4

Reference anchor: `bpy.types.SpaceClipEditor.show_blue_channel`. ^rst-b75f9a89ad12679f

**R, G, B**
Controls the color channels used for the frame preview. The tracking algorithm works with grayscale images,
and with these options, you can check which combination of enabled and disabled channels will yield
the best contrast and the least noise.

Note that this only affects the preview. To select which channels to use for the actual tracking,
use the [Track tab in the Toolbar](../../../movie_clip/tracking/clip/toolbar/track.md) to set a default
for newly created markers, or the [Track tab in the Sidebar](../../../movie_clip/tracking/clip/sidebar/track/track.md)
to configure existing markers.

Reference anchor: `bpy.types.SpaceClipEditor.use_grayscale_preview`. ^rst-c7213a427e64272d

**Grayscale Preview (B/W)**
Shows the whole frame as a grayscale image.

Reference anchor: `bpy.types.SpaceClipEditor.use_mute_footage`. ^rst-015830a1abac37cf

**[icon omitted: hide_off] Mute Footage **Ctrl-H****
Hides the movie clip and displays a black image instead.
This helps to find markers that are tracked inaccurately or not at all.

Reference anchor: `bpy.types.MovieClipUser.use_render_undistorted`. ^rst-276cf8de727f6c0a

**Render Undistorted**
Applies the [Lens settings](../../../movie_clip/tracking/clip/sidebar/track/camera.md#^rst-56649c5d4b4cdded) to the
video preview to undo lens distortion. Does not change the footage itself.

Reference anchor: `bpy.types.SpaceClipEditor.show_stable`. ^rst-33e89a53469f0138

**Show Stable**
Applies the [2D stabilization](../../../movie_clip/tracking/clip/sidebar/stabilization/introduction.md)
settings to the video preview. Does not change the footage itself.

Reference anchor: `bpy.types.SpaceClipEditor.show_grid`. ^rst-493bd41ff1ac5699

**Grid**
Displays a grid which is originally orthographic, but is distorted by the Lens settings.
This can be used for manual calibration: the distorted grid lines should match lines
in the footage that are meant to be straight.

Reference anchor: `bpy.types.SpaceClipEditor.use_manual_calibration`. ^rst-97f8e3eed4102e66

**Calibration**
Applies the Lens settings to annotation strokes.
Like the Grid, this option also helps to perform manual calibration.

Reference anchor: `bpy.types.MovieClip.display_aspect`. ^rst-e0d1e961073b8bf8

**Display Aspect Ratio**
Changes the aspect ratio for displaying only. It does not affect the tracking or solving process.

## Marker Display

Section anchor. ^rst-2fdd395571609804

Determines how markers are displayed in the editor.

**Pattern**
Whether to show the pattern areas of tracks. Can be used to reduce clutter and
check how good tracking is.

**Search **Alt-S****
Whether to show the search areas of *selected* tracks. Can be used to reduce clutter and
check how good tracking is.

**Path**
Shows past (red) and future (blue) positions of tracks relative to the current frame,
visualizing how they move. This makes it easier to spot irregularities.

**Length**
Length (in frames) of the *Path*.

**Show Disabled **Alt-D****
When unchecked, hides the tracks that are disabled on the current frame
(except for the active track, i.e. the one that was selected last).
This helps to make the view more clear and see if the tracking is accurate enough.

**Info**
Displays the name and status of each selected track.
The status can be "keyframed," "tracked," "disabled" and so on.

3D Markers
Shows the result of [solving](../../../movie_clip/tracking/clip/toolbar/solve.md) the
markers' 3D locations based on their 2D movement. Each 3D location is projected
back to the movie clip and displayed as a small point, which is colored green if
it's close to the original 2D marker (meaning a good solve) or red if it's far away
(meaning it needs to be tweaked).

**Display Thin**
By default, marker areas are displayed as bright boxes with a black outline.
This option displays them using thin dashed lines instead.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/clip/display/clip_display.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/clip/display/clip_display.html)
