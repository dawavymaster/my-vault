---
title: "Bake Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/bake.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/bake.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/bake.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Bake
Reference anchor: `bpy.types.GeometryNodeBake`. ^rst-9493367aabe6aa96

# Bake Node

Section anchor. ^rst-e40dfe6db44b72f6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeBake.webp).
> Figure option: :align: right
> Figure option: :alt: Bake node.
The *Bake* node allows saving and loading intermediate geometries.
This node bakes parts of the node tree for better performance.

The data format used to store geometry data is not considered to be an import/export format.
Volume objects, however, are saved using the OpenVDB file format which can be used interoperably.

**Important**
- It's not guaranteed that data written with one Blender version can be read by another Blender version.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Geometry**
Standard geometry input, which is used as the default bake item.
More bake items can be added by dragging sockets into the blank socket or in the *Bake Items* panel.
Items can be renamed by **Ctrl-LMB** on the socket name or in the nodes *Properties* panel.

## Bake Items

Section anchor. ^rst-edecbe2a8e81b98c

**UI reference**
:Editor:    Geometry Node Editor
:Panel:     **Sidebar → Node → Bake Items**
The *Bake Items* panel is used to manage the input sockets
of the node thus also managing what data is baked.

Reference anchor: `bpy.types.GeometryNodeBake.active_index`. ^rst-05f155acce872655

**Bake Items List**
Used to manage the inputs and outputs of the bake node.
Items can be added, removed, renamed, and sorted.

**Socket Type**
The data ([bpy.types.NodeLink](../../../../interface/controls/nodes/parts.md#^rst-de0de26a50686833)) of the input/output.

**Attribute Domain**
The [attribute domain](../../attributes_reference.md#^rst-61216617675fb2cb) used to evaluate the input field on.

**Is Attribute**
Bake item is an attribute stored on a geometry.

## Properties

Section anchor. ^rst-9fc53e9f6e0a610d

**Note**
Some properties can only be edited in the Properties panel
(**Sidebar → Node → Properties**).

**Bake Mode**
The *Bake* node can calculate the geometry of a single frame or an animation.

**:Animation:**
Bakes the geometry data for multiple frames.
By default the scene frame range is used, however, a *Custom Range* can also be defined.
- :Still: Bakes the geometry data of the current frame.

**Bake**
Performs all necessary geometry calculations and saves the data on disk or packed into the .blend file.

**Pack/Unpack**
Packs or unpacks already baked data. When unpacking, there are different options to control where the data will
be stored. The options are the same as for the [Unpack Resources](../../../../files/blend/packed_data.md#^rst-49969f230aaf91fe) operator.

**[icon omitted: trash] Delete Geometry Node Bake**
Deletes the bake data.

**Bake Target**
Specifies where the baked data should be stored.

**:Inherit from Modifier:**
The setting is copied from the modifier that contains the bake node. This is the default.
**:Packed:**
The baked data is packed into the .blend file. So no separate file is necessary.
**:Disk:**
The baked data is stored in a separate directory on disk.

**Custom Path**
Specify a path where the baked data should be stored manually.

**Bake Path**
Location on disk where the baked data is stored.
Note, this path is also used for [simulation zones](../../simulation/simulation_zone.md).

**Custom Range **Animation****
Override the simulation frame range from the scene.

**Start, End**
The start and end frame numbers for the custom range.

## Outputs

Section anchor. ^rst-569f5b368dbe3106

For each input, the same output is added to act as a pass through.

**Geometry**
Standard geometry output, which is used as the default bake item.
More bake items can be added by dragging sockets into the blank socket or in the *Bake Items* panel.
Items can be renamed by **Ctrl-LMB** on the socket name or in the nodes *Properties* panel.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/bake.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/bake.html)
