---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/video_sequencer/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Editors; Video Sequencer
# Introduction

Section anchor. ^rst-c6786ff71aeb56f1

The Video Sequencer allows you to place images, videos, sounds, and scenes
on a timeline and combine them into a new video. This section only describes its UI;
to read more about its usage, see the [Video Editing](../../video_editing/index.md) section.

## Editor Layout

Section anchor. ^rst-cea3aade79102bd1

The Video Sequencer is composed of multiple regions.
They are described in more detail in the next sections.
Figure 1 shows the combined *Sequencer & Preview* view type:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_vse_overview.svg).
Figure 1: The Video Sequencer Editor shown in the Sequencer & Preview view type.

**Header**
Contains menus and buttons for interacting with the editor.
The header changes slightly depending on the selected view type (see below).
**Footer**
Contains menus and buttons for interacting with animation playback.
**Preview**
Shows the output of the Sequencer at the time of the Playhead.
**Sequencer**
Shows a timeline for managing the montage of strips.
**Sidebar**
Shows the properties of the active strip.
It's divided into panels and tabs. Toggle on or off with **N**.
**Toolbar**
Shows a list of tools. Toggle on or off with **T**.

Reference anchor: `bpy.types.SpaceSequenceEditor.view_type`. ^rst-d1f198598a116659

## View Types

Section anchor. ^rst-125427681880206c

The Video Sequencer has three view types which can be
changed using the View Type selector (see figure 1; top left).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_vse_view_types.svg).
Figure 2: Three view types for the Video Sequence Editor

**Sequencer**
View timeline and strip properties.
**Preview**
View preview window and preview properties.
**Sequencer & Preview**
Combined view of preview and timeline and their properties.

**Tip**
Rather than having one Video Sequencer in the *Sequencer & Preview* mode, it can be more
useful to have one in the *Sequencer* mode and another in the *Preview* mode,
the reason being that *Sequencer & Preview* lacks most of the *Preview* tools.
Blender's default *Video Editing* workspace offers this layout.

## Performance

Section anchor. ^rst-a678704c1f58995c

Playback performance can be improved in several ways.

The method with the most impact is to allow the Video Sequencer to cache generated frames.
There are two levels of cache: a memory cache, which is enabled by default
(and can be enlarged if RAM allows), and a disk cache, which is slower but has more capacity.
Both of these can be configured in the [Preferences](../preferences/system.md#^rst-903db2378f79ab90).

Another way to improve performance is by using [Strip Proxies](sequencer/sidebar/proxy.md#^rst-7f02b1d17663a771).
These are copies of source images and videos with a lower resolution and/or quality,
making them faster to load than the originals.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/video_sequencer/introduction.html)
