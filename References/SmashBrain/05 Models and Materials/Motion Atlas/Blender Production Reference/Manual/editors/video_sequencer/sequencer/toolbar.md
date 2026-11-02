---
title: "Toolbar"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/video_sequencer/sequencer/toolbar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/toolbar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/toolbar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Toolbar

Section anchor. ^rst-6c29ac6840474876

**Selection tools**
**[Tweak](../../../interface/selecting.md#^rst-c4f89ae9f1d6befc)**
Select or move.
**[Select Box](../../../interface/selecting.md#^rst-f42d4cf6d347da01)**
Select strips by dragging a box.
All strips that intersect the box will be selected.
**[Select Circle](../../../interface/selecting.md#^rst-d9e1d5be3d69e6f7)**
Select strips by dragging a circle. All strips that intersect the path of
the circle will be selected.
**[Select Lasso](../../../interface/selecting.md#^rst-068bcebe14fcaa6f)**
Select strips by drawing a lasso.

Reference anchor: `tool-blade`. ^rst-2f53bec63cd75672

**Blade**
Cuts a strip in two. Specifically, it first shortens the strip so it only shows the content
up to the cut point, then adds a second strip that shows the content after the cut point.

The Blade tool supports both point-based cuts and a box gesture for quickly removing
unwanted sections of strips.

Splitting can be done in the following ways:

  - Select the tool in the Toolbar and click a strip at the time point where you want to split it.
  - Click and drag to draw a box. All strip content inside the box is cut out and removed.

When using the box gesture, all strip content inside the box area is deleted.
With *Remove Gaps* enabled, strips that follow the removed section are moved backward in time
to close the gap (ripple behavior).

When rippling, the behavior is applied to all channels that intersect the box area.
Channels that are not covered by the box remain unchanged, allowing other strips
to keep their relative timing if desired.

If the box starts at the beginning or end of a strip, the amount of ripple is
determined by the distance from the strip handle to the time-side of the box.
When the box spans gaps between strips, those gaps can also be removed when
rippling is enabled.

### Tool Settings
**Type**
Split type for point-based cuts.

**:Soft:**
After splitting, it is still possible to restore the cut content in the new strips
by dragging their handles.
**:Hard:**
After splitting, it is not possible to restore the cut content by dragging handles.
However, the content can still be restored by adjusting the
[Hold Offset](../../../video_editing/edit/montage/strips/strip_properties.md#^rst-bb695854b3eee232) in the Sidebar.

**Remove Gaps**
In box blade mode, close gaps between cut strips, rippling later strips backward in time.
Hold **Shift** before dragging to temporarily disable this option and keep the gap.

**Ignore Selection**
In box blade mode, cut all strips inside the box, even if they are not selected.

**Ignore Connections**
Do not propagate the cut to connected strips, such as effect strips.

Reference anchor: `tool-slip`. ^rst-233af4b3ad5d064d

**Slip**
Moves only the content of the strip. By default, the tool only allows the content to be moved within
strip handles. If this limit applies, the strip outline is drawn in red color. By pressing **C**
the limiting is toggled on or off.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/toolbar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/video_sequencer/sequencer/toolbar.html)
