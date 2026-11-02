---
title: "Color Spill Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/keying/color_spill.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/color_spill.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/color_spill.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Color Spill
Reference anchor: `bpy.types.CompositorNodeColorSpill`. ^rst-0df78e24b750477f

# Color Spill Node

Section anchor. ^rst-f9f8258b6558a245

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeColorSpill.webp).
> Figure option: :align: right
> Figure option: :alt: Color Spill Node.
The *Color Spill* node is used to suppress unwanted color casts—typically green or blue;
caused by light reflecting from a chroma key (green or blue screen) onto the subject.

This "spill" is common in compositing workflows and can give a subject an unnatural colored tint.
The node reduces the influence of the selected color channel,
removing the excess and restoring a more natural appearance.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Image**
The input RGBA image to be processed.

**Factor**
Blend factor for how strongly the node affects the image.
A value of 1.0 fully applies the effect; lower values blend with the original.

**Spill Channel**
Selects which channel to reduce:

- :R: Suppress red spill.
- :G: Suppress green spill (common for green screens).
- :B: Suppress blue spill (common for blue screens).

**Limit Method**
Chooses the method for spill reduction:

- :Simple: Compares the *Limiting Channel* channel to the others and reduces it if it is higher.
- :Average: Uses the average of the other two channels to set the limit for the despill channel.

**Limit Channel **Simple****
When using the *Simple* algorithm, you can choose which channel(s) to use as a reference for limiting:

- :R: Use red as the reference.
- :G: Use green as the reference.
- :B: Use blue as the reference.

**Limit Strength**
Specifies the limiting strength of the limit channel.

### Spill Strength

Section anchor. ^rst-5038194db26e4fbf

If enabled, the spill strength for each color channel can be specified.
If disabled, the spill channel will have a unit scale, while other channels will be zero.

**Strength**
Specifics the spilling strength of each color channel.

## Outputs

Section anchor. ^rst-a76df83f5e9e73f0

**Image**
The image with the corrected channels.

## Example

Section anchor. ^rst-1d5c5dca7b8f7935

Results with the nodes applied to an image from
the [Mango Open Movie ](https://mango.blender.org/).

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_matte_color-spill_example-before.jpg).
Before: green border and green reflections.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_matte_color-spill_example-after.jpg).
After: no unwanted green.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/color_spill.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/keying/color_spill.html)
