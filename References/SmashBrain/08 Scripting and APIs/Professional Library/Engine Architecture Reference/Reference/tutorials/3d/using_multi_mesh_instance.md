---
title: "Godot 4.7 - Using MultiMeshInstance3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "3d"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/3d/using_multi_mesh_instance.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: true
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

> **Upstream marks this article outdated.** Verify current behavior before using its advice.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/3d/using_multi_mesh_instance.rst) · [Unmodified local source](../../../Source%20Files/tutorials/3d/using_multi_mesh_instance.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Using MultiMeshInstance3D



## Introduction


In a normal scenario, you would use a [MeshInstance3D](../../classes/class_meshinstance3d.md)
node to display a 3D mesh like a human model for the main character, but in some
cases, you would like to create multiple instances of the same mesh in a scene.
You *could* duplicate the same node multiple times and adjust the transforms
manually. This may be a tedious process and the result may look mechanical.
Also, this method is not conducive to rapid iterations.
solutions to this problem.

MultiMeshInstance3D, as the name suggests, creates multiple copies of a
MeshInstance over a surface of a specific mesh. An example would be having a
tree mesh populate a landscape mesh with trees of random scales and orientations.


## Setting up the nodes


The basic setup requires three nodes: the MultiMeshInstance3D node
and two MeshInstance3D nodes.

One node is used as the target, the surface mesh that you want to place multiple meshes
on. In the tree example, this would be the landscape.

The other node is used as the source, the mesh that you want to have duplicated.
In the tree case, this would be the tree itself.

In our example, we would use a [Node3D](../../classes/class_node3d.md) node as the root node of
the scene. Your scene tree would look like this:


[Source image: multimesh_scene_tree.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/3d/img/multimesh_scene_tree.png)



**Note:** For simplicity's sake, this tutorial uses built-in primitives.


Now you have everything ready. Select the MultiMeshInstance3D node and look at the
toolbar, you should see an extra button called `MultiMesh` next to `View`.
Click it and select *Populate surface* in the dropdown menu. A new window titled
*Populate MultiMesh* will pop up.


[Source image: multimesh_toolbar.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/3d/img/multimesh_toolbar.png)



[Source image: multimesh_settings.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/3d/img/multimesh_settings.png)



## MultiMesh settings


Below are descriptions of the options.


### Target Surface


The mesh used as the target surface on which to place copies of your
source mesh.


### Source Mesh


The mesh you want duplicated on the target surface.


### Mesh Up Axis


The axis used as the up axis of the source mesh.


### Random Rotation


Randomizing the rotation around the up axis of the source mesh.


### Random Tilt


Randomizing the overall rotation of the source mesh.


### Random Scale


Randomizing the scale of the source mesh.


### Scale


The scale of the source mesh that will be placed over the target surface.


### Amount


The amount of mesh instances placed over the target surface.

Select the target surface. In the tree case, this should be the landscape node.
The source mesh should be the tree node. Adjust the other parameters
according to your preference. Press `Populate` and multiple copies of the
source mesh will be placed over the target mesh. If you are satisfied with the
result, you can delete the mesh instance used as the source mesh.

The end result should look like this:


[Source image: multimesh_result.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/3d/img/multimesh_result.png)


To change the result, repeat the previous steps with different parameters.

Related: [3D hub](../../../Topic%20Hubs/3D.md) · [Library index](../../../INDEX.md) · [MeshInstance3D](../../classes/class_meshinstance3d.md) · [Node3D](../../classes/class_node3d.md)
