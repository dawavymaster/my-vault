---
title: "Geometry Nodes Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/geometry_nodes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/geometry_nodes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/geometry_nodes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Geometry Nodes Modifier
Reference anchor: `bpy.types.NodesModifier`. ^rst-3f4afc79247cdc25

# Geometry Nodes Modifier

Section anchor. ^rst-c3526a08ff68db43

The *Geometry Nodes* modifier creates a modifier with a node group which defines its functionality.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_geometry-nodes_panel.png).
A new Geometry Nodes modifier with a new node group.

This modifier is supported by mesh, curve, text, and volume objects.

## Options

Section anchor. ^rst-d1f53f98dfb7a676

**Node Group**
A [Node Group](../../interface/controls/nodes/groups.md) with the geometry input and output.
Those are respectively what is received and passed to the previous and next modifier in the stack.
See [Nodes](../geometry_nodes/index.md) for all available nodes.

**Inputs**
A list of the node group's inputs which can have unique values even
if the group is shared among multiple modifiers.

Reference anchor: `bpy.ops.object.geometry_nodes_input_attribute_toggle`. ^rst-ec6dc15a61421aeb

If the input is connected to a [Field](../geometry_nodes/fields.md) socket,
there will be a toggle to switch between using a single value for the input or
using an attribute on the input geometry. Using an attribute for input means the
value can be different for every element.

The attribute name used by default when using the node group in a modifier for the first
time is defined in the [node group inputs panel](../../interface/controls/nodes/groups.md).

**Note**
The [attribute domain](../geometry_nodes/attributes_reference.md#^rst-61216617675fb2cb) and the data type used to access the attribute is defined by the
node the input is connected to.

Reference anchor: `modifiers-geometry-nodes-warnings`. ^rst-41ca04bc394d85fe

### Warnings

Section anchor. ^rst-e8f7ae2d1ddef49d

Nodes that show a warning message in the node editor will also show that message here.

Custom warning messages can be created using the [Warning Node](../geometry_nodes/output/warning.md).

### Output Attributes

Section anchor. ^rst-aed45fe741330983

By connecting a field socket to the group output node,
you can create custom [Attributes](../geometry_nodes/attributes_reference.md)
from a [Field](../geometry_nodes/fields.md) output of any node in the node tree.
The domain of the attribute must be specified in the group node's output properties.
Note, this does not work with [Instanced Data](../geometry_nodes/instances.md).

The attribute name used by default when using the node group in a modifier for the first
time is defined in the [node group outputs panel](../../interface/controls/nodes/groups.md).

This panel is hidden unless the output node has attribute sockets.

Reference anchor: `geometry_nodes-manage_panel`. ^rst-83efc8edc13f2556

### Manage

Section anchor. ^rst-1b91fd248006a797

Displays options for managing data within the node group,

Reference anchor: `bpy.types.NodesModifier.show_manage_panel`. ^rst-84eaec519e2849bb

The *Manage* panel can be hidden by disabling *Show Manage Panel*
in the modifier's header options.
This controls whether the panel is shown for that specific modifier.

To disable the panel by default for new modifiers created from a node group asset,
toggle [bpy.types.GeometryNodeTree.show_modifier_manage_panel](../../interface/controls/nodes/groups.md#^rst-79b885431cd47d0c)
in the node group's properties.

#### Bake

Section anchor. ^rst-ce1419a667648c5a

**Bake Target**
Specifies where baked data should be stored. This can be overridden for individual bakes.

**:Packed:**
The baked data is packed into the .blend file. So no separate file is necessary.
**:Disk:**
The baked data is stored in a separate directory on disk.

Reference anchor: `bpy.types.NodesModifier.bake_directory`. ^rst-5f92427dae65d50d

**Bake Path**
Location on disk where the baked data for
[Simulation Zones](../geometry_nodes/simulation/simulation_zone.md)
and [Bake Nodes](../geometry_nodes/geometry/operations/bake.md) are stored.

**See also**
[Geometry Node Baking](../geometry_nodes/baking.md)
Reference anchor: `modifiers-geometry-nodes-named-attributes`. ^rst-4e26666bde0f2ad5

#### Named Attributes

Section anchor. ^rst-e6ee2fd811619d32

This panel displays information about all custom named attributes used by the node group.
More information is available in the
[geometry nodes inspection page](../geometry_nodes/inspection.md#^rst-00330a932901a861).

Reference anchor: `bpy.ops.object.geometry_nodes_move_to_nodes`. ^rst-abe6df731d539ae4

## Move to Nodes Operator

Section anchor. ^rst-086522bccf165cff

Creates a new geometry node tree with the name of the current node tree with `.wrapper` appended to the name.
This operation moves all inputs and outputs from the old modifier into a new node group.
In order for this operator to function, there **must** be a Group Input **and** a Group Output
each with a Geometry socket attached to the node group.
This action causes all *Output Attributes* to become *Internal Dependencies* utilizing the
[Store Named Attribute Node](../geometry_nodes/attribute/store_named_attribute.md).
All modifier "inputs" will then also become inputs of the newly created node group.

This operator is useful to easily allow a node tree to be reused in other trees
or to mark it as an [Asset](../../glossary/index.md#^rst-a09f0572375cddac) to be reused in other projects.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/geometry_nodes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/geometry_nodes.html)
