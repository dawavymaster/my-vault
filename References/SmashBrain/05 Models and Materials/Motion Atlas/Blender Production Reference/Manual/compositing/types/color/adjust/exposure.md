---
title: "Exposure Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/adjust/exposure.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/exposure.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/exposure.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Exposure
Reference anchor: `bpy.types.CompositorNodeExposure`. ^rst-6bbc10b07b70a436

# Exposure Node

Section anchor. ^rst-4988a44728aac46d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeExposure.webp).
> Figure option: :align: right
> Figure option: :alt: Exposure Node.
The Exposure Node adjusts the brightness of an image using a camera exposure parameter.

**See also**
The exposure can also be adjusted in the scene [Color Management](../../../../render/color_management/displays_views.md#^rst-de9beb5f690a2590).

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Image**
Standard color input.
**Exposure**
Scalar factor to adjust the exposure of the image.

## Outputs

Section anchor. ^rst-0bd61353978ea2af

**Image**
Standard color output.

## Examples

Section anchor. ^rst-632eb4506c5504be

In the example below, the Exposure node is used to increase the brightness of the window area using a mask.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_exposure_example.png).
Example of an Exposure node.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/adjust/exposure.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/adjust/exposure.html)
