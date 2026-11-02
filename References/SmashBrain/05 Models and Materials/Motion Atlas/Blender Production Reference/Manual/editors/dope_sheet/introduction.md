---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/dope_sheet/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Editors; Dope Sheet
# Introduction

Section anchor. ^rst-c6786ff71aeb56f1

The Dope Sheet offers a bird's-eye view of the keyframes inside the scene.
It's inspired by classical hand-drawn animation, where animators make use of a chart
showing exactly when each drawing, sound, and camera move will occur, and for how long.
It is also possible to show [Playback Controls](../../animation/animation_editors.md#^rst-e6b11d54c7141719) to control the playhead.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_dope-sheet_introduction_overview.png).
> Figure option: :width: 620px
The Dope Sheet.

## Dope Sheet Modes

Section anchor. ^rst-90427b52065c8ae4

The editor has several different modes that can be selected from a dropdown in the header.
The default *Dope Sheet* mode gives an overview of most types of animatable data.
For others, such as masks, you need to switch to a more specific mode.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_dope-sheet_introduction_modes.png).
Dope Sheet modes.

The modes are as follows:

- Dope Sheet
- [Action Editor](modes/action.md)
- [Shape Key Editor](modes/shape_key.md)
- [Grease Pencil](modes/grease_pencil.md)
- [Mask](modes/mask.md)
- Cache File: originally meant to show the baked animation data in [Alembic](../../files/import_export/alembic.md)
files, but never implemented.

## Main Region

Section anchor. ^rst-d91266adb245dc50

The Dope Sheet Editor shows a stack of [channels](../graph_editor/channels/index.md)
(animatable properties), and for each channel, a series of keyframes laid out along the time axis.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_dope-sheet_introduction_types.png).
The Dope Sheet Editor with object channels.

Keyframes can take on various colors and shapes:

**Table — structured rows**
Table option: :widths: 20 80
**Row 1**
**Column 1:**
Gray
**Column 2:**
Unselected
**Row 2**
**Column 1:**
Yellow
**Column 2:**
Selected
**Row 3**
**Column 1:**
Other colors
**Column 2:**
Custom keyframe tag set by the user (**Key → Keyframe Type**)
**Row 4**
**Column 1:**
Diamond
**Column 2:**
Free Keyframe Handle (**Key → Handle Type**)
**Row 5**
**Column 1:**
Round
**Column 2:**
Auto-Clamped Keyframe Handle
**Row 6**
**Column 1:**
Circle
**Column 2:**
Automatic Keyframe Handle
**Row 7**
**Column 1:**
Square
**Column 2:**
Vector Keyframe Handle
**Row 8**
**Column 1:**
Rhombus
**Column 2:**
Aligned Keyframe Handle
**Row 9**
**Column 1:**
Gray bar between keys
**Column 2:**
Held key (the two keyframes are identical)
**Row 10**
**Column 1:**
Green line between keys
**Column 2:**
The curve segment uses custom interpolation (**Key → Interpolation Mode**)
**Row 11**
**Column 1:**
Upwards arrow
**Column 2:**
Local maximum in curve (visible if **View → Show Curve Extremes** is enabled)
**Row 12**
**Column 1:**
Downwards arrow
**Column 2:**
Local minimum in curve

Keyframes can be selected by clicking and moved by dragging. See the [Select](editing.md#^rst-e68aba088f68bde1)
and [Key](editing.md#^rst-22969e7e4716bbe3) menus for more options.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/dope_sheet/introduction.html)
