---
title: "Combine Bundle Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/types/utilities/bundles/combine_bundle.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/combine_bundle.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/combine_bundle.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

**Source index terms:** Nodes; Combine Bundle Node
Reference anchor: `bpy.types.NodeCombineBundle`. ^rst-10d3d712afdaf9d6

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/combine_bundle.rst#L4).

# Combine Bundle Node

Section anchor. ^rst-a12cffd90ce37fdc

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_NodeCombineBundle.webp).
> Figure option: :align: right
> Figure option: :alt: Combine Bundle Node
The *Combine Bundle* node creates a new [Bundle](index.md)
from multiple input values.
Each input becomes an element of the bundle, identified by its socket name.
Values can be accessed in other parts of the node tree using the
[Separate Bundle](separate_bundle.md)

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

The node can contain an arbitrary number of input sockets.
Each socket can be given a custom name and type. Supported types include (but not limited to):

- Geometry
- Objects
- Values (e.g. float, integer, boolean, vector, color)
- Fields
- Nested Bundles

## Properties

Section anchor. ^rst-5507724d085b0e7d

Properties are available in the *Node* tab of the Sidebar.

**Sync Sockets**
Updates the current node to match the socket signature of the connected nodes.
Use this after renaming, adding, or removing sockets.

**Define Signature**
Locks the current item list and types to stabilize interfaces when publishing node groups.
When enabled, adding/removing items is disabled until the option is turned off.

### Bundle Items

Section anchor. ^rst-ac5a6ed0208159bd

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

Section anchor. ^rst-7acfd95429516729

**Bundle**
The resulting bundle containing all defined inputs.

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/combine_bundle.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/types/utilities/bundles/combine_bundle.html)
