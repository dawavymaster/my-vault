---
title: "Vignette Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/camera_lens_effects/vignette.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/vignette.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/vignette.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Vignette
# Vignette Node

Section anchor. ^rst-bf270f63c9e93c32

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeVignette.webp).
> Figure option: :align: right
> Figure option: :alt: Vignette Node.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/vignette.rst#L11).

*Vignette* darkens or fades out the edges of an image to draw attention toward the center.
This effect is often used for artistic or cinematic purposes to create focus, mood, or a sense of depth.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/vignette.rst#L16).

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Image**
Standard color input image.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/vignette.rst#L25).

**Factor**
Controls the overall strength of the vignette effect.
A value of 0 disables the effect, while higher values increase the darkness or intensity of the vignette.

**Feather**
Determines the softness of the vignette transition from the center to the edges.
Higher values result in a smoother, more gradual fade.

### Transform

Section anchor. ^rst-37300b70a9028b57

**Corner Roundness**
Adjusts the shape of the vignette corners.
A value of 0 produces square corners, while 1 makes the vignette fully circular.

**Scale**
Controls the size of the vignette area.
Smaller values make the vignette tighter and more focused near the center.

**Offset**
Shifts the vignette center position along the X and Y axes.
Useful for emphasizing a specific area of the image instead of the center.

**Angle**
Rotates the vignette mask around the image center.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/vignette.rst#L54).

## Outputs

Section anchor. ^rst-7bb5cd4d1df8b1e3

**Image**
The input image with the vignette effect applied.

**Mask**
The generated vignette mask as a grayscale output.
This can be used for custom compositing or to apply the vignette selectively through mix nodes.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/vignette.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/camera_lens_effects/vignette.html)
