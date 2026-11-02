---
title: "Lens Distortion Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/transform/lens_distortion.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/lens_distortion.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/lens_distortion.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Lens Distortion
Reference anchor: `bpy.types.CompositorNodeLensdist`. ^rst-8c1d0796ed5e65b5

# Lens Distortion Node

Section anchor. ^rst-04bf7f5ce6af0642

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeLensdist.webp).
> Figure option: :align: right
> Figure option: :alt: Lens Distortion Node.
Use this node to simulate distortions that real camera lenses produce.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Image**
Standard color input.
**Type**
- :Radial: Radially distorts the image to create a barrel or a Pincushion distortion.
- :Horizontal: Horizontally distorts the image to create a channel/color shifting effect.
**Distortion **Radial****
This creates a bulging or pinching effect from the center of the image.
**Dispersion**
This simulates chromatic aberrations, where different wavelengths of light refract slightly differently,
creating a rainbow colored fringe.
**Jitter**
Adds jitter to the distortion. Faster, but noisier.
**Fit **Radial****
Scales image so black areas are not visible. Only works for positive distortion.

## Outputs

Section anchor. ^rst-617e68818cd89d9e

**Image**
Standard color output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/transform/lens_distortion.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/transform/lens_distortion.html)
