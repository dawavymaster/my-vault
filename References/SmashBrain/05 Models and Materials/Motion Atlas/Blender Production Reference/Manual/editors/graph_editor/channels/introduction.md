---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/graph_editor/channels/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/channels/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/channels/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Reference anchor: `editors-graph_editor-channels_region`. ^rst-a7dc18cc408e15c4

## Channels Region

Section anchor. ^rst-9c54ff774467d3f5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_channels_region.png).
The Channels region.

This region is found on the left side of time-based editors like
the [Dope Sheet Editor](../../dope_sheet/introduction.md) and the Graph Editor.
It shows a tree of items (objects, bones...) and their animated properties,
with the latter also being called "channels." Each channel has an associated F-curve
describing how its value changes over time.

The rows are color-coded as follows:

- Dark blue: scenes, objects
- Light blue: [actions](../../../animation/actions.md), [shape keys](../../../animation/shape_keys/index.md) etc.
- Green: channel groups
- Gray: channels

Reference anchor: `bpy.types.DopeSheet.use_filter_invert`. ^rst-7bbb10f9e8f339ce

Reference anchor: `bpy.types.DopeSheet.filter_text`. ^rst-32e8098eaf3391bf

**Search **Ctrl-F****
Lets you filter the channels by typing a part of their name. Click the Invert button to instead
show channels that *don't* include the search text.

### Channels

Section anchor. ^rst-01c481d7309ef2a9

The headers contain the following toggle buttons:

**[icon omitted: unpinned] / [icon omitted: pinned] Pin**
Keep the row and its children visible even when selecting a different object.
**[icon omitted: hide_off] / [icon omitted: hide_on] Hide**
Hides the keyframes and curve associated with the channel.
Use **Ctrl-LMB** to solo the selected channel.
**[icon omitted: modifier_on] / [icon omitted: modifier_off] Modifiers**
Deactivates the modifiers of the curve.
**[icon omitted: checkbox_hlt] / [icon omitted: checkbox_dehlt] Mute**
Deactivates the curve, making the animation behave as though it doesn't exist.
**[icon omitted: unlock] / [icon omitted: locked] Lock **Tab****
Prevent the curve from being edited.

**Note**
This also works in the [Nonlinear Animation Editor](../../nla/introduction.md),
but note that it only locks the strips there, not the underlying F-curves.

### Selection

Section anchor. ^rst-35bbcff99b87a997

- Select single header: click **LMB**
- Add/Remove single header to/from selection: click **Ctrl-LMB**
- Select range: click **Shift-LMB**
- Select All: **A**
- Deselect All: press **Alt-A** or double-tap **A**
- Box Select: drag **LMB**
- Box Add: drag **Shift-LMB**
- Box Remove: drag **Ctrl-LMB**
- Select all keyframes in the channel: double-click **LMB** on its header.

### Editing

Section anchor. ^rst-7e8582e31044d73e

- Rename (anything but a channel): double-click **LMB**
- Delete selected: **X** or **Delete**
- Lock selected: **Tab**

#### Sliders

Section anchor. ^rst-84c7ae088986e7e5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_dope-sheet_introduction_action-editor-sliders.png).
The Action editor showing sliders.

If you enable **View → Show Sliders**, the region will show a
value slider next to each channel. Changing such a slider will change the value
of the curve at the current frame, creating a keyframe if one doesn't already exist.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/channels/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/graph_editor/channels/introduction.html)
