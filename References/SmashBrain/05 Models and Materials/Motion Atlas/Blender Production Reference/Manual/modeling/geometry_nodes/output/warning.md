---
title: "Warning Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/output/warning.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/output/warning.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/output/warning.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Warning
Reference anchor: `bpy.types.GeometryNodeWarning`. ^rst-b7999f23409f9598

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/output/warning.rst#L3).

# Warning Node

Section anchor. ^rst-9d9b8b29e6ebbf21

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeWarning.webp).
> Figure option: :align: right
> Figure option: :alt: Warning Node.
The *Warning* node outputs a custom message that is displayed when the node tree
is evaluated.

This allows node groups to communicate expectations, assumptions, or error
conditions, such as required input ranges, missing data, or unsupported
configurations.

By default, warnings are propagated through parent node groups.
This behavior can be controlled with the
[bpy.types.Node.warning_propagation](../../../interface/controls/nodes/node_editors.md#^rst-c2d714de19508f8f) setting on each node.

## Inputs

Section anchor. ^rst-e74ada6439f09ea8

**Show**
Controls whether the warning is displayed.

When disabled, the warning is suppressed.

**Message**
Text of the warning message.

This can be used to describe invalid inputs, required conditions,
or other information relevant to users of the node group.

## Properties

Section anchor. ^rst-c3923c1d988caced

**Warning Type**
Severity of the warning.

The warning type also determines the icon used when the message is displayed.

**:Info:**
Informational message that does not indicate a problem.
**:Warning:**
Indicates a potential issue that may produce unexpected results.
**:Error:**
Indicates an invalid configuration that is likely to produce incorrect results.

## Outputs

Section anchor. ^rst-e6899a0e2436ac9b

**Show**
Passes through the *Show* input.

This can be used to combine or forward warning conditions to other nodes.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/output/warning.rst#L65).

## Usage

Section anchor. ^rst-87b0bc13ca2c0b22

When used inside a Geometry Nodes tree, warnings are displayed in the
[modifiers-geometry-nodes-warnings](../../modifiers/geometry_nodes.md#^rst-41ca04bc394d85fe) panel of the Geometry Nodes modifier.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/output/warning.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/output/warning.html)
