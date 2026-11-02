---
title: "Face Set Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/face_set.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_set.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_set.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Face Set
Reference anchor: `bpy.types.GeometryNodeToolFaceSet`. ^rst-dc2eb2aa77816587

# Face Set Node

Section anchor. ^rst-5377ddf6dd2905c9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeToolFaceSet.webp).
> Figure option: :align: right
> Figure option: :alt: Face Set node.
The *Face Set Node* outputs which [face set](../../../../sculpt_paint/sculpting/introduction/visibility_masking_face_sets.md#^rst-d683156ac3ce4984) a face is in,
and whether or not face sets exist in the mesh at all.

The corresponding data flow node is the [Set Face Set Node](../write/set_face_set.md).

**Note**
This node can only be used in the [Tool context](../../tools.md#^rst-ae0e9531332d51a2).

## Inputs

Section anchor. ^rst-45e3479462aab11c

This node has no inputs.

## Output

Section anchor. ^rst-295b05b63a1667cb

**Face Set**
Integer indicating which face set a face is in, or 0 when the mesh does not have face sets.
When evaluated in the edge or point domain, outputs an interpolated value based on the connected faces.

**Exists**
Boolean value that indicates whether the element's mesh has face sets.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_set.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/face_set.html)
