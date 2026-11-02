---
title: "Evaluate Closure"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/types/utilities/closure/evaluate_closure.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/closure/evaluate_closure.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/closure/evaluate_closure.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

**Source index terms:** Nodes; Evaluate Closure
Reference anchor: `bpy.types.NodeEvaluateClosure`. ^rst-6d763274003e5772

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/closure/evaluate_closure.rst#L3).

# Evaluate Closure

Section anchor. ^rst-a9805264a198cdd7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_NodeEvaluateClosure.webp).
> Figure option: :align: right
> Figure option: :alt: Evaluate Closure Node
The *Evaluate Closure* node executes a connected
[Closure Zone](closure.md).
It acts as the *call site* of the closure, running its internal node graph and returning the resulting values.

Closures enable dynamic and customizable node groups by allowing users to pass procedural logic into another node
tree. When the *Evaluate Closure* node runs, the connected closure is evaluated within the current context, matching
its input and output sockets by name.

Common uses for the *Evaluate Closure* node include:

- Allowing user-defined behaviors inside procedural systems (e.g. custom scattering, placement rules, or shading
logic).
- Injecting logic into reusable node groups for advanced effects.
- Providing optional customization inputs for high-level node-based tools.

## Inputs

Section anchor. ^rst-35f89338c25ee025

**Closure**
The closure to evaluate.
This input expects a connection from a
[Closure Zone](closure.md).
If no closure is connected, the node operates in *pass-through mode* (see below).

### Interface

Section anchor. ^rst-bf69ba30515950f4

The node can define additional inputs manually, which are matched by name to the corresponding inputs of the connected
closure. When the closure is connected, these sockets automatically sync to reflect the closure's defined interface.

## Properties

Section anchor. ^rst-92d55eba732acce3

The *Evaluate Closure* node does not have functional properties, but its input and output interface can be managed in
the *Node* tab of the Sidebar.

**Sync Sockets**
Updates the current node to match the socket signature of the connected nodes.
Use this after renaming, adding, or removing sockets.

**Define Signature**
Marks the node as defining a closure signature to be used by other closure nodes. Ensures consistent input and
output definitions across related closures.

### Input Items

Section anchor. ^rst-97b896572424969f

**List of input sockets**
Displays one entry per socket defined in the closure. Double-click to rename.

**Add Item**
Add a new input socket to the closure interface.

**Remove Item**
Delete the selected input socket.

**Type**
The data type for the selected socket (e.g. Float, Vector, Geometry, Object, Bundle).
For value types, a default value field appears and is used when the socket is unlinked.

**Shape**
Defines the data structure supported by the input socket, such as a *Single* value, *Field*, or *Grid*.
The shape determines how the data is evaluated and passed through the node network.
See [interface-controls-nodes-socket_shape](../../../parts.md#^rst-b5345842268e2729) for more information.

### Output Items

Section anchor. ^rst-a9a746737b893b2a

**List of output sockets**
Displays one entry per output socket. Double-click to rename.

**Add Item**
Add a new output socket to the node.

**Remove Item**
Delete the selected output socket.

**Type**
The data type for the selected socket (e.g. Float, Vector, Geometry, Object, Bundle).
For value types, a default value field appears and is used when the socket is unlinked.

## Outputs

Section anchor. ^rst-11feab9e61dcc20b

The outputs of the *Evaluate Closure* node depend on its current configuration:

- **When a closure is connected** -- Each output corresponds to an output socket of the *Closure Zone* with the same
name.
- **When no closure is connected** -- Outputs are defined manually through the *Output Items* section of the Sidebar.

## Behavior

Section anchor. ^rst-d65f89c4988b94ca

When executed, this node evaluates the connected closure's internal node graph.
All input values are passed into the closure by name, and all resulting values are returned through the corresponding
outputs.

If no closure is connected, or if the node is muted, *Evaluate Closure* automatically passes through any matching
inputs and outputs by name. This *pass-through mode* makes closures optional and allows node groups to function even
without one.

Evaluation occurs in the local context of the node tree where *Evaluate Closure* resides, inheriting relevant fields,
attributes, and geometry data.

## Usage

Section anchor. ^rst-0b09a39c2215462e

The *Evaluate Closure* node is typically used to make a node group partially customizable while maintaining a stable,
reusable framework.

For example, a terrain generator might use *Evaluate Closure* to define how trees are distributed across a landscape:

1. Inside the generator group, replace the fixed tree placement logic with an *Evaluate Closure* node.
1. Expose the closure input on the group's interface.
1. In the main node tree, connect a *Closure Zone* defining the desired tree distribution behavior.

Whenever the closure is evaluated, the connected node graph runs within the terrain generator's context, producing a
customized result.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/nodes_closure_example.png).
> Figure option: :align: center
Example: custom tree distribution using *Evaluate Closure*.

## Socket Syncing

Section anchor. ^rst-083828daebea7648

Closures rely on matching socket names to connect inputs and outputs correctly.
If the connected *Closure Zone* and *Evaluate Closure* nodes have mismatched signatures, Blender can synchronize them
automatically.

- A sync icon appears when the socket layout differs.
- Clicking the icon updates sockets to match the connected closure.
- Automatic syncing occurs the first time a closure is connected.
- Existing sockets are never modified automatically afterward to prevent data loss.

## Limitations

Section anchor. ^rst-b11b5020f95277d2

- Viewer and inspection nodes may not display accurate values when closures are evaluated in multiple contexts.
- Captured external values are read-only and cannot be modified inside the evaluation.
- Closures currently cannot access attributes or data outside their evaluation context.

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/closure/evaluate_closure.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/types/utilities/closure/evaluate_closure.html)
