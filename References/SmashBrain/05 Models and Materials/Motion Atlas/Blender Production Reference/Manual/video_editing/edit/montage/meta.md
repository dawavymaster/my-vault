---
title: "Meta Strips"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/meta.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/meta.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/meta.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.MetaStrip`. ^rst-d518ab5606ff9088

# Meta Strips

Section anchor. ^rst-97d7114abe25bfcc

A *Meta Strip* is a container strip that groups multiple strips and treats them as a single strip.
This helps reduce visual clutter in the Sequencer and makes complex edits easier to manage.
Once created, a Meta strip behaves like any other strip and can be moved, trimmed, muted,
or have effects applied to it.

Meta strips are primarily an organizational tool.
For example, if your edit uses many overlapping strips or complex layer arrangements,
you can group related strips into a Meta strip to simplify the timeline.

**Make Meta Strip **Ctrl-G****
Select all strips you want to group, then press **Ctrl-G**.
The resulting Meta strip spans from the start of the earliest strip
to the end of the latest strip, collapsing all contained channels
into a single strip.

**UnMeta Strip **Ctrl-Alt-G****
Ungroup a Meta strip and restore the contained strips to their original
relative positions and channels.
This is useful if you want to remove the Meta strip while keeping its contents.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_sequencer_meta_example.png).
> Figure option: :align: center
Example of Meta strips.

## Editing Meta Strips

Section anchor. ^rst-4c782a98a5352a10

To edit the contents of a Meta strip, select it and press **Tab**.
The Sequencer view switches to show only the contents of the Meta strip,
hiding all other strips.

Press **Tab** again to exit and return to the parent timeline.

Meta strips can be nested inside other Meta strips.
When working with nested Meta strips, pressing **Tab** exits only one level at a time.
To exit to a higher level, ensure no Meta strip is selected before pressing **Tab**.

**Note**
The default blend mode for a Meta strip is *Replace*.
Depending on the contents, this may change the visual result compared to
the original strips. If the output looks incorrect, adjust the blend mode
of the Meta strip as needed.

## Use Cases

Section anchor. ^rst-b48f09b1d0278d2e

A common use for Meta strips is applying the same effect to multiple strips.
For example, if a shot is split across several video files,
you can group them into a Meta strip and apply effect strips to the Meta strip
instead of duplicating the effects for each individual strip.

Meta strips are also useful for organizing sections of an edit,
such as grouping an intro, montage, or lower-third graphics into a single strip.

**See also**
Similar workflows can be achieved using an
[Adjustment Layer](strips/adjustment.md) effect strip,
which applies effects to all strips below it without grouping them.

## Properties

Section anchor. ^rst-70db787d07c6a8ee

Meta strips share the same properties as other strip types.
Property changes act as a group master, affecting all strips contained
within the Meta strip.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/meta.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/meta.html)
