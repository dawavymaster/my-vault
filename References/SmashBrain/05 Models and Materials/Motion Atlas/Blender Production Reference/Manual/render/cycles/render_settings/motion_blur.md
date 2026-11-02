---
title: "Motion Blur"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/render_settings/motion_blur.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/motion_blur.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/motion_blur.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.RenderSettings.use_motion_blur`. ^rst-fd731c6de5e6dfe6

# Motion Blur

Section anchor. ^rst-1ce7f06740161cd8

**UI reference**
:Panel:     **Render → Motion Blur**
Blender's animations are by default rendered as a sequence of *perfectly still* images.
While great for stop-motion and time-lapses, this is unrealistic, since fast-moving
objects do appear to be blurred in the direction of motion,
both in a movie frame and in a photograph from a real-world camera.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_render-settings_motion-blur_example-cubes.jpg).
Motion blur example.
([blend-file ](https://archive.blender.org/wiki/2015/uploads/0/03/Blender2.65_motion_blur.blend))

Reference anchor: `bpy.types.RenderSettings.motion_blur_position`. ^rst-4d3f10349fcb83db

**Position**
Controls at what point the shutter opens in relation to the current frame.

- :Start on Frame: Shutter is starting to open at the current frame.
- :Center on Frame: Shutter is fully opened at the current frame.
- :End on Frame: Shutter is fully closed at the current frame.

Reference anchor: `bpy.types.RenderSettings.motion_blur_shutter`. ^rst-8bf5ee5e1f3539ea

**Shutter**
Time (in frames) between when the shutter starts to open and fully closed.
For example, shutter time 1.0 blurs over the length of 1 frame.

Reference anchor: `bpy.types.CyclesRenderSettings.rolling_shutter_type`. ^rst-e855f5ff8e30794a

**Rolling Shutter**
Creates a [Rolling Shutter](../../../glossary/index.md#^rst-3abf2580124e9b84) effect.

- :None: No rolling shutter effect.
- :Top-Bottom: Renders rolling shutter from the top of the image to the bottom.

Reference anchor: `bpy.types.CyclesRenderSettings.rolling_shutter_duration`. ^rst-1f1a6c4659d91699

**Rolling Shutter Duration**
Controls balance between pure rolling shutter effect (if the value is zero)
and pure motion blur effect (if the value is one).

**Note**
If there are particles or other physics system in a scene,
be sure to bake them before rendering,
otherwise you might not get correct or consistent motion blur.

**See also**
Each object has its own settings to control motion blur.
These options can be found in the Object tab of the Properties.
See [object setting](../object_settings/object_data.md#^rst-9e744ad00d89d498) for more information.

Reference anchor: `bpy.ops.render.shutter_curve_preset`. ^rst-e72ae1d00b820534

## Shutter Curve

Section anchor. ^rst-fbea49fd666a9a7b

Curve defining how the shutter opens and closes.
The X axis is time, Y values of 0 mean fully closed shutter, Y values of 1 mean fully opened shutter.
The default mapping is set to when shutter opens and closes instantly.

## Limitations

Section anchor. ^rst-444c4445b8f28baf

- Camera motion blur does not work for [Orthographic Cameras](../../cameras.md).
- Motion blur does not take into account the movement of [Lights](../../lights/light_object.md)
in world coordinates, which means lights are essentially stationary during rendering of this frame,
and moving the camera together with lights will wrongly produce motion blur.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/motion_blur.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/render_settings/motion_blur.html)
