---
title: "Group Output"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/output/group_output.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/output/group_output.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/output/group_output.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Group Output
# Group Output

Section anchor. ^rst-45b2947be09c3954

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_NodeGroupOutput.webp).
> Figure option: :align: right
> Figure option: :alt: Group Output Node.
The *Group Output* node defines the final output of a node group.
It determines which values are passed out of the node group to the parent node tree
(or to the renderer, in the case of the Compositor).

In the Compositor, this node defines the image result that is sent to the renderer or to
image output after rendering.

This node is updated automatically after each evaluation or render,
and updates interactively when connected inputs are changed—provided that all inputs are fully evaluated.

**Note**
If multiple *Group Output* nodes are present in a node tree, only the **active** one is used.
All others will show a "Unused Output" warning.
The active output can be changed in the *header* of the node.

## Inputs

Section anchor. ^rst-d333af2103d4d175

By default, the node has no input sockets.
Sockets appear when outputs are defined for the node group in the *Group* tab of the sidebar
(or when dragging a connection onto the blank socket area).

Each input corresponds to a group output socket that can be exposed to the parent node tree.

**Note**
In the Compositor, only the first image input is used as the final render result.
Any additional sockets will be ignored.

## Properties

Section anchor. ^rst-e87f662c0158f8a5

See [nodes-groups-properties-sockets](../../../interface/controls/nodes/groups.md#^rst-8955f98fbf850073).

## Outputs

Section anchor. ^rst-44e71bb7d40a89ed

This node has no output sockets.
Its sole purpose is to define which values leave the node group.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/output/group_output.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/output/group_output.html)
