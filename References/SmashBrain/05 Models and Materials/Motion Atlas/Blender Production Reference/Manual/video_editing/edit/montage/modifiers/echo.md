---
title: "Echo Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/modifiers/echo.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/echo.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/echo.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Video Sequencer Modifiers; Sound Echo Modifier
Reference anchor: `bpy.types.EchoModifierModifier`. ^rst-1574a029aa3ec302

# Echo Modifier

Section anchor. ^rst-f9110bda6a1c364e

The *Echo* modifier adds delayed repetitions of the sound, creating an echo effect.
It can be used to simulate reflections, add depth, or create rhythmic audio effects.

**Delay**
Time between each echo repetition in seconds.
Larger values increase the spacing between echoes, while smaller values create
a tighter, more rapid echo effect.

**Feedback**
Amount of the echoed signal that is fed back into the effect.
Higher values produce more repetitions and a longer decay,
while lower values result in fewer echoes.

**Mix**
Balance between the original (dry) signal and the echoed (wet) signal.
A value of 0 uses only the original sound, while a value of 1 outputs only
the echoed signal.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/echo.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/modifiers/echo.html)
