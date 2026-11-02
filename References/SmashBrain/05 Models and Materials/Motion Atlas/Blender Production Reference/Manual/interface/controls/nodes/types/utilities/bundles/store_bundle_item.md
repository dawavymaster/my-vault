---
title: "Store Bundle Item Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/types/utilities/bundles/store_bundle_item.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/store_bundle_item.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/store_bundle_item.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

**Source index terms:** Nodes; Store Bundle Item Node
Reference anchor: `bpy.types.NodeStoreBundleItem`. ^rst-6bdba505a5415aeb

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/store_bundle_item.rst#L3).

# Store Bundle Item Node

Section anchor. ^rst-cb3e612361eb9503

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_NodeStoreBundleItem.webp).
> Figure option: :align: right
> Figure option: :alt: Store Bundle Item Node
The *Store Bundle Item* node writes a value into a bundle at a specified path.
If an item already exists at the given path, it is replaced.
If the path does not exist, it is created automatically.

This node is commonly used to build or modify bundles incrementally,
allowing heterogeneous data to be grouped and passed through node networks.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Bundle**
The input bundle to store data into.

**Path**
The path identifying where the item will be stored inside the bundle.
Paths are written using slash-separated to represent bundles inside other bundles.
(for example: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/store_bundle_item.rst) or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/store_bundle_item.rst)).

**Item**
The value to store at the specified path.
The data type and structure of this input are defined by the node properties.

## Properties

Section anchor. ^rst-532d9d798f62bf99

**Socket Type**
The [data type](../../../../../../modeling/geometry_nodes/attributes_reference.md#^rst-633b14f2afe27db7) of the *Item* input.
This determines the type of data that can be stored in the bundle.

**Shape**
Defines the data structure supported by the *Item* input, such as a *Single* value,
*Field*, or *Grid*.
The shape determines how the data is evaluated and stored in the bundle.

This option is available in the Sidebar.

## Outputs

Section anchor. ^rst-43e488fb80f063ff

**Bundle**
The resulting bundle containing the stored item.

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/store_bundle_item.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/types/utilities/bundles/store_bundle_item.html)
