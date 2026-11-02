---
title: "Implicit Conversion"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/types/utilities/implicit_conversion.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/implicit_conversion.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/implicit_conversion.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

**Source index terms:** Nodes; Implicit Conversion
Reference anchor: `bpy.types.NodeImplicitConversion`. ^rst-9fbb3ffe59a3dfd7

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/implicit_conversion.rst#L3).

# Implicit Conversion

Section anchor. ^rst-6f23cd4dee86337d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_NodeImplicitConversion.webp).
> Figure option: :align: right
> Figure option: :alt: Implicit Conversion Node
The *Implicit Conversion* node converts an input value to another socket type.

Blender normally performs compatible type conversions automatically when
connecting sockets of different types. This node allows those conversions
to be represented explicitly in the node tree, making the conversion visible
and controllable.

It can be useful for debugging node setups, clarifying how values are converted,
or forcing a specific conversion behavior.

**See also**
To understand the behavior and supported socket conversions,
see [nodes-sockets-conversion](../../parts.md#^rst-c1f62a930e410cc4).

## Inputs

Section anchor. ^rst-35f89338c25ee025

**Value**
The value to be converted.

The input socket type corresponds to the selected *Data Type*.

## Properties

Section anchor. ^rst-4f8c51e4ce379cd4

**Data Type**
Determines the socket type that the input value will be converted to.
See [bpy.types.NodeLink](../../parts.md#^rst-de0de26a50686833) for a full list of socket types.

The available options depend on the node tree type.

## Outputs

Section anchor. ^rst-dd8fb767d710e375

**Value**
The converted value.

The output socket type matches the selected *Data Type*.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/utilities/implicit_conversion.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/types/utilities/implicit_conversion.html)
