---
title: "Tone Map Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/adjust/tone_map.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/tone_map.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/tone_map.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Tone Map
Reference anchor: `bpy.types.CompositorNodeTonemap`. ^rst-fe82e580b4a7e8ed

# Tone Map Node

Section anchor. ^rst-2258201bf01c730c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeTonemap.webp).
> Figure option: :align: right
> Figure option: :alt: Tone Map Node.
Tone mapping is used to map high dynamic range colors into a more limited dynamic
range supported by the display, while preserving the appearance as much as possible.

This is a legacy node. It is recommended to use view transforms in the
color management settings instead, and output linear high dynamic range images
from the compositor instead of low dynamic range.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Image**
HDR (High Dynamic Range) image.
**Type**
Algorithm used for tone mapping:

**:Rh Simple:**
A simplified Reinhard tone mapping operator that uses the image's average luminance.
Suitable for quick and general-purpose tone mapping.
**:R/D Photoreceptor:**
A more complex algorithm modeling human photoreceptor response,
allowing finer adjustments in adaptation, contrast, and color correction.
**Intensity **R/D Photoreceptor****
If less than zero, darkens image; otherwise, makes it brighter.
**Contrast **R/D Photoreceptor****
Set to 0 to use estimate from input image.
**Light Adaptation **R/D Photoreceptor****
If 0, global; if 1, based on pixel intensity.
**Chromatic Adaptation **R/D Photoreceptor****
If 0, same for all channels; if 1, each independent.
**Key **Rh Simple****
The value the average luminance is mapped to.
**Balance **Rh Simple****
Normally always 1, but can be used as an extra control to alter the brightness curve.
**Gamma **Rh Simple****
If not used, set to 1.

## Outputs

Section anchor. ^rst-348f796e7ce17104

**Image**
LDR (Low Dynamic Range) image.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/tone_map.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/adjust/tone_map.html)
