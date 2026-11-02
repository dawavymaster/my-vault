---
title: "Closure to List Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/list/closure_to_list.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/closure_to_list.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/closure_to_list.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Closure to List
Reference anchor: `bpy.types.GeometryNodeClosureToList`. ^rst-b2db20dd45a2f9fe

# Closure to List Node

Section anchor. ^rst-0ea474b644e25f10

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeClosureToList.webp).
> Figure option: :align: center
> Figure option: :alt: Closure to List node.
The *Closure to List* node evaluates a closure multiple times and stores the
resulting values in a list.

This is useful for generating lists procedurally, where each iteration can
produce a different value based on the current index or other inputs.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Count**
The number of elements to generate in the output list.

**Closure**
The closure that is evaluated once for each list element.

## Properties

Section anchor. ^rst-9a876201842db5dd

### Items

Section anchor. ^rst-5a538da393b8a262

A list of all items evaluated from the input closure.

Each item definition creates a corresponding list output.

**Socket Type**
The data type of the values stored in the generated list.

**Shape**
The data structure used for the list items. This can be any supported
socket shape, such as single values, fields or grids.

## Outputs

Section anchor. ^rst-b1d4c860aaae23f9

Each item defined in the node properties creates a separate list output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/closure_to_list.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/list/closure_to_list.html)
