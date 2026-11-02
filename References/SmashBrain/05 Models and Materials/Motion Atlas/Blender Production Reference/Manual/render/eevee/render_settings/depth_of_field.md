---
title: "Depth of Field"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/render_settings/depth_of_field.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/depth_of_field.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/depth_of_field.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.SceneEEVEE.bokeh`. ^rst-77b9d35ae4fa9941

# Depth of Field

Section anchor. ^rst-60570e9e4eec0e51

To render a scene, EEVEE uses a pinhole camera model which produces
a perfectly focused image of the scene. For an enhanced realism, EEVEE can simulate
the optical [Depth of Field](../../../glossary/index.md#^rst-928a1bd64a119d91) using a post-process filter, and a sample-based method.
The optical settings are located in the [camera settings](../../cameras.md) properties.
Whereas the quality of the effect can be controlled by the settings found in the present section.

**Note**
In the 3D Viewport, depth of field only works while in Camera View.

The post-process method is computed in two passes.
The first pass is using a blur that fails to produce quality bokeh for highlights but works for the general case.
Followed by a second pass which is sprite-based and improves only the quality of very bright highlights.
That is because it is too slow to be applied on every part of the image.
So it just includes very bright isolated parts of the image such that are different from their surroundings.
Which pixels are being processed by second pass can be control with
the *Sprite Threshold* and *Neighbor Rejection* options.

Secondly the sample-based method works by randomizing the camera position for every sample.
It is more accurate but needs many samples to achieve a smooth result.
Accordingly the post-process blurring radius is scaled down to remove undersampling.
Yet some scenes might still need more post-process blur in order to remove the noticeable sample pattern.
This is exactly what the *Overblur* option does, but it will also reduce the bokeh shape sharpness.

**UI reference**
:Panel:     **Render → Depth of Field**
**Max Size**
Maximum size in pixels of the depth of field post-process effect (lower is faster).
A value of 0 will disable the post-process effect but not the sample-based method.

**Sprite Threshold**
Minimum brightness a pixel needs to have to be considered by the sprite-based depth of field.
Higher values will improve the performance but will also reduce the quality of highlights.
Brightness is in the scene's referred color space.

**Neighbor Rejection**
Maximum intensity to consider when doing sprite neighborhood rejection.
This should be set to a brightness value above which there is
small visual differences to be noticeable after color management.
Lower values will improve the performance but will also reduce the quality of highlights.
Brightness is in the scene's referred color space.

Reference anchor: `bpy.types.SceneEEVEE.use_bokeh_jittered`. ^rst-f39b01b5f7538f8d

**Jitter Camera**
Randomize the camera position for every scene render sample to increase precision.
Enabling this option can change the scene's actual sample count.

**Note**
Be aware that the actual sample count can grow quite rapidly.

**Hint**
The actual number of samples is computed by the following formula:

$$

sample\_count = (ring\_count^{2} + ring\_count) * 3 + 1

$$
where $ring\_count$ is the number of ring in the hexaweb pattern.
The $ring\_count$ is chosen so that the entire pattern contains at least the number of
samples set in the [Render Settings](sampling.md).

**Over-blur**
Scales the post-process depth of field radius to reduce artifacts. Higher values will soften the bokeh shape.

**See also: [Limitations](../limitations/limitations.md#^rst-8f58f46437d8c488).**

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/depth_of_field.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/render_settings/depth_of_field.html)
