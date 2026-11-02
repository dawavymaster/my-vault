---
title: "Difference Key Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/keying/difference_key.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/difference_key.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/difference_key.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Difference Key
Reference anchor: `bpy.types.CompositorNodeDiffMatte`. ^rst-ff1001f04a824641

# Difference Key Node

Section anchor. ^rst-a72d529c4854c88f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeDiffMatte.webp).
> Figure option: :align: right
> Figure option: :alt: Difference Key Node.
This node produces a matte that isolates foreground content by comparing it with a reference background image.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Image 1**
Contains foreground content against the background that is to be removed.
**Image 2**
The reference background image.
**Tolerance**
Where pixels match the reference background to within the specified threshold, the matte is made transparent.
**Falloff**
Increase to make nearby pixels partially transparent producing a smoother blend along the edges.

## Outputs

Section anchor. ^rst-0bd61353978ea2af

**Image**
Image with its alpha channel adjusted for the keyed selection.
**Matte**
A black-and-white alpha mask of the key.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/difference_key.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/keying/difference_key.html)
