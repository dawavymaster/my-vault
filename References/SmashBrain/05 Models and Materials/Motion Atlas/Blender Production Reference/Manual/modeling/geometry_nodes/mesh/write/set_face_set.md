---
title: "Set Face Set Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/write/set_face_set.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/write/set_face_set.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/write/set_face_set.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Face Set
Reference anchor: `bpy.types.GeometryNodeToolSetFaceSet`. ^rst-03d95afa3387e69b

# Set Face Set Node

Section anchor. ^rst-c76484a9dbb248f9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeToolSetFaceSet.webp).
> Figure option: :align: right
> Figure option: :alt: Set Face Set node.
The *Set Face Set* node controls which [face set](../../../../sculpt_paint/sculpting/introduction/visibility_masking_face_sets.md#^rst-d683156ac3ce4984) that faces are in.

The input node for this data is the [Face Set Node](../read/face_set.md).

**Note**
This node can only be used in the [Tool context](../../tools.md#^rst-ae0e9531332d51a2).

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Mesh**
Standard geometry input.

**Selection**
Boolean field that controls which faces will have the Face Set value applied.

**Face Set**
Integer field for specifying which face set each selected face should be moved to.
Ignored for faces where the value of Selection is false.

## Outputs

Section anchor. ^rst-dd786ff9a6986d41

**Mesh**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/write/set_face_set.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/write/set_face_set.html)
