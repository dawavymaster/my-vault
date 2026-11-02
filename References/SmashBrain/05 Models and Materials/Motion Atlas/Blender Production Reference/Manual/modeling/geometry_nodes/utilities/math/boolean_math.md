---
title: "Boolean Math Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/math/boolean_math.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/boolean_math.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/boolean_math.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Boolean Math
Reference anchor: `bpy.types.FunctionNodeBooleanMath`. ^rst-ca3dc728d3c79b51

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/boolean_math.rst#L3).

# Boolean Math Node

Section anchor. ^rst-c0a6b804fd07d196

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeBooleanMath.webp).
> Figure option: :align: right
> Figure option: :alt: Boolean Math Node.
The *Boolean Math* node performs a basic logical operation on its inputs.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Boolean**
Two standard Boolean inputs.

## Properties

Section anchor. ^rst-1dd00a087c43e303

**Mode**
**:And:**
True when both inputs are true.
([AND ](https://en.wikipedia.org/wiki/AND_gate))
**:Or:**
True when at least one input is true.
([OR ](https://en.wikipedia.org/wiki/OR_gate))
**:Not:**
Opposite of the input.
([NOT ](https://en.wikipedia.org/wiki/NOT_gate))
**:Not And:**
(True when at least one input is false.
[NAND ](https://en.wikipedia.org/wiki/NAND_gate))
**:Nor:**
True when both inputs are false.
([NOR ](https://en.wikipedia.org/wiki/NOR_gate))
**:Equal:**
True when both inputs are equal. Also known as "exclusive nor".
([XNOR ](https://en.wikipedia.org/wiki/XNOR_gate))
**:Not Equal:**
([XOR ](https://en.wikipedia.org/wiki/XOR_gate))
True when both inputs are different. Also known as "exclusive or".
**:Imply:**
True unless the first input is true and the second is false.
([IMPLY ](https://en.wikipedia.org/wiki/IMPLY_gate))
**:Subtract:**
True when the first input is true and the second is false. Also known as ""not imply".
([NIMPLY ](https://en.wikipedia.org/wiki/NIMPLY_gate))

## Output

Section anchor. ^rst-b8b88bb2518411b2

**Boolean**
Standard Boolean output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/boolean_math.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/math/boolean_math.html)
