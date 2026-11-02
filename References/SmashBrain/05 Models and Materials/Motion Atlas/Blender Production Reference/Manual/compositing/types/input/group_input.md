---
title: "Group Input Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/input/group_input.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/group_input.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/group_input.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Group Input
# Group Input Node

Section anchor. ^rst-d92f206fb918970f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_NodeGroupInput.webp).
> Figure option: :align: right
> Figure option: :alt: Group Input Node.
The *Group Input* node provides access to input sockets of a node group.
It acts as the entry point for data passed into the group from the outside,
such as images, values, or other data types.

Additional input sockets can be added or removed from the *Group Input* node
through the *Group* panel in the Sidebar or by using the group interface editor
in the Node Editor header. When the node group is used in another compositor tree,
the sockets defined in *Group Input* appear as input sockets on the *Group* node itself.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

This node has no inputs.

## Properties

Section anchor. ^rst-a02d65067e7aa069

See [nodes-groups-properties-sockets](../../../interface/controls/nodes/groups.md#^rst-8955f98fbf850073).

## Outputs

Section anchor. ^rst-366d8d5ae34debe0

**Image**
The default image input for the node group, available when the group is created.
It can be used to feed images or render layers into the group.

Any additional inputs defined in the node group's interface will appear here as output sockets.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/group_input.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/input/group_input.html)
