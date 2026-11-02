---
title: "Transfer Mesh Data Layout"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/link_transfer/transfer_mesh_data_layout.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/link_transfer/transfer_mesh_data_layout.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/link_transfer/transfer_mesh_data_layout.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.object.datalayout_transfer`. ^rst-3ac317962875e678

# Transfer Mesh Data Layout

Section anchor. ^rst-dc6250af36c84857

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Link/Transfer Data → Transfer Mesh Data Layout**
Transfers layout of data layer(s) from active to selected meshes.

**Data Type**
Which data to transfer.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_link-transfer_transfer-mesh-data_menu.png).
Data types.

**Exact Match**
Also Delete some data layers from destination if necessary, so that it matches the source exactly.
**Source Layers Selection**
Which layers to transfer, in case of multi-layer types.

**Active Layer**
Only transfer the active data layer.
**All Layers**
Transfer all data layers.

**Destination Layers Matching**
How to match source and destination layers.

**By Name**
Match target data layers to affect by name.
**By Order**
Match target data layers to affect by order (indices).

**See also**
[Data Transfer Modifier](../../../../modeling/modifiers/modify/data_transfer.md)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/link_transfer/transfer_mesh_data_layout.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/link_transfer/transfer_mesh_data_layout.html)
