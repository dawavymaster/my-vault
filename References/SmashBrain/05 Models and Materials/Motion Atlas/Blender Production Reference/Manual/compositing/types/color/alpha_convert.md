---
title: "Alpha Convert Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/alpha_convert.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/alpha_convert.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/alpha_convert.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Alpha Convert
Reference anchor: `bpy.types.CompositorNodePremulKey`. ^rst-35ad5a49ad5f5a0a

# Alpha Convert Node

Section anchor. ^rst-e7463fe04fe4d222

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodePremulKey.webp).
> Figure option: :align: right
> Figure option: :alt: Alpha Convert Node.
The *Alpha Convert Node* converts the alpha channel format of an image.

For compositing and rendering, [Premultiplied Alpha](../../../glossary/index.md#^rst-333aa3170f032c3f) is the standard in Blender.
Render layers will be premultiplied alpha, and images loaded into rendering
or compositing will be converted to this.

If you want to do a compositing operation with straight alpha,
the *Alpha Convert* node can be used. Typically this would be a color correction operation
where it might give better results working on RGB channels without alpha.
If the alpha is converted to straight in the Compositor,
it should be converted back to premultiplied before the *Group Output* node,
otherwise some artifacts might occur.

## Inputs

Section anchor. ^rst-3c913407e636edd1

**Image**
Standard color input.
**Type**
The direction of convert alpha.
For details on the difference between both ways to store alpha values see [Alpha Channel](../../../glossary/index.md#^rst-d714d34d3fc1b4f7).

**:To Premultiplied:**
Converts from [Straight Alpha](../../../glossary/index.md#^rst-4f809640d4352647) to [Premultiplied Alpha](../../../glossary/index.md#^rst-333aa3170f032c3f).
**:To Straight:**
Converts from [Premultiplied Alpha](../../../glossary/index.md#^rst-333aa3170f032c3f) to [Straight Alpha](../../../glossary/index.md#^rst-4f809640d4352647).

## Outputs

Section anchor. ^rst-6f890506f1209385

**Image**
Standard color output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/alpha_convert.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/alpha_convert.html)
