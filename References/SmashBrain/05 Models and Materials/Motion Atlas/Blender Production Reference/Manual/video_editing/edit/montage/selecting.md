---
title: "Selecting Strips"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Selecting Strips

Section anchor. ^rst-b8e738f2a68be3a4

The active sequence strip is displayed with a light outline.
The *entire* strip can be selected by clicking **LMB** in the middle of the strip.

Reference anchor: `bpy.ops.sequencer.select_all`. ^rst-23608453f0740263

## Select All

Section anchor. ^rst-9e5f7c923c85dd31

**UI reference**
:Menu:      **Select → All**
:Shortcut:  **A**
Selects all the strips in the timeline.

## Select None

Section anchor. ^rst-3a407506098c82c6

**UI reference**
:Menu:      **Select → None**
:Shortcut:  **Alt-A**
Deselects all the strips in the timeline.

## Invert Selection

Section anchor. ^rst-290c24a200a97a1f

**UI reference**
:Menu:      **Select → Invert**
:Shortcut:  **Ctrl-I**
Inverts the current selection.

Reference anchor: `bpy.ops.sequencer.select_box`. ^rst-ab25921db5126612

## Box Select

Section anchor. ^rst-68c879543d36b43c

**UI reference**
:Menu:      **Select → Box Select**
:Shortcut:  **B**
See [Box Select](../../../interface/selecting.md#^rst-a9dcca8b5079732f).

## Box Select (Include Handles)

Section anchor. ^rst-dddfb963676b89da

**UI reference**
:Menu:      **Select → Box Select (Include Handles)**
:Shortcut:  **Ctrl-B**
Works like [Box Select](../../../interface/selecting.md#^rst-a9dcca8b5079732f), but also selects any strip handles inside the box.
If a strip has only one handle selected, dragging it will change the strip's length.
If both handles are selected, the complete strip moves instead.

Reference anchor: `bpy.ops.sequencer.select_less`. ^rst-7b4dad3ba74ca51d

## Select Less

Section anchor. ^rst-0d900219b7d1057f

**UI reference**
:Menu:      **Select → Less**
:Shortcut:  **Ctrl-NumpadMinus**
Removes neighboring strips from the selection.

Reference anchor: `bpy.ops.sequencer.select_more`. ^rst-516f33d156859a44

## Select More

Section anchor. ^rst-2dab79e7cca6ec45

**UI reference**
:Menu:      **Select → More**
:Shortcut:  **Ctrl-NumpadPlus**
Adds neighboring strips to the selection.

Reference anchor: `bpy.ops.sequencer.select_by_type`. ^rst-1dc6af768ae8c47f

## Select All by Type

Section anchor. ^rst-b290b104d9fa1334

**UI reference**
:Menu:      **Select → Select All by Type**
Selects strips of a specified type.

**Type**
The type of strip to select.

- :Scene: Selects all Scene strips.
- :Clip: Selects all Movie Clip strips.
- :Mask: Selects all Mask strips.
- :Movie: Selects all Movie strips.
- :Sound: Selects all Sound strips.
- :Image: Selects all Image strips.
- :Color: Selects all Color strips.
- :Text: Selects all Text strips.
- :Adjustment Layer: Selects all Adjustment Layer strips.
- :Compositor: Selects all Compositor strips.
- :Effect: Selects all effect strips.
- :Visual: Selects all strips that can produce an image in the preview, excluding Sound strips.

**Extend**
Adds matching strips to the current selection.
When disabled, the existing selection is cleared before selecting matching strips.

**Same Channel**
Only selects matching strips on the same channel as the active strip.
This option only applies when the operator is invoked from the timeline.

Reference anchor: `bpy.ops.sequencer.select_grouped`. ^rst-e1c9d5a5e5dc2f36

## Select Grouped

Section anchor. ^rst-ad7d6011de982496

**UI reference**
:Menu:      **Select → Select Grouped**
:Shortcut:  **Shift-G**
Selects strips that share a property or relationship with the active strip.

**Type**
The property or relationship used to determine which strips are selected.

**:Type:**
Selects all strips of the same specific type as the active strip.
**:Data:**
Selects strips referencing the same source data as the active strip,
with matching file directory, scene, clip, or mask.
**:Strips Under Effect:**
Selects strips that are inputs to the same effect type as the active strip.
**:Time Overlap:**
Selects strips on any channel whose time range overlaps the active strip.
**:Visual Overlap:**
Selects strips on channels below the active strip's channel whose time range overlaps,
plus their full effect chains.

**Extend**
Adds matching strips to the current selection.
When disabled, the existing selection is cleared before selecting matching strips.

**Same Channel**
Only selects matching strips on the same channel as the active strip.
This option only applies when the operator is invoked from the timeline.

Reference anchor: `bpy.ops.sequencer.select_linked`. ^rst-06570e711de1b5ef

## Select Linked

Section anchor. ^rst-3539e93b6e6652fd

**UI reference**
:Menu:      **Select → Select Linked**
:Shortcut:  **Ctrl-L**
Selects neighboring strips linked to the current selection.

## Side of Frame

Section anchor. ^rst-a20eddaa8091fe90

**UI reference**
:Menu:      **Select → Side of Frame**
Reference anchor: `bpy.ops.sequencer.select_side_of_frame`. ^rst-3d25f288881ac450

Selects strips based on their position relative to the current frame.

**Left **[****
Selects strips that lie completely to the left of the current frame.
**Right **]****
Selects strips that lie completely to the right of the current frame.
**Current**
Selects strips that intersect the current frame.

Reference anchor: `bpy.ops.sequencer.select_handles`. ^rst-9b7e955ed67fd57f

## Select Handles

Section anchor. ^rst-1056cf10d38a6a39

**UI reference**
:Menu:      **Select → Handle**
Selects handles of the currently selected strips.

**Both**
Selects both handles.
**Left**
Selects the left handle.
**Right**
Selects the right handle.
**Both Neighbor**
Selects the handles of neighboring strips on both sides of the selected strips.
**Left Neighbor**
Selects the handle of the neighboring strip to the left of the selected strips.
**Right Neighbor**
Selects the handle of the neighboring strip to the right of the selected strips.

Reference anchor: `bpy.ops.sequencer.select_side`. ^rst-be9b6cb97d2f24d6

## Select Channel

Section anchor. ^rst-6242e773ce099571

**UI reference**
:Menu:      **Select → Channel**
Selects all the strips that are in the same channels as the currently selected strips.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/selecting.html)
