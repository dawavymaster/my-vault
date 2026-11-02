---
title: "Double Edge Mask Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/mask/double_edge_mask.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/mask/double_edge_mask.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/mask/double_edge_mask.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Double Edge Mask
Reference anchor: `bpy.types.CompositorNodeDoubleEdgeMask`. ^rst-2b98cced016ff93f

# Double Edge Mask Node

Section anchor. ^rst-093898f937c6496e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeDoubleEdgeMask.webp).
> Figure option: :align: right
> Figure option: :alt: Double Edge Mask Node.
The *Double Edge Mask* node creates a gradient between two masks.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Outer Mask**
A mask representing the outside shape, which will fade from black at its edges
to white at the *Inner Mask*.
**Inner Mask**
A mask representing the inside shape, which will be fully white.
**Images Edges**
The edges of the image that intersects the outer mask will be considered edges
of the outer mask. Otherwise, the outer mask will be considered open-ended.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_matte_double-edge-mask_in.png).
Disabled.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_matte_double-edge-mask_bleed.png).
Enabled.

**Only Inside Outer**
Only edges of the inner mask that lie inside the outer mask will be considered.
Otherwise, all edges of the inner mask will be considered.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_matte_double-edge-mask_all.png).
Disabled.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_matte_double-edge-mask_adjacent.png).
Enabled.

## Outputs

Section anchor. ^rst-43e488fb80f063ff

**Mask**
Standard mask output.

## Example

Section anchor. ^rst-51be31fd6cb70a90

[Double Edge Mask Example Video ](https://www.youtube.com/watch?v=VcjEfoNIHZs)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/mask/double_edge_mask.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/mask/double_edge_mask.html)
