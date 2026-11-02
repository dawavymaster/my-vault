---
title: "Node Closures"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/types/utilities/closure/index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/closure/index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/closure/index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.node.sockets_sync`. ^rst-70f7f717eadc3dad

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/closure/index.rst#L2).

# Node Closures

Section anchor. ^rst-687935126be4fa0b

A *closure* allows passing custom functionality into a node group.
It acts like a function input, enabling user-defined behavior to be evaluated inside another node tree.

Closures make node groups more flexible and reusable by letting users inject part of a node network into another.
This allows building higher-level tools where specific parts of a process can be customized without modifying the
group itself.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/nodes_closure_example_scatter_functions.png).
> Figure option: :align: center
Using a closure to customize tree scattering within a terrain generator.

## Overview

Section anchor. ^rst-e6cac19924bceec0

Closures are a socket type that represent callable node graphs.
They define a set of inputs and outputs that can be evaluated inside another node group through the
[Evaluate Closure](evaluate_closure.md) node.

When a closure is connected, its internal node graph is *injected* into the evaluation of the node group where it is
used. This allows procedural systems to remain flexible while exposing clear, customizable control points.

Closures can be thought of as function parameters for node groups.
They let users define operations that can be executed in a controlled environment defined by the parent node tree.

**Note**
Recursive closures are limited by the geometry nodes stack limit to prevent
excessive recursion depth and stack overflows.

The stack limit can be adjusted in the user preferences:
[bpy.types.PreferencesSystem.nodes_stack_limit](../../../../../../editors/preferences/system.md#^rst-a6b3ac1dc97098e3)

## Nodes

Section anchor. ^rst-fa1865d17eaf7e0b

Closures are created and evaluated with the following nodes:

**Contents**
> Contents option: :maxdepth: 1
- [Closure](closure.md)
- [Evaluate Closure](evaluate_closure.md)
## Socket Syncing

Section anchor. ^rst-0b8ef38c7f9a58f7

Closure nodes use socket names to match their inputs and outputs.
If two closure nodes are connected but have mismatched signatures, Blender can offer to sync them automatically.

- Sync happens automatically when a node is connected for the first time.
- Existing sockets are never changed automatically to avoid overwriting user data.
- A [icon omitted: file_refresh] button (*Sync Sockets*) button appears in the node header when a mismatch is detected,
allowing manual synchronization.

## Example

Section anchor. ^rst-d7d98434cb34a3bc

Closures are useful when part of a node group's logic should be user-defined.
For example, a terrain generator can use a closure to define tree placement:

- The [Evaluate Closure](evaluate_closure.md)
node is placed where tree instances are distributed.
- A closure input is exposed on the group's interface.
- A [Closure](closure.md)
node is connected defining any custom placement logic.

When the closure is evaluated, the contents of the connected node graph
are executed inside the context of the terrain generator.
This allows the generator to provide stable infrastructure
(e.g., scattering, masks, attributes) while users supply their own functional behavior.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/nodes_closure_example.png).
> Figure option: :align: center
A terrain generator node group using closures for custom tree placement.

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/closure/index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/types/utilities/closure/index.html)
