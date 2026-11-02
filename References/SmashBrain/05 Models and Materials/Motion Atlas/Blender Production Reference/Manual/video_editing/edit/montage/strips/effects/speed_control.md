---
title: "Speed Control Strip"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/effects/speed_control.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/effects/speed_control.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/effects/speed_control.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.SpeedControlStrip`. ^rst-808a5ad71b5b5be0

# Speed Control Strip

Section anchor. ^rst-e6f19d9f65456b81

Speed Control time-warps the strip, making it play faster or slower than it normally would.
Playing faster means that some frames are skipped,
and the strip will run out of frames before the end frame.
When the strip runs out of frames to display, it will just keep repeating
the last one action that will appear to be frozen. To avoid this,
position the next strip under the original at a point where you want the motion to continue.

## Options

Section anchor. ^rst-c49407a0e5fe10be

**Speed Control**
The method used to adjust the speed of the strip.

**:Stretch:**
Automatically calculates the speed effect based on the length of the input strip.
If you scale a strip to 1/2 the original size the sequence will play back at 2 times the speed.
**:Multiply:**
Multiplies the current speed of the sequence by a *Multiply Factor*.
Thus a value of 0.5 will make the sequence half as fast while 2 would make the sequence twice as fast.
Negative values will reverse the input while also adjusting the speed,
so a value of negative two will play in reverse and twice as fast as normal.

**Note**
You will have to manually re-adjust the length of the strip accordingly.

**:Frame Number:**
Specifies a frame to remap the current frame to,
for example, setting the *Frame Number* value to 50 displays the 50th frame.
This can then be manually [keyframed](../../../../../animation/keyframes/index.md) to recreate the animation.
**:Length:**
Maps the frame range on a percentage scale. For example, using this and a value of 50%
will select the frame halfway through the sequence.

**Interpolation**
Crossfades between frames to reduce screen tearing when the speed is slower than the original frame rate.

## Examples

Section anchor. ^rst-14556482dca140c6

### Creating a Slow-Motion Effect

Section anchor. ^rst-ab308d46a7cd28a5

Suppose you want to slow your strip down.
You need to affect the speed of the video clip without affecting the overall frame rate.
Select the clip and **Add → Effect → Speed Control** effect strip.

Choose the *Multiply* option in the Effect Strip panel in the Sidebar.
Set the Multiply Factor to be the factor by which you want to adjust the speed.
To cut the displayed speed by 50%, enter 0.5.
Now, a 275-frame clip will play at half speed, and thus display only the first 137 frames.

If you want the remaining frames to show in slow motion after the first set is displayed,
double the Length of the source strip
(since effects strip bounds are controlled by their source strips).
If you are using a speed factor other than 0.5 then use the formula:

[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/effects/speed_control.rst)

That is it, set your render to animate (in this example) all 550 frames.

### Keyframing the Speed Control

Section anchor. ^rst-d8cfaef2c7f9ccc1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_sequencer_strips_effects_speed-control_keyframing.png).
> Figure option: :align: right
Keyframing the Frame number.

To get even finer control over your clip timing, you can use curves!
While it is possible to keyframe the Multiply factor,
usually you want to keyframe the Frame number directly.

Choose the *Frame Number* option. You now have a Frame number field which you can keyframe.
If you want the strip to animate **at all** you will have to insert some keyframes,
otherwise it will look like a still. In most cases you will want to use the Graph editor view
to set the curve interpolation to Linear since the default Bézier will rarely be what you want.

**Tip**
If you choose to keyframe the Speed factor instead, remember to
[Refresh All](../../../../../editors/video_sequencer/sequencer/navigating.md#^rst-92d2d93a70d0ad12) or the changes will not take effect.

Reference anchor: `video_editing-change_fps`. ^rst-cf45b319860ced3e

### Changing Video Frame Rates

Section anchor. ^rst-c2cc207505bd1a93

You can use the speed control to change the frame rate in frames per second (fps) of a video.
If you are rendering your video to a sequence set,
you can effectively increase or decrease the number of individual image files created,
by using a Multiply value less than or greater than one, respectively.

For example, if you captured a five-minute video at 30 fps and wanted to transfer that to film,
which runs at 24 fps, you would enter a Multiply Factor of 30/24, or 1.25
(and enable *Interpolation* frame blending to create a film blur effect).
Instead of producing [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/effects/speed_control.rst) frames,
Blender would produce [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/effects/speed_control.rst) frames.
In this case, you set a *start* = 1 and *end* = 7200, set your Format output to `jpeg` 30fps,
and image files `0001.jpg` through `7200.jpg` would be rendered out,
but those images cover the entire 9000 frames. The image file `7200.jpg` is the same at frame 9000.
When you read those images back into your film blend-file at 24 fps, the strip will last exactly 5 minutes.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/effects/speed_control.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/effects/speed_control.html)
