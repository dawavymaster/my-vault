---
title: "Posterize"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/creative/posterize.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/posterize.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/posterize.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Posterize
Reference anchor: `bpy.types.CompositorNodePosterize`. ^rst-a44fa024567e2f40

# Posterize

Section anchor. ^rst-943495167e3a1719

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodePosterize.webp).
> Figure option: :align: right
> Figure option: :alt: Posterize Node.
The *Posterize Node* reduces the number of colors in an image, converting
smooth gradients into sharp transitions.
This node is useful for generating masks in particular for rotoscoping.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Image**
Standard color input.
**Steps**
The number of colors per channel;
A value of 8 will result in $8^3 = 512$ total colors.

## Outputs

Section anchor. ^rst-e697f29e7a1775d0

**Image**
Standard color output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/posterize.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/creative/posterize.html)
