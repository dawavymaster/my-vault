---
title: "Render Layers Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/input/scene/render_layers.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/scene/render_layers.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/scene/render_layers.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Render Layers
Reference anchor: `bpy.types.CompositorNodeRLayers`. ^rst-f0bc573a82c24682

# Render Layers Node

Section anchor. ^rst-a256d66249225a3b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeRLayers.webp).
> Figure option: :align: right
> Figure option: :alt: Render Layers Node.
The *Render Layers* node renders a [View Layer](../../../../render/layers/introduction.md)
from a scene and outputs its image and any enabled
[render passes](../../../../render/layers/passes.md) to the compositor.
This allows render results to be combined, processed, or composited with other
images and render layers.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

This node has no input sockets.

## Properties

Section anchor. ^rst-ce94b80f3fc45034

**Scene**
The scene for which to render a view layer.

**View Layer**
The view layer to render. The button next to the dropdown re-renders it immediately.

**Hint**
To use the composited output of another scene instead of its raw render
passes, first render that scene to a multilayer image format such as
[OpenEXR](../../../../files/media/image_formats.md). The resulting image can then be
loaded using the [Image](../image.md) node.

## Outputs

Section anchor. ^rst-2bbeec486521dcca

**Image**
The combined rendered image.

**Alpha**
The alpha channel of the rendered image.

Additional outputs corresponding to the render passes enabled for the selected view layer.

**Note**
The [Viewport Compositor](../../../../editors/3dview/display/shading.md#^rst-c5b988e7017143fb)
only provides render pass outputs when using EEVEE. With other render
engines, these outputs are empty.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/scene/render_layers.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/input/scene/render_layers.html)
