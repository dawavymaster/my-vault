---
title: "Grease Pencil"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/dope_sheet/modes/grease_pencil.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/modes/grease_pencil.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/modes/grease_pencil.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Grease Pencil

Section anchor. ^rst-54e6093618977ae4

This mode lets you adjust the timing of a [Grease Pencil object's](../../../grease_pencil/introduction.md)
animation frames. It is especially useful for blocking out shots.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_dope-sheet_grease-pencil_view.png).
## Channels Region

Section anchor. ^rst-2d3a8b6aec1e136f

The Channels region shows the Grease Pencil object in light blue and its
[layers](../../../grease_pencil/properties/layers.md) in gray.
Layers have the following settings:

**Opacity**
The layer's [opacity](../../../grease_pencil/properties/layers.md#^rst-d86de6fe88003abe).
**[icon omitted: clipuv_hlt] / [icon omitted: clipuv_dehlt] Use Mask**
Toggle the layer's [masks](../../../grease_pencil/properties/layers.md#^rst-10523867745cf7cb) on or off.
**[icon omitted: onionskin_on] / [icon omitted: onionskin_off] Onion Skinning**
Toggle [onion skinning](../../../grease_pencil/properties/onion_skinning.md).
**[icon omitted: hide_off] / [icon omitted: hide_on]**
Toggle layer visibility in the viewport and in render.
Use **Ctrl-LMB** to solo the selected channel.
**[icon omitted: checkbox_hlt] / [icon omitted: checkbox_dehlt] Show all keyframes**
When unchecked, the layer gets frozen in its current state, and moving to
a different keyframe will no longer change its appearance.
**[icon omitted: unlocked] / [icon omitted: locked] Lock**
Locked layers can't be edited.

## Header

Section anchor. ^rst-35423f2ded5da161

**Add New Layer**
Adds a layer.
**Remove Layer**
Removes the active layer.
**Move Layer**
Moves the active layer down/up.

Reference anchor: `bpy.ops.grease_pencil.layer_isolate`. ^rst-7eabe8f8b62d12f0

**Isolate Layers (screen icon)**
Toggle whether the active layer is the only one that can be edited and is visible.
**Isolate Layers (padlock icon)**
Toggle whether the active layer is the only one that can be edited.

### Insert Keyframe

Section anchor. ^rst-4bf5986771883c67

You can press **I** while hovering over the Dope Sheet Editor to insert a keyframe.
It'll create a copy of the active frame if
[Additive Drawing](../../../grease_pencil/modes/draw/introduction.md#^rst-90f3a5fb1bc12ee7) is enabled,
and a blank frame otherwise.

### Copying Frames

Section anchor. ^rst-d00380d9dcf67f7a

It is possible to copy frames from one layer to another,
or from object to object, using the *Copy* and *Paste* tools in the *Key* menu.
Note that keyframes will be pasted into selected layers, so make sure you have a destination layer selected.

## Main Region

Section anchor. ^rst-8f57a61c6638769c

The keyframes can be manipulated like any other data in the *Dope Sheet*.
Interpolated keyframes (alias breakdowns) are visualized as smaller light blue points.

## Sidebar

Section anchor. ^rst-0df492bb584a819e

The Sidebar contains a copy of the Grease Pencil [Layer Properties](../../../grease_pencil/properties/layers.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/dope_sheet/modes/grease_pencil.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/dope_sheet/modes/grease_pencil.html)
