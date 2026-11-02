---
title: "Separate Bundle Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/types/utilities/bundles/separate_bundle.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/separate_bundle.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/separate_bundle.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

**Source index terms:** Nodes; Separate Bundle
Reference anchor: `bpy.types.NodeSeparateBundle`. ^rst-49ee688847881c73

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/separate_bundle.rst#L4).

# Separate Bundle Node

Section anchor. ^rst-c76bea9ad24c4d08

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_NodeSeparateBundle.webp).
> Figure option: :align: right
> Figure option: :alt: Separate Bundle Node
The *Separate Bundle* node extracts individual values from a
[Bundle](index.md).
Each output corresponds to an element in the bundle, identified by its socket name.

This node is the counterpart of the
[Combine Bundle](combine_bundle.md)
node and is typically used to retrieve structured data that was previously grouped together.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Bundle**
The input bundle that contains all grouped values.

## Properties

Section anchor. ^rst-cc94cb0e8a22d7be

Properties are available in the *Node* tab of the Sidebar.

**Sync Sockets**
Updates the current node to match the socket signature of the connected nodes.
Use this after renaming, adding, or removing sockets.

**Define Signature**
Locks the current item list and types to stabilize interfaces when publishing node groups.
When enabled, adding/removing items is disabled until the option is turned off.

### Bundle Items

Section anchor. ^rst-1f908863c6e59e1e

**List of bundle items**
Displays one entry per element in the bundle.
Double-click to rename.

**Add Item**
Add a new socket to the bundle.
**Remove Item**
Delete the selected socket.

**Type**
The data type for the selected item (e.g. Float, Vector, Geometry, Object, Bundle).
For value types, a default value control is shown and used when the socket is unlinked.

## Outputs

Section anchor. ^rst-c47945b425b90fb2

This node has a dynamic set of output sockets. Each socket outputs the value of the corresponding
bundle item, using the item's name and type as defined in the bundle.

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/separate_bundle.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/types/utilities/bundles/separate_bundle.html)
