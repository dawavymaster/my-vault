---
title: "Display"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/video_sequencer/sequencer/display.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/display.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/display.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Display

Section anchor. ^rst-5e686652fd1a2033

Reference anchor: `bpy.types.SpaceSequenceEditor.show_overlays`. ^rst-05cfb50890695f1f

Reference anchor: `bpy.types.SequencerTimelineOverlay`. ^rst-1782e120af667fa7

## Sequencer Overlays

Section anchor. ^rst-cacda4418ba06236

**UI reference**
:Location:    **Header → Overlays**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors-video_sequencer-sequencer-overlays.png).
Overlays are information that is displayed on top of the sequencer region.
Clicking [icon omitted: overlay] (Show Overlays) toggles all overlays in one go,
while the drop-down button shows a pop-over where you can toggle individual ones:

Reference anchor: `bpy.types.SequencerTimelineOverlay.show_grid`. ^rst-6921295fc227a368

**Grid**
Shows vertical lines at regular time intervals.

Reference anchor: `bpy.types.SequencerCacheOverlay.show_cache`. ^rst-d113e8ab155efa47

**Cache**
Visualize cached images on the timeline.

### Strips

Section anchor. ^rst-c5365b2f37ce09da

Reference anchor: `bpy.types.SequencerTimelineOverlay.show_strip_name`. ^rst-5fd31e5e407426c9

**Name**
Shows the [Name](../../../video_editing/edit/montage/strips/strip_properties.md#^rst-ed0c8459c5506606) of each strip.

Reference anchor: `bpy.types.SequencerTimelineOverlay.show_strip_source`. ^rst-dbcc86821442f157

**Source**
Shows the file path of each strip.

Reference anchor: `bpy.types.SequencerTimelineOverlay.show_strip_duration`. ^rst-8b5155f80b602b4d

**Duration**
Shows the length of each strip (in frames).

Reference anchor: `bpy.types.SequencerTimelineOverlay.show_fcurves`. ^rst-1ea8860d52ceac17

**Animation Curves**
Shows animation curves for volume (Sound strips) and opacity (other strips).

Reference anchor: `bpy.types.SequencerTimelineOverlay.show_strip_tag_color`. ^rst-2b6885a53f09b9ba

**Color Tags**
Displays each strip in its designated custom color (if applied) rather than a
[color representing its type](../../../video_editing/edit/montage/strips/introduction.md#^rst-26535f1c827887f0). To set a custom color,
either click the *Color Tag* button next to the strip's name in
**Sidebar → Strip**, or use *Set Color Tag* in the strip's context menu.

Reference anchor: `bpy.types.SequencerTimelineOverlay.show_strip_offset`. ^rst-f2105f496d7ba191

**Offsets**
Shows overflow bars of content that was trimmed from the strip (by moving
the strip's handles). See [bpy.types.Strip.frame_offset_start](../../../video_editing/edit/montage/strips/strip_properties.md#^rst-79a217970e202a94).

### Thumbnails

Section anchor. ^rst-5b8371c1f7f53c8c

Reference anchor: `bpy.types.SequencerTimelineOverlay.thumbnail_display_style`. ^rst-e216b34bb6b97906

**Thumbnails**
How thumbnails are displayed.
The thumbnail size depends on the vertical zoom level (which can be adjusted
by dragging up and down with **Ctrl-MMB**). Zooming in results in taller
strips with bigger, but fewer thumbnails. Zooming out results in narrower
strips with smaller, but more thumbnails.

- :None: Do not show strip thumbnails.
- :Strip Ends: Show thumbnails only at the beginning and end of the strip.
- :Continuous: Displays thumbnails across the full width of each Movie or Image strips.

### Waveforms

Section anchor. ^rst-be945093b16d6d41

Reference anchor: `bpy.types.SequencerTimelineOverlay.waveform_display_type`. ^rst-c392d0c3f9a11c74

**Type**
Global options for waveform display on Sound strips.

- :On: Enable waveforms for all strips.
**:Strip:**
Use the [Display Waveform](../../../video_editing/edit/montage/strips/strip_properties.md#^rst-ab269c468afa4e33)
option of each individual strip.
- :Off: Disable waveforms for all strips.

Reference anchor: `bpy.types.SequencerTimelineOverlay.waveform_display_style`. ^rst-03c5c1cf7e5d3553

**Style**
How Waveforms are displayed.

- :Full: Displays the audio amplitude.
- :Half: Displays the audio level.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/display.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/video_sequencer/sequencer/display.html)
