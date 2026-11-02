---
title: "Cryptomatte Node (Legacy)"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/mask/cryptomatte_legacy.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/mask/cryptomatte_legacy.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/mask/cryptomatte_legacy.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Cryptomatte (Legacy)
Reference anchor: `bpy.types.CompositorNodeCryptomatte`. ^rst-e41516eda6790c06

# Cryptomatte Node (Legacy)

Section anchor. ^rst-afbe2cba4f1fea7a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeCryptomatte.webp).
> Figure option: :align: right
> Figure option: :alt: Cryptomatte Node.
The Cryptomatte node uses the Cryptomatte standard to efficiently create mattes for compositing.
Cycles and EEVEE output the required render passes, which can then be used in the Compositor
or another compositor with Cryptomatte support to create masks for specified objects.

Unlike the Material and Object Index passes, the objects to isolate are selected in compositing,
and mattes will be anti-aliased and take into account effects like motion blur and transparency.

**Important**
The Cryptomatte Legacy node is deprecated and replaced by
[Cryptomatte Node](cryptomatte.md).
The legacy node will be removed in a future Blender release.

## Inputs

Section anchor. ^rst-3c913407e636edd1

**Image**
Standard color input.
**Crypto Passes**
Each crypto layer will be given its own render pass;
each of these render passes must be connected to one of these crypto layer inputs.
By default there are only four layers, see [Adding/Removing Layers](cryptomatte_legacy.md#^rst-e98fc503726d5d80) to add more.

## Properties

Section anchor. ^rst-532d9d798f62bf99

**Add/Remove**
Adds/Removes an object or material from matte, by picking a color from the *Pick* output.
**Matte ID**
List of object and material crypto IDs to include in matte.
This can be used for example to quickly clear all mattes by deleting the text
or used to copy-and-paste crypto IDs from other software.

## Outputs

Section anchor. ^rst-dd8fb767d710e375

**Image**
A colored output of the input image with the matte applied to only include selected layers.
**Matte**
A black-and-white alpha mask of the all the selected crypto layers.
**Pick**
A colored representation of the Cryptomatte pass which can be used
with a Viewer node to select which crypto passes are used to create the matte image.

## Usage

Section anchor. ^rst-9824cccc4e5b4479

1. Enable Cryptomatte Object render pass in the Passes panel, and render.
1. In the compositing nodes, create a Cryptomatte node and
    link the Render Layer matching Image and Cryptomatte passes to it.
1. Attach a Viewer node to the Pick output of the Cryptomatte node.
1. Use the Cryptomatte Add/Remove button to sample objects in the Pick Viewer node.
1. Use the Matte output of the Cryptomatte node to get the alpha mask.

### Adding/Removing Layers

Section anchor. ^rst-e98fc503726d5d80

By default there are only four crypto layers available as inputs to the Cryptomatte node.
You can add or remove layer inputs through
**Sidebar → Item → Properties → Add/Remove Crypto Layer**.
These operators will add/remove layers from the bottom of the pass inputs.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/mask/cryptomatte_legacy.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/mask/cryptomatte_legacy.html)
