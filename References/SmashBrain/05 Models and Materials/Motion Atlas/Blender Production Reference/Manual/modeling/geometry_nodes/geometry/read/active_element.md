---
title: "Active Element Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/read/active_element.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/active_element.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/active_element.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Active Element
Reference anchor: `bpy.types.GeometryNodeToolActiveElement`. ^rst-9fdd33f88b5c2faf

# Active Element Node

Section anchor. ^rst-169a1fa5fcc3235b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeToolActiveElement.webp).
> Figure option: :align: right
> Figure option: :alt: Active Element node.
The *Active Element* node outputs the index of the [Active](../../../../glossary/index.md#^rst-ba5d4c21c3e5957a) point, edge, face, or layer.

**Note**
This node can only be used in the [Tool context](../../tools.md#^rst-ae0e9531332d51a2).

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

This node has no inputs.

## Properties

Section anchor. ^rst-ce94b80f3fc45034

**Domain**
Which [domain](../../attributes_reference.md#^rst-61216617675fb2cb) to return the index of.

## Outputs

Section anchor. ^rst-9327edf4fa2dc434

**Index**
Index of the active element in the specified domain.

**Exists**
True if an active element exists in the mesh, false otherwise

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/active_element.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/read/active_element.html)
