---
title: "Cache"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/video_sequencer/sequencer/sidebar/cache.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/sidebar/cache.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/sidebar/cache.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Cache

Section anchor. ^rst-009bc64b4e35e408

The *Cache* is used to store preview frames in memory so they can be displayed much faster
during playback, rather than being re-rendered for each frame. This is especially useful for
maintaining smooth performance when editing or scrubbing through a sequence.

The total cache memory limit can be configured in the [System tab](../../../preferences/system.md)
of the Preferences.

**See also**
Which frames are cached can be visualized by enabling
[Show Cache](../display.md#^rst-d113e8ab155efa47) in the Timeline overlay settings.

## Cache Settings

Section anchor. ^rst-6cf2ace5fe841431

**UI reference**
:Panel:     **Sidebar → Cache → Cache Settings**
This panel allows configuration of how and when image data is cached during editing.
These settings apply globally to all strips in the Video Sequence Editor.

Reference anchor: `bpy.types.SequenceEditor.use_prefetch`. ^rst-4ffcaa35f484b32a

**Prefetch Frames**
When enabled, Blender will automatically prefetch and cache frames after the current frame
in the background. This can result in smoother playback performance.

Note: prefetching is not currently supported for Scene strips.

Reference anchor: `bpy.types.SequenceEditor.use_cache_raw`. ^rst-5f28de8e45ad7a59

Reference anchor: `bpy.types.SequenceEditor.use_cache_final`. ^rst-f49eb37190cabad0

**Cache**
**Raw**
Caches raw image data immediately after it is read from disk.
This speeds up adjustments to strip parameters such as color correction,
but increases memory usage.
**Final**
Caches the final composited image for each frame,
allowing faster playback of fully processed strips.

### Display

Section anchor. ^rst-c5c601bcb700d006

Visual indicators in the Timeline showing which frames are cached.

Reference anchor: `bpy.types.SequencerCacheOverlay.show_cache_raw`. ^rst-0194648d50a1daf8

Reference anchor: `bpy.types.SequencerCacheOverlay.show_cache_final`. ^rst-685358013aa76732

**Cache**
**Raw**
Displays a red bar in the Timeline below frames cached in their raw state.
**Final**
Displays a blue bar at the top of Timeline for frames cached in their final composited state.

A readout at the bottom of the panel shows real-time statistics about cache usage:

- **Current Cache Size**: Total amount of memory currently used by the cache system.
- **Raw**: Memory usage by raw image cache.
- **Final**: Memory usage by final rendered frame cache.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/sidebar/cache.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/video_sequencer/sequencer/sidebar/cache.html)
