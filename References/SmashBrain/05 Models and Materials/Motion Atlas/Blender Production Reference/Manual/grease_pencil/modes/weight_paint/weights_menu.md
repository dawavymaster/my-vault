---
title: "Weights Menu"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/weight_paint/weights_menu.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/weight_paint/weights_menu.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/weight_paint/weights_menu.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Weights Menu

Section anchor. ^rst-971957d45b9a8b16

**UI reference**
:Mode:      Edit Mode
:Menu:      **Weights**
This page covers many of the tools in the *Weights* menu.

Reference anchor: `bpy.ops.grease_pencil.vertex_group_normalize_all`. ^rst-b6e372d6e0121b24

## Normalize All

Section anchor. ^rst-ef753065d0d27805

**UI reference**
:Mode:      Edit Mode
:Menu:      **Weights → Normalize All**
For each point, this tool makes sure that the sum of the weights across all vertex groups is equal to 1.
It normalizes all of the vertex groups, except for locked groups, which keep their weight values untouched.

**Lock Active**
Keep the values of the active group while normalizing all the others.

Reference anchor: `bpy.ops.grease_pencil.vertex_group_normalize`. ^rst-7ba6c07e7ce6868c

## Normalize

Section anchor. ^rst-8297877812e916a0

**UI reference**
:Mode:      Edit Mode
:Menu:      **Weights → Normalize**
This tool only works on the active vertex group.
All points keep their relative weights, but the entire set of weights is scaled up
such that the highest weight value is 1.0.

Reference anchor: `bpy.ops.grease_pencil.weight_invert`. ^rst-8efc3a4d62dc2ae1

## Invert

Section anchor. ^rst-cd0ccd00914042f5

**UI reference**
:Mode:      Edit Mode
:Menu:      **Weights → Invert**
Replaces each weight of the selected vertex group by × -1.0 weight.

Examples:

- Original 1.0 converts to 0.0
- Original 0.5 remains 0.5
- Original 0.0 converts to 1.0

Reference anchor: `bpy.ops.grease_pencil.vertex_group_smooth`. ^rst-eabd3e8aa296d1a3

## Smooth

Section anchor. ^rst-25aff91990bbe69c

**UI reference**
:Mode:      Edit Mode
:Menu:      **Weights → Smooth**
Smooths the weights of the active vertex group.

Reference anchor: `bpy.ops.grease_pencil.weight_sample`. ^rst-45fcd18df11bc66f

## Sample Weight

Section anchor. ^rst-482b86dfd411cbae

**UI reference**
:Mode:      Edit Mode
:Menu:      **Weights → Sample Weight**
:Shortcut:  **Shift-X**
Adjust the Weight of the [Draw](tools.md)
tool to the weight of the vertex under the mouse cursor.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/weight_paint/weights_menu.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/weight_paint/weights_menu.html)
