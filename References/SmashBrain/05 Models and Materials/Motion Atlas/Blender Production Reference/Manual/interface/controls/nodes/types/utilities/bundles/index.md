---
title: "Node Bundles"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/types/utilities/bundles/index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

Reference anchor: `nodes-typed-bundles`. ^rst-3cc4f87cd5dbf790

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/index.rst#L2).

# Node Bundles

Section anchor. ^rst-c7fc0b66f047d840

A *bundle* is a container that groups multiple values into one socket.
This makes it possible to pass many values through
a single link, similar to a *struct* in programming.

Bundles reduce the number of exposed inputs and outputs in a node group,
and can contain mixed data types such as geometry, fields, values, objects,
or even nested bundles.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface-nodes-bundle-example.png).
> Figure option: :align: center
A cube and cylinder combined into a bundle, then separated again.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/index.rst#L22).

## Nodes

Section anchor. ^rst-d71e60d66f94005a

The following nodes are provided for working with bundles:

**Contents**
> Contents option: :maxdepth: 1
- [Combine Bundle Node](combine_bundle.md)
- [Join Bundle Node](join_bundle.md)
- [Separate Bundle Node](separate_bundle.md)
-----

**Contents**
> Contents option: :maxdepth: 1
- [Get Bundle Item Node](get_bundle_item.md)
- [Get Nested Bundle Paths Node](get_nested_bundle_paths.md)
- [Store Bundle Item Node](store_bundle_item.md)
-----

**Contents**
> Contents option: :maxdepth: 1
- [Typed Bundle](typed_bundle.md)
Bundle nodes allow adding or removing an arbitrary number of sockets,
with flexible type support.

Bundles can be attached to geometry using the
[Get Geometry Bundle Node](../../../../../../modeling/geometry_nodes/geometry/read/get_geometry_bundle.md) and
[Set Geometry Bundle Node](../../../../../../modeling/geometry_nodes/geometry/write/set_geometry_bundle.md).
These can be used to pass bundled data between modifiers and objects.

## Typed Bundles

Section anchor. ^rst-6f2a909ab1c7a79d

A typed bundle is a bundle that contains a special *Type* item identifying
its purpose. The type is stored as a string and allows node groups to
recognize bundles without relying on their internal structure.

Using types makes bundles easier to exchange between node groups and
different Geometry Nodes modifiers, since a node group can search for a
specific type rather than assuming a particular bundle layout.

Bundles can also contain other bundles, allowing complex data to be
organized hierarchically.

### Creating Typed Bundles

Section anchor. ^rst-93b943551e2dcd71

The [Add Typed Bundle](typed_bundle.md#^rst-e62b7c2b773b4a53) operator
creates a typed bundle by constructing a bundle containing the required *Type* item.

**Important**
The string item named `Type` is reserved for identifying typed bundles.
It should not be used for any other purpose within a bundle.

### Searching Typed Bundles

Section anchor. ^rst-82ca53eec88cdd23

The [Get Nested Bundle Paths](get_nested_bundle_paths.md) node searches a
bundle hierarchy for bundles with a matching type.

This allows node groups to locate typed bundles even when they are nested
inside other bundles.

For example, a geometry may contain multiple bundles describing different
components. A node group can search for all bundles of a particular type
without requiring them to exist at a fixed location.

## Usage

Section anchor. ^rst-fd0e2b5e09f12f43

Bundles are useful in many workflows:

- **Simplified interfaces** -- group inputs into a single socket for clarity.
- **Physics simulations** -- package all entities and constraints for a solver.
- **Declarative systems** -- store complex structured data for evaluation later.
- **Texture sets** -- combine PBR maps (Base Color, Roughness, Normal) into one socket.

## Socket Syncing

Section anchor. ^rst-9683c467221ec1bd

Bundles use socket names to match their inputs and outputs.
If two bundle nodes are connected but have mismatched signatures,
Blender can offer to sync them automatically.

- Sync happens automatically when a node is connected for the first time.
- Existing sockets are never updated automatically to avoid overwriting data.
- A [icon omitted: file_refresh] button (*Sync Sockets*) button appears in the node header when a mismatch is detected,
allowing manual synchronization.

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/types/utilities/bundles/index.html)
