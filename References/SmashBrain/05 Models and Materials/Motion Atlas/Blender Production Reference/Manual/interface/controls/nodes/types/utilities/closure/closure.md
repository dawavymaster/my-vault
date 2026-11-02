---
title: "Closure"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/types/utilities/closure/closure.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/closure/closure.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/closure/closure.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

**Source index terms:** Nodes; Closure
Reference anchor: `bpy.types.NodeClosureInput`. ^rst-815ff3d192f569db

Reference anchor: `bpy.types.NodeClosureOutput`. ^rst-408890925958b243

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/closure/closure.rst#L4).

# Closure

Section anchor. ^rst-fd72175c07e9e0fc

The *Closure* node defines a zone that encapsulates a reusable section of nodes behaving like a function.
It specifies inputs, outputs, and internal logic that can be executed elsewhere in the node tree using an
[Evaluate Closure](evaluate_closure.md) node.

Closures allow users to pass custom procedural logic into node groups, making tools more modular and adaptable.
Instead of duplicating or editing an existing group, a closure can expose user-defined behavior while preserving
the structure of the main system.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/nodes_closure_zone.png).
> Figure option: :align: center
An empty closure zone.

## Inputs

Section anchor. ^rst-da0f922a9edd5595

Closures define their own inputs, which act as parameters for the internal node logic.
These inputs can be created by dragging the blank input socket into another socket or by adding sockets manually in
the node's properties. Each input defines a parameter that the closure can receive when it is evaluated elsewhere.

## Properties

Section anchor. ^rst-53407c235084421a

The *Closure* node does not have functional properties of its own, but its interface is configurable through the
*Node* tab in the Sidebar. Inputs and outputs can be added, removed, and renamed to define the closure's signature.

**Sync Sockets**
Updates the current node to match the socket signature of the connected nodes.
Use this after renaming, adding, or removing sockets.

**Define Signature**
Marks the current zone as the source of a closure signature that other nodes can reference. This ensures consistent
input and output definitions across multiple closure instances.

### Input Items

Section anchor. ^rst-9b5d1e3ca7a53bba

**List of input sockets**
Displays one entry per socket defined in the closure. Double-click an entry to rename it.

**Add Item**
Add a new input socket to the closure.

**Remove Item**
Delete the selected input socket.

**Type**
Defines the data type for the selected socket (e.g. Float, Vector, Geometry, Object, Bundle).
For value types, a default value control appears and is used when the socket is unlinked.

**Shape**
Defines the data structure supported by the input socket, such as a *Single* value, *Field*, or *Grid*.
The shape determines how the data is evaluated and passed through the node network.
See [interface-controls-nodes-socket_shape](../../../parts.md#^rst-b5345842268e2729) for more information.

### Output Items

Section anchor. ^rst-68a1494fdc4fd130

Available when the closure's output zone is selected.

**List of output sockets**
Displays one entry per socket defined in the closure output. Double-click to rename.

**Add Item**
Add a new output socket to the closure.

**Remove Item**
Delete the selected output socket.

**Type**
Defines the data type for the selected socket (e.g. Float, Vector, Geometry, Object, Bundle).
For value types, a default value control appears and is used when the socket is unlinked.

**Shape**
Defines the data structure supported by the input socket, such as a *Single* value, *Field*, or *Grid*.
The shape determines how the data is evaluated and passed through the node network.
See [interface-controls-nodes-socket_shape](../../../parts.md#^rst-b5345842268e2729) for more information.

## Outputs

Section anchor. ^rst-3e72d9287e124daa

Closures define outputs that return values to the node tree in which they are evaluated.
Outputs can be created by dragging a socket from within the zone into the blank socket on the closure's output, or by
adding sockets manually in the node's properties.

## Usage

Section anchor. ^rst-6e9998a22e9691ce

Closures define reusable logic that can be injected into another node tree. They are commonly used in procedural
systems where part of the behavior should remain user-defined.

Typical use cases include:

- Defining a custom scattering rule for a terrain generator.
- Describing how to distribute or modify instances procedurally.
- Providing adjustable mappings, field evaluations, or transformation logic.

### Using External Values

Section anchor. ^rst-35bb9bc0bb499b46

Closures can *capture* values from outside their zone. A captured value is stored as part of the closure definition
and remains available even when the closure is evaluated in a different context.

Captured values make it possible to preserve external parameters—such as scale, density, or color—without creating
explicit input sockets. This makes closures cleaner and easier to reuse in different node trees.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/nodes_closure_external_input.png).
> Figure option: :align: center
Capturing an external input value inside a closure.

### Example

Section anchor. ^rst-792e4a2de5197205

1. In a terrain generator node group, replace the tree distribution logic with an
    [Evaluate Closure](evaluate_closure.md) node.
1. Expose the closure input on the group's interface.
1. In the main node tree, create a *Closure Zone* and connect it to that input.
1. Inside the closure zone, define the desired tree placement logic.

When the generator evaluates the closure, the custom distribution defined in the zone is executed instead of the
default behavior.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/nodes_closure_example_scatter_functions.png).
> Figure option: :align: center
A *Closure Zone* defining a custom distribution pattern for tree scattering.

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/closure/closure.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/types/utilities/closure/closure.html)
