---
title: "Get Bundle Item Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/types/utilities/bundles/get_bundle_item.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/get_bundle_item.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/get_bundle_item.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

**Source index terms:** Nodes; Get Bundle Item Node
Reference anchor: `bpy.types.NodeGetBundleItem`. ^rst-25d299fa83a96c50

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/get_bundle_item.rst#L3).

# Get Bundle Item Node

Section anchor. ^rst-dc67d2eb23a734a0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_NodeGetBundleItem.webp).
> Figure option: :align: right
> Figure option: :alt: Get Bundle Item Node
The *Get Bundle Item* node retrieves a value stored inside a bundle using a string path.
Bundles are used to group heterogeneous data together, and this node allows accessing
individual items from such a structure.

If the requested path does not exist in the bundle, a default value is returned and the
*Exists* output is set to false.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Bundle**
The input bundle to retrieve data from.

**Path**
The path identifying the item inside the bundle.
Paths are written using slash-separated to represent bundles inside other bundles.
(for example: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/get_bundle_item.rst) or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/get_bundle_item.rst)).

**Remove**
If enabled, the retrieved item is removed from the bundle before it is passed through
to the *Bundle* output.

## Properties

Section anchor. ^rst-532d9d798f62bf99

**Socket Type**
The [data type](../../../../../../modeling/geometry_nodes/attributes_reference.md#^rst-633b14f2afe27db7) of the retrieved item.
This determines the type of the *Item* output socket.

**Shape**
Defines the data structure supported by the *Item* output, such as a *Single* value,
*Field*, or *Grid*.
The shape determines how the data is evaluated and passed through the node network.

This option is available in the Sidebar.

## Outputs

Section anchor. ^rst-43e488fb80f063ff

**Bundle**
The resulting bundle after optionally removing the retrieved item.

**Item**
The value retrieved from the bundle at the specified path.
If the path does not exist, this outputs the default value for the selected socket type.

**Exists**
Outputs *True* if an item was found at the given path, otherwise *False*.

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/bundles/get_bundle_item.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/types/utilities/bundles/get_bundle_item.html)
