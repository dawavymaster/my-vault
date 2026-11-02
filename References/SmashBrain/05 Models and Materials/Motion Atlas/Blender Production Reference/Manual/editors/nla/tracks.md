---
title: "Tracks"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/nla/tracks.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/tracks.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/tracks.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.NlaTrack`. ^rst-8aa7da7fbc39ec91

# Tracks

Section anchor. ^rst-ccefc530a347da63

A track plays one or more actions in sequence. You can create multiple tracks to play
several actions at the same time.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_tracks_example.png).
NLA Tracks and Strips.

The track region has the following properties:

**Disable NLA stack (checkbox in blue object header)**
When unchecked, mutes all the tracks except the Action Track.
**Track name**
Double-click to change. (Not possible for the Action Track, as this one simply displays the
name of the action.)
**Mute (checkbox in gray track header)**
When unchecked, the track stops contributing to the animation. Its strips receive a dotted outline
to indicate this. Note that you can also mute individual strips.
**Lock (padlock icon)**
Prevents changes from being made to this track.
This is useful, for example, if you want to move the strips in all the tracks except for a few.
**Solo (star icon)**
Mutes all other tracks, including the Action Track, so that only this track contributes
to the animation. This is useful for inspecting the track without any distractions from others.

Reference anchor: `nla-action-track`. ^rst-57146a468a1eb415

## Action Track

Section anchor. ^rst-b95e84ed9da25cf2

The topmost track with the orange header holds the action that's being edited. Normally this is the
object's active action, but if you select a strip and press **Tab** to enter Tweak Mode,
you can temporarily make that one editable instead --
in the [Action Editor](../dope_sheet/modes/action.md)
or the [Graph Editor](../graph_editor/introduction.md), for example.

The Action Track has one of the following buttons:

Reference anchor: `bpy.ops.nla.action_pushdown`. ^rst-1b06ee6477dd4b6a

**Push Down Action**
Not available in Tweak Mode. Creates a new track below the Action Track and moves the active action
into it as a strip, leaving the Action Track empty. (If you create a keyframe after this,
Blender will automatically create a new active action to hold it.)

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_tracks_push-down-button.png).
Push Down Action button.

**Pin**
Only available in Tweak Mode. When unchecked, the action's keyframes are shown at their original
time points, rather than their new time points resulting from the strip being moved and scaled.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_tracks_pin1.png).
Strip at its original time point.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_tracks_pin2.png).
Strip moved. Notice that the keyframes are now shown to start at frame 20, which is also
how the animation will behave. Within the action, however, they still start at frame 1.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_nla_tracks_pin3.png).
After unchecking the Pin icon, the keyframes are shown at their original time points.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/nla/tracks.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/nla/tracks.html)
