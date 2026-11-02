---
title: "Enable Output Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/types/output/enable_output.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/output/enable_output.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/output/enable_output.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.NodeEnableOutput`. ^rst-6e825f6d0547db55

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/output/enable_output.rst#L2).

# Enable Output Node

Section anchor. ^rst-be80d5aefc2592bd

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_NodeEnableOutput.webp).
> Figure option: :align: right
> Figure option: :alt: Enable Output Node
The *Enable Output* node toggles the visibility and value
of a socket for a [Node Group](../../groups.md) outputs.
It can be used to conditionally show or hide outputs from a node group depending on an input value or condition.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Enable**
A boolean field controlling whether the connected output socket is visible and active.
When *False*, the corresponding output socket in the group is hidden.
**Value**
The value to pass to the output when it is enabled.
This input can be any supported data type depending on the node's *Data Type* property.

## Properties

Section anchor. ^rst-80ddd3af6ce5dede

**Data Type**
The data type of the *Value* input and *Value* output.
This determines what kind of data the node passes through (e.g. *Float*, *Vector*, *Color*, *Geometry*, etc.).

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Value**
The same data as the *Value* input when *Enable* is *True*.
When *Enable* is *False*, the output is disabled and not available to the group output.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/output/enable_output.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/types/output/enable_output.html)
