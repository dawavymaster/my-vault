---
title: "Brightness/Contrast Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/adjust/bright_contrast.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/bright_contrast.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/bright_contrast.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Brightness/Contrast
Reference anchor: `bpy.types.CompositorNodeBrightContrast`. ^rst-8d2ec21ef50f4661

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/bright_contrast.rst#L3).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/bright_contrast.rst#L4).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/bright_contrast.rst#L6).

# Brightness/Contrast Node

Section anchor. ^rst-046eeff3f79eaba6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeBrightContrast.webp).
> Figure option: :align: right
> Figure option: :alt: Brightness/Contrast Node.
## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Image**
Standard color input.
**Brightness**
An additive-type factor by which to increase the overall brightness
of the image. Use a negative number to darken an image.
**Contrast**
A scaling type factor by which to make brighter pixels brighter, but keeping the darker pixels dark.
Higher values make details stand out. Use a negative number to decrease the overall contrast in the image.

## Outputs

Section anchor. ^rst-ca25c01d63546b2d

**Image**
Standard color output.

## Notes

Section anchor. ^rst-e0c8f8339637e990

It is possible that this node will put out a value set that has values beyond the normal range,
i.e. values greater than one and less than zero.
If you will be using the output to mix with other images in the normal range,
you should clamp the values using the Map Value node (with the Min and Max enabled),
or put through a Color Ramp node (with all normal defaults).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_bright-contrast_clamp-values.png).
> Figure option: :width: 600px
Clamp the values to normal range.

Either of these nodes will scale the values back to normal range.
In the example image, we want to intensify the specular pass.
The bottom thread shows what happens if we do not clamp the values;
the specular pass has a value much less than one in the dark areas;
when added to the medium gray, it makes black. Passing the brightened image through either
the Map Value or the Color Ramp node produces the desired effect.

## Example

Section anchor. ^rst-51be31fd6cb70a90

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_bright-contrast_basic-example.png).
> Figure option: :width: 600px
A basic example.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/bright_contrast.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/adjust/bright_contrast.html)
