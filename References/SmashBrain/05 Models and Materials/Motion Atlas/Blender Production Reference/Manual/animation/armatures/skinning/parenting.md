---
title: "Armature Deform Parent"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/skinning/parenting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/skinning/parenting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/skinning/parenting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Armature Deform Parent

Section anchor. ^rst-c73f85b61928759b

**UI reference**
:Mode:      Object Mode and Pose Mode
:Menu:      **Object/Pose → Parent → Armature Deform**
:Shortcut:  **Ctrl-P**
Armature Deform Parenting is a way of creating and setting up
an [Armature Modifier](../../../modeling/modifiers/deform/armature.md).

To use *Armature Deform Parenting* you must first select all the child objects that will be
influenced by the armature and then lastly, select the armature object itself.
Once all the child objects and the armature are selected, press **Ctrl-P** and
select *Armature Deform* in the *Set Parent To* pop-up menu.

The armature will be the parent object of all the other child objects and each child object
will have an Armature Modifier with the armature associated (*Object* field).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_skinning_parenting_deform-object-mode.png).
Bone associated with Mesh Object.

## With Empty Groups

Section anchor. ^rst-58b689a52a69a2ba

When parenting it will create empty [vertex groups](../../../modeling/meshes/properties/vertex_groups/index.md)
on the child objects (if they do not already exist) for and named after each deforming bone in the armature.
The newly created vertex groups will be empty. This means they will not have any weights assigned.
Vertex groups will only be created for bones which are setup as deforming
(**Properties → Bone → Deform Panel**).

You can then manually select the vertices and assign them to a particular vertex group of your
choosing to have bones in the armature influence them.

Choose this option if you have already created (and weighted) all the vertex groups the mesh requires.

### Example

Section anchor. ^rst-0f8770fe22899a22

For example, if you have an armature which consists of three bones named "BoneA",
"BoneB" and "BoneC" and cube mesh called "Cube". If you parent the cube to
the armature, the cube will get three new vertex groups created on it called "BoneA",
"BoneB" and "BoneC". Notice that each vertex group is empty.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_skinning_parenting_bone-empty-groups.png).
Cube in Edit Mode using Armature Deform with empty groups.

## With Automatic Weights

Section anchor. ^rst-e479ca629d387ff2

*With Automatic Weights* parenting works similar to *With Empty Groups*,
but it will not leave the vertex groups empty. It calculates how much influence a particular bone
would have on vertices based on the distance from those vertices to a particular bone ("bone heat" algorithm).
This influence will be assigned as weights in the vertex groups.

This method of parenting is certainly easier to setup, but it can often lead to armatures which do not deform child
objects in ways you would want. Overlaps can occur when it comes to determining which bones should
influence certain vertices when calculating influences for more complex armatures and child objects.
Symptoms of this confusion are that when transforming the armature in *Pose Mode*,
parts of the child objects do not deform as you expect;
If Blender does not give you the results you require,
you will have to manually alter the weights of vertices in relation to the vertex groups they belong to and
have influence in.

## With Envelope Weights

Section anchor. ^rst-696a7815ec4ef9dc

Works in a similar way to *With Automatic Weights*. The difference is that the influences are calculated
based on the [Bone Envelopes](../bones/properties/deform.md#^rst-3fc9ff6d00e7412d) settings.
It will assign a weight to each vertex group the vertices that is inside its bone's influence volume,
depending on their distance to this bone.

This means newly included/excluded vertices or new envelope settings will not be taken into account.
You will have to apply Armature Deform With Envelope Weights parenting again.

**Tip**
If you want the envelope setting to be used instantly, bind the Armature Modifier to *Bone Envelopes*.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_skinning_parenting_envelope-influence.png).
Two sets of armatures, each with three bones.

**Warning**
If you had defined vertex groups using same names as skinned bones, their content will be
completely overridden by both *Automatic* and *Envelope Weights*.
In this case *With Empty Groups* could be used instead.

**See also**
[weight-painting-bones](../../../sculpt_paint/weight_paint/usage.md#^rst-1748b9dfc2ae5f71).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/skinning/parenting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/skinning/parenting.html)
