---
title: "Named Layer Selection Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/grease_pencil/read/named_layer_selection.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/read/named_layer_selection.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/read/named_layer_selection.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Named Layer Selection
Reference anchor: `bpy.types.GeometryNodeInputNamedLayerSelection`. ^rst-660e4f90568a5182

# Named Layer Selection Node

Section anchor. ^rst-f65244e8aaf179e5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputNamedLayerSelection.webp).
> Figure option: :align: right
> Figure option: :alt: Named Layer Selection Node.
The *Named Layer Selection* node outputs a Boolean field whose index value is true
for [Grease Pencil layers](../../../../grease_pencil/properties/layers.md) whose name matches a string input.

**Note**
- The specified layer must already exist in the object.
- If no matching layer is found, the selection will be false for all elements.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Name**
The name of the Grease Pencil layer to match.

## Outputs

Section anchor. ^rst-0bd61353978ea2af

**Selection**
A Boolean field for which the index for layers
whose name matches the input string will be true; all others are false.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/read/named_layer_selection.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/grease_pencil/read/named_layer_selection.html)
