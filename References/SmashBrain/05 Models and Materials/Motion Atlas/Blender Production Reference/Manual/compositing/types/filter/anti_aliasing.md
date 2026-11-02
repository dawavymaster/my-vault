---
title: "Anti-Aliasing Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/filter/anti_aliasing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/anti_aliasing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/anti_aliasing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Anti-Aliasing
Reference anchor: `bpy.types.CompositorNodeAntiAliasing`. ^rst-bba0d6b043767f4d

# Anti-Aliasing Node

Section anchor. ^rst-531d93a9ba16f97a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeAntiAliasing.webp).
> Figure option: :align: right
> Figure option: :alt: Anti-Aliasing Node.
The Anti-Aliasing node smooths away jagged edges.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Image**
Standard color input.

**Threshold**
Controls edge detection sensitivity across the whole image.

**Contrast Limit**
Controls contrast level to consider when detecting edges.

The human eye does not perceive all edges equally. For instance,
it tends to mask low contrast edges in the presence of much higher contrasts in the surrounding area.
Therefore, applying anti-aliasing to unperceived edges will produce artifacts.
This option quantifies the difference between low contrast and high contrast neighboring edges.

**Corner Rounding**
Detect corners to help preserve the original shape.
Setting *Corner Rounding* to 0 means no corner detection and no corner rounding will take place.
The higher the value the better corners will be preserved, i.e. resemble original image.

## Outputs

Section anchor. ^rst-150843fd17d35476

**Image**
Standard color output.

## Examples

Section anchor. ^rst-00457088353ec191

**Table: The Anti-Aliasing node has three properties shown here. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_antialiasing-node_example-1-threshold.gif).
> Figure option: :align: center
Changing threshold affects all edges.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_antialiasing-node_example-2-contrast_limit.gif).
> Figure option: :align: center
Changing contrast limit affects neighboring edges below contrast limit.

**Table: The effect of corner rounding. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_antialiasing-node_example-3-corner_rounding-off.png).
Corner detection and rounding off (set to 0).
Notice how corners are smoothed because they are treated as artifacts.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_antialiasing-node_example-3-corner_rounding-on.png).
Full corner detection and rounding preserves the sharp edges around the corner.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/anti_aliasing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/filter/anti_aliasing.html)
