---
title: "Strips"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/nla/strips.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/strips.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/strips.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.NlaStrip`. ^rst-255d898093e17c27

# Strips

Section anchor. ^rst-168e8ec6c6550fb7

A strip tells the animation when something happens and for how long.
There are a few different types which are described below.

Reference anchor: `bpy.ops.nla.actionclip_add`. ^rst-c473818019f24657

## Action Strips

Section anchor. ^rst-86bda98474fb8db6

An action strip plays the keyframes inside an [action](../../animation/actions.md).
You can create one using **Add → Action**. Another way is to click
[Push Down Action](tracks.md#^rst-1b06ee6477dd4b6a) in the NLA's Action Track --
this will create a strip based on the object's active action.

Multiple strips can reference the same action, so that you can potentially change
multiple parts of the animation by editing a single set of keyframes.

A strip can be shorter than its underlying action, be it through cropping,
speeding up, or both. It can also be longer than its underlying action,
be it through extending, slowing down, or both. See the
[Sidebar](sidebar.md#^rst-96e9cf9e981b66f9) for details.

Reference anchor: `bpy.ops.nla.transition_add`. ^rst-8778a38e3fd1531a

## Transition Strips

Section anchor. ^rst-77b7ad40aae3d7e3

A transition strip interpolates between two neighboring action strips.
Select them and click **Add → Transition**.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_strips_basics-transition.png).
Transition Strip.

Reference anchor: `bpy.ops.nla.soundclip_add`. ^rst-1b6467f0a9d60e2a

## Sound Strips

Section anchor. ^rst-2ae314009cd74e05

These strips control when a [Speaker Objects](../../render/output/audio/speaker.md) starts to playback the audio.
Playback continues the length of audio file and does not take into account the length of the sound strip.

## Meta Strips

Section anchor. ^rst-a054ba455cb40d08

A meta strip groups other strips together, letting you move, scale, and copy them as one combined unit.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/strips.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/nla/strips.html)
