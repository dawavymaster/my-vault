---
title: "Pitch Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/modifiers/pitch.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/pitch.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/pitch.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Video Sequencer Modifiers; Sound Pitch Modifier
Reference anchor: `bpy.types.PitchModifier`. ^rst-b151901f0308aa02

# Pitch Modifier

Section anchor. ^rst-7a9a126e08aba762

The *Pitch* modifier changes the pitch of a sound strip without altering its timing.
It can be used to correct pitch, create voice effects, or match the key of other audio.

**Mode**
Mode of the pitch shift.

**:Semitones:**
Shift pitch using musical intervals.

**Semitones**
Number of semitones to shift the pitch.
Positive values raise the pitch, negative values lower it.
**Cents**
Fine adjustment in cents (1/100 of a semitone).

**:Ratio:**
Shift pitch using a direct multiplier.

**Ratio**
Factor by which the audio pitch is scaled.
Values greater than 1 raise the pitch, values less than 1 lower it.

**Preserve Vocal Formants**
Preserve vocal formants when shifting pitch.
This helps keep speech sounding more natural (for example, raising pitch without making the voice
sound "chipmunk-like"), but may introduce additional processing artifacts depending on the audio.

**Quality**
Quality of the pitch shifting.

**:High:**
Prioritize high-quality pitch processing, typically at the cost of performance.
Best for final renders.
**:Fast:**
Prioritize speed over audio quality.
Useful for editing and preview playback.
**:Consistent:**
Prioritize stability when pitch changes dynamically over time (for example, when animated).
This can reduce sudden changes in processing quality, at the cost of additional artifacts in some cases.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/pitch.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/modifiers/pitch.html)
