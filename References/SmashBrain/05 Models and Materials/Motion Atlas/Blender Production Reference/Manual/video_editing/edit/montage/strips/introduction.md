---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

A strip is a container which carries frames provided by one or more sources (input).
It is defined by a *Start Frame* and a *Length*, and is displayed as a colored horizontal rectangle.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_sequencer_strips_introduction_strip-graphic.svg).
Strip schematic.

## Adding Strips

Section anchor. ^rst-ebb6685ebc07e559

**UI reference**
:Menu:      **Add**
:Shortcut:  **Shift-A**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_sequencer_strips_introduction_add-menu.png).
> Figure option: :align: right
The Add Menu.

The Add menu is the primary way to add content to the Video Sequencer.
It can be accessed from the Sequencer header or by hovering the mouse cursor
over the Sequence workspace and pressing **Shift-A**.

In general, you load media strips, add effect and transition strips,
and build your edit by arranging and animating these strips over time.
When adding items that require external data, the editor will switch
to a File Browser to select the files to add. Supported file types are
filtered by default.

The Add menu also includes a *Search...* entry, which allows quickly finding
and adding strips by name, similar to add menus in other editors.

The start frame of newly created strips is placed at the current position
of the Playhead.
When loading multiple files (such as movies and sounds) at the same time,
each strip is added sequentially.

The duration of strips without an inherent length, such as images and colors,
is determined by the [Strip Length](../../../../editors/preferences/editing.md#^rst-ae0365e03431e65d)
preference.

When adding movies containing both video and audio,
the corresponding strips can be connected automatically using the
[Connect Movie Strips](../../../../editors/preferences/editing.md#^rst-6460988d5b7edb6b)
preference.

### Adding Effects & Transitions

Section anchor. ^rst-d264464427fab129

Blender offers a set of effects that can be added to your sequence.

To add an effect strip, select one base strip (image, movie, or scene) by **LMB** clicking on it.
For some effects, like the Cross transition effect,
you will need to **Shift-LMB** a second overlapping strip (it depends on the effect you want).
From Add menu pick the effect you want.
When you do, the Effect strip will be shown above the source strips. If it is an independent effect,
like the [Color Generator](color.md),
it will be placed at the position of the frame indicator.

**Note**
Since most Effects strips depend on one or two source strips,
their frame location and duration depends on their source strips. Thus,
you may not be able to move it; you have to move the source strips in order to affect the effect strip.

With some effects, like the
[Alpha Over](effects/alpha_over_under.md),
the order in which you select the strips is important.
You can also use one effect strip as the input or source strip with another strip,
thus layering effects on top of one another.

If you picked the wrong effect from the menu,
you can always exchange it using [sequencer-edit-change](../editing.md#^rst-47db7082278ec4d2).

Some effects such as Brightness/Contrast and Hue/Saturation
can be applied using [bpy.types.StripModifier](../modifiers/index.md#^rst-48cf6bf2445d51c2).

Reference anchor: `sequencer-strip-colors`. ^rst-26535f1c827887f0

## Visualization

Section anchor. ^rst-120b9cd954cb105c

They all become a color-coded strip in the Video Sequencer:

- Scene strip: Light green.
- Clip strip: Dark blue.
- Mask strip: Red.
- Movie strip: Aquamarine.
- Image strip: Purple.
- Sound strip: Turquoise.

Each of the effect strips has its own color.

Besides each of these default colors you can also assign individual strips an alternative color in
the [Strip Properties](strip_properties.md#^rst-dbf53866ea964057).

**Note**
These colors are dependent on the user interface [Theme](../../../../editors/preferences/themes.md).
The colors described above are in reference to Blender's default theme.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/introduction.html)
