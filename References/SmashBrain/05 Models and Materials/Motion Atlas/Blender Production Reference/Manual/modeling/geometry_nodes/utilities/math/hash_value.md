---
title: "Hash Value Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/math/hash_value.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/hash_value.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/hash_value.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Hash Value
Reference anchor: `bpy.types.FunctionNodeHashValue`. ^rst-5a546dcb284c1f12

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/hash_value.rst#L3).

# Hash Value Node

Section anchor. ^rst-e63db261096285b2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeHashValue.webp).
> Figure option: :align: right
> Figure option: :alt: Hash Value Node.
The *Hash Value* node takes a value input and hashes this to
an integer.

**Important**
Hashes cannot be relied upon to be used as unique
identifiers because they are not guaranteed to be unique.
It can be used to generate somewhat stable randomness
especially in cases where *White Noise* does not offer
enough flexibility.

## Inputs

Section anchor. ^rst-e74ada6439f09ea8

**Value**
Value input determined by *Data Type* property.

**Seed**
Integer input used to generate different Hashes	.

## Properties

Section anchor. ^rst-62515b96f5614a0d

**Data Type**
The data type that is used for the *Value* input.
The node supports float, integer, vector, color,
boolean, rotation, matrix and string data types.

## Output

Section anchor. ^rst-1cd710f2fdabaa7a

**Hash**
Standard integer output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/hash_value.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/math/hash_value.html)
