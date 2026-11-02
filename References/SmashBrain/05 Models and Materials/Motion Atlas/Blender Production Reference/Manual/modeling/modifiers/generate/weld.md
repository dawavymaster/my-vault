---
title: "Weld Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/weld.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/weld.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/weld.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Weld Modifier
Reference anchor: `bpy.types.WeldModifier`. ^rst-e4ef59aae5f5019d

# Weld Modifier

Section anchor. ^rst-ce299c927bca90cd

The *Weld* modifier looks for groups of vertices within a threshold and merges them,
collapsing the surrounding geometry.

## Options

Section anchor. ^rst-616c905428bb9eb8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_weld_panel_connected.png).
> Figure option: :align: center
> Figure option: :width: 300px
The Weld modifier.

**Mode**
Method for choosing which vertices are merged.

- :All: Merge includes all geometry including loose parts.
- :Connected: Merge only includes attached geometry i.e. the modifier will not merge loose parts together.

**Distance**
Maximum distance that the vertices must have each other to be merged.

**Only Loose Edges **Connected Mode****
Only collapse short edges which are not adjacent to any face.
This is useful for example to stitch the seams used in cloth simulations.

**Vertex Group**
When the *Vertex Group* option is selected, only vertices with weight above zero will be affected by the modifier.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be merged by the modifier.

The setting reverses the weight values of the group.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/weld.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/weld.html)
