---
title: "Bit Math Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/math/bit_math.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/bit_math.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/bit_math.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Bit Math
Reference anchor: `bpy.types.FunctionNodeBitMath`. ^rst-28cdede89cff493c

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/bit_math.rst#L3).

# Bit Math Node

Section anchor. ^rst-9c5711bc61ea842c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeBitMath.webp).
> Figure option: :align: right
> Figure option: :alt: Bit Math Node.
The *Bit Math* node performs bitwise operations on 32-bit integer values.
It is useful for low-level data manipulation and logic operations.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**A**
The first integer input. Used by all operations.
**B**
The second integer input. Only used by operations that require two inputs (*And*, *Or*, *Exclusive Or*).
**Shift**
The number of bits to shift or rotate. Used only for *Shift* and *Rotate* operations.

## Properties

Section anchor. ^rst-80ddd3af6ce5dede

**Operation**
The bitwise operation to apply:

- :And: Returns a value where the bits of A and B are both set.
- :Or: Returns a value where the bits of either A or B are set.
- :Exclusive Or: Returns a value where only one of A or B has the bit set (XOR).
- :Not: Inverts the bits of A. Equivalent to `-A - 1` in decimal.
- :Shift: Shifts the bits of A by the amount specified in *Shift*. Positive shifts are to the left; negative to the
right.
- :Rotate: Rotates the bits of A by the amount specified in *Shift*. Positive rotates left; negative rotates right.

## Output

Section anchor. ^rst-d5b137b0b5719344

**Value**
The result of the bitwise operation.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/bit_math.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/math/bit_math.html)
