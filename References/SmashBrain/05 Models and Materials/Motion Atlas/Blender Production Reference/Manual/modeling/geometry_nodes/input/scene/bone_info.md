---
title: "Bone Info Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/input/scene/bone_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/bone_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/bone_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Bone Info
Reference anchor: `bpy.types.GeometryNodeBoneInfo`. ^rst-9f9d02e0a07cd953

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/bone_info.rst#L3).

# Bone Info Node

Section anchor. ^rst-e02043aeb4e08b95

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeBoneInfo.webp).
> Figure option: :align: right
> Figure option: :alt: Bone Info node.
The *Bone Info* node retrieves transform information for a bone from an armature object.

This can be used to drive Geometry Nodes with an armature, create
procedural rigging effects, or implement custom armature deformation using
vertex group attributes.

**Note**
A dependency cycle can occur if the *Bone Info* node uses one bone and another bone in the same armature in turn
depends on the modified object, for example using a [Geometry Attribute Constraint](../../../../animation/constraints/relationship/geometry_attribute.md).
Inside an armature each bone can be referenced individually, but the geometry modifier node can only add a
dependency on the entire armature. This is because the bone name is a generic string that does not generally point
to a single bone.

## Inputs

Section anchor. ^rst-d333af2103d4d175

**Armature**
Armature object to get bone poses from.

**Bone Name**
Name of the bone to evaluate.

If the specified bone does not exist, a warning is displayed unless the
*Exists* output is used.

## Properties

Section anchor. ^rst-8e55d1832ac1644c

**Transform Space**
The space in which pose transforms are defined.

**:Original:**
Output the pose and rest pose relative to the armature object origin.
**:Relative:**
Bring the pose and rest pose into the modified object's space.

## Outputs

Section anchor. ^rst-4f41163255e554de

**Pose**
Evaluated final transform of the bone.
**Local Pose**
Difference between the pose and rest pose, relative to the parent bone. Not affected by the transform space.
**Transform Pose**
Matrix representing the bone's location, rotation, and scale properties. Not affected by the transform space.
**Rest Pose**
Original transform of the bone as defined in edit mode.
**Rest Length**
Original length of the bone.
**Exists**
Whether the specified bone exists in the armature.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/bone_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/input/scene/bone_info.html)
