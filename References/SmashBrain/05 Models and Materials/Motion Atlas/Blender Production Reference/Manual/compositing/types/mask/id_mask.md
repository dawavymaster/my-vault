---
title: "ID Mask Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/mask/id_mask.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/mask/id_mask.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/mask/id_mask.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; ID Mask
Reference anchor: `bpy.types.CompositorNodeIDMask`. ^rst-bb4aa4907c8b5343

# ID Mask Node

Section anchor. ^rst-67d959d532853023

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeIDMask.webp).
> Figure option: :align: right
> Figure option: :alt: ID Mask Node.
The *ID Mask Node* creates a mask for a particular object or material in the render.
It relies on the *Object Index* or *Material Index* [render pass](../../../render/layers/passes.md),
which is only available when rendering with Cycles.

**See also**
This node is superseded by the [Cryptomatte Node](cryptomatte.md).
Cryptomatte is more versatile and is supported by both Cycles and EEVEE.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**ID Value**
Input for the *Object Index* or *Material Index* render pass.
Once a pass is enabled, it can be accessed through the *IndexOB* or *IndexMA* slot of the
[Render Layers Node](../input/scene/render_layers.md).
**Index**
The index for which to create a mask. This index can be configured for objects at
**Properties → Object → Relations → Pass Index**,
and for materials at **Properties → Material → Settings → Pass Index**.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_converter_id-mask_relations-panel.png).
Object Pass Index.

**[Anti-Aliasing](../../../glossary/index.md#^rst-405bd1c1aae40c90)**
Whether to smooth the mask edges.

## Outputs

Section anchor. ^rst-2bbeec486521dcca

**Alpha**
A grayscale image that's white where the object exists and black where it does not.

## Example

Section anchor. ^rst-b36e2e8a1a7d0f7d

In the example below, the left and right cubes are assigned a *Pass Index* of 1 and 2 respectively.
We extract a mask for the left cube, then use it to turn that cube red with a
[Mix Color](../color/mix_color.md). The masks for the other Pass Indexes are also shown.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_converter_id-mask_example.png).
ID Mask node example.

## Limitations

Section anchor. ^rst-04c7a38a79c33cbe

- [Volume Objects](../../../modeling/volumes/introduction.md) are not supported.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/mask/id_mask.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/mask/id_mask.html)
