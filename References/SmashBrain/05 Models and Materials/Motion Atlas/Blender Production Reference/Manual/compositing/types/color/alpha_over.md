---
title: "Alpha Over Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/alpha_over.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/alpha_over.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/alpha_over.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Alpha Over
Reference anchor: `bpy.types.CompositorNodeAlphaOver`. ^rst-a0e0c321b527f755

# Alpha Over Node

Section anchor. ^rst-cf1b460e1c1b7377

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeAlphaOver.webp).
> Figure option: :align: right
> Figure option: :alt: Alpha Over Node
The *Alpha Over* node composites two images by layering the *Foreground* image over the *Background*,
using standard alpha blending operations.

This node is commonly used to combine rendered elements, overlays, or visual effects in a single image,
such as placing text, logos, or transparent effects over footage.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Background**
The background image.
**Foreground**
The foreground image to be placed over the background.
**Factor**
Controls the opacity of the foreground image, from 0 (fully transparent) to 1 (fully opaque).
**Type**
Determines the alpha compositing method:

**:Over:**
The standard alpha-over operation.
The foreground is placed over the background based on its alpha channel.
**:Disjoint Over:**
Similar to *Over*, but assumes the background has been held out by the foreground,
resulting in cleaner edges when compositing multiple layers.
**:Conjoint Over:**
Similar to *Over*, but assumes the foreground overlaps or extends into the background.
Useful when the foreground is more opaque but not fully opaque.
**Straight Alpha**
Specifies whether the foreground uses *straight* alpha (non-premultiplied) instead of *premultiplied* alpha.
Most images in the compositor are premultiplied, so this should remain disabled in most cases.
Enable it only if the foreground has been explicitly converted to straight alpha form.

## Outputs

Section anchor. ^rst-bf8c7535ad208cb9

**Image**
The combined image after alpha compositing.

## Examples

Section anchor. ^rst-a22a271db38f4db0

### Disjoint / Conjoint / Over

Section anchor. ^rst-1a3813b289b605aa

The example below shows how different alpha compositing types affect the blending of multiple layers.
Four image layers are assembled using the *Disjoint*, *Conjoint*, and *Over* methods
to create depth between overlapping elements.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_alpha-over_example2.webp).
Assembling a composite image using Alpha Over.

### Fade In

Section anchor. ^rst-79e7151769c94adc

This example uses a [Time Curve Node](../input/scene/time_curve.md)
to gradually animate the *Factor* input of the *Alpha Over* node from 0 to 1 over 30 frames.
The result is a smooth fade-in of text over a background image.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_alpha-over_example.png).
> Figure option: :width: 600px
Animated fade-in effect using Alpha Over.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/alpha_over.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/alpha_over.html)
