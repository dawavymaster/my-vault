---
title: "Motion Blur"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/render_settings/motion_blur.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/motion_blur.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/motion_blur.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.SceneEEVEE.motion_blur`. ^rst-0cab2be1c3303b72

# Motion Blur

Section anchor. ^rst-1ce7f06740161cd8

**UI reference**
:Panel:     **Render → Motion Blur**
Blender's animations are by default rendered as a sequence of *perfectly still* images.
While great for stop-motion and time-lapses, this is unrealistic, since fast-moving
objects do appear to be blurred in the direction of motion,
both in a movie frame and in a photograph from a real-world camera.

**Note**
Motion blur is only visible in the viewport during animation playback and uses a simpler
algorithm than final render. Same thing applies to [Viewport Renders](../../../editors/3dview/viewport_render.md#^rst-2a45594346385d20).

**Position**
Controls at what point the shutter opens in relation to the current frame.

- :Start on Frame: Shutter is starting to open at the current frame.
- :Center on Frame: Shutter is fully opened at the current frame.
- :End on Frame: Shutter is fully closed at the current frame.

**Shutter**
Time (in frames) taken between shutter open and close.

**Bleeding Bias**
Used by the post-process blur to avoid blurring the background over the foreground.
Lower values will reduce background bleeding onto foreground elements.

**Max Blur**
Max Blur is intended to act as an optimization tool by
limiting the number of pixels across which the blur is calculated.

**Steps**
This controls the number of steps used by the accumulation blur and thus its accuracy.
More steps means longer render time.

**Note**
When using multiple time steps, the render sample count is rounded up to the next multiple
of steps to ensure even distribution of samples across steps.
This can lower the quality of [jitter camera depth of field](depth_of_field.md#^rst-f39b01b5f7538f8d).
Increasing the number of [viewport or render samples](sampling.md#^rst-cf15ae52641eb5a8) will get the
quality back.

EEVEE splits the render into multiple time steps and accumulates the result
which is known as Accumulation Motion Blur.
This technique is precise but requires many steps for clean gradients.
This is used in combination with the post-process blur to handle the inter-step gaps.
Each step corresponds to a full scene re-evaluation and can add a lot of overhead to the render time.
By adding more steps you can also reduce the *Max Blur* options because the post-process blur
has to cover a smaller distance.

**Hint**
High velocity overlapping objects can result in cross pattern if the are not traveling in the same direction.
Increasing the amount of *Steps* can be used to reduce these artifacts.

**Shutter Curve**
Use a custom shutter curve.

## Example

Section anchor. ^rst-a794e23acdefe66e

Reference anchor: `fig-render-motion-blur-properties-example`. ^rst-e1fde74245e5cd0e

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_eevee_render-settings_motion-blur_1step-nofx.png).
> Figure option: :width: 310px
No motion blur.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_eevee_render-settings_motion-blur_1step-fx.png).
> Figure option: :width: 310px
Only post-process blur.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_eevee_render-settings_motion-blur_4step-nofx.png).
> Figure option: :width: 310px
4 time steps without post-process blur.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_eevee_render-settings_motion-blur_4step-fx.png).
> Figure option: :width: 310px
4 time steps with post-process blur.

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_eevee_render-settings_motion-blur_32step-nofx.png).
> Figure option: :width: 310px
32 time steps without post-process blur.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_eevee_render-settings_motion-blur_32step-fx.png).
> Figure option: :width: 310px
32 time steps with post-process blur.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/render_settings/motion_blur.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/render_settings/motion_blur.html)
