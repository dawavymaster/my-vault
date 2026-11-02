---
title: "Dot Dash Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/generate/dash.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/dash.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/dash.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Dot Dash Modifier
Reference anchor: `bpy.types.GreasePencilDashModifierData`. ^rst-0f7233ad50c31396

# Dot Dash Modifier

Section anchor. ^rst-b68152f6a95bb3b6

The *Dot Dash* modifier generates dot dash segments from the original stroke.

## Options

Section anchor. ^rst-aae30a6bdce6daef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_dash_panel.png).
> Figure option: :align: right
The Dot Dash modifier.

**Offset**
Determines the starting offset of the pattern.

**Segment**
Makes up individual stroke of a dot dash pattern.

Use the plus/minus button on the side of the list to add/remove segments.

**Dash**
The number of consecutive points from the original stroke to include in this segment.
**Gap**
The number of points skipped after the segment ends.
**Radius**
The factor to apply to the original point's radius for the new points.
**Opacity**
The factor to apply to the original point's opacity for the new points.
**Material Index**
Use this index on generated segment, use -1 for existing material.
**Use Cyclic**
Close the segment.

### Influence Filters

Section anchor. ^rst-895d27d02b7fbd92

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/dash.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/generate/dash.html)
