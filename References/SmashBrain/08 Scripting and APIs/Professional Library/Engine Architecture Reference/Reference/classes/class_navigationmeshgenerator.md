---
title: "Godot 4.7 - NavigationMeshGenerator"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_navigationmeshgenerator.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_navigationmeshgenerator.rst) · [Unmodified local source](../../Source%20Files/classes/class_navigationmeshgenerator.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# NavigationMeshGenerator


**Deprecated:** This class may be changed or removed in future versions.

**Inherits:** [Object](class_object.md)

Helper class for creating and clearing navigation meshes.



## Description


This class is responsible for creating and clearing 3D navigation meshes used as [NavigationMesh](class_navigationmesh.md) resources inside [NavigationRegion3D](class_navigationregion3d.md). The **NavigationMeshGenerator** has very limited to no use for 2D as the navigation mesh baking process expects 3D node types and 3D source geometry to parse.

The entire navigation mesh baking is best done in a separate thread as the voxelization, collision tests and mesh optimization steps involved are very slow and performance-intensive operations.

Navigation mesh baking happens in multiple steps and the result depends on 3D source geometry and properties of the [NavigationMesh](class_navigationmesh.md) resource. In the first step, starting from a root node and depending on [NavigationMesh](class_navigationmesh.md) properties all valid 3D source geometry nodes are collected from the [SceneTree](class_scenetree.md). Second, all collected nodes are parsed for their relevant 3D geometry data and a combined 3D mesh is build. Due to the many different types of parsable objects, from normal [MeshInstance3D](class_meshinstance3d.md)\ s to [CSGShape3D](class_csgshape3d.md)\ s or various [CollisionObject3D](class_collisionobject3d.md)\ s, some operations to collect geometry data can trigger [RenderingServer](class_renderingserver.md) and [PhysicsServer3D](class_physicsserver3d.md) synchronizations. Server synchronization can have a negative effect on baking time or framerate as it often involves [Mutex](class_mutex.md) locking for thread security. Many parsable objects and the continuous synchronization with other threaded Servers can increase the baking time significantly. On the other hand only a few but very large and complex objects will take some time to prepare for the Servers which can noticeably stall the next frame render. As a general rule the total number of parsable objects and their individual size and complexity should be balanced to avoid framerate issues or very long baking times. The combined mesh is then passed to the Recast Navigation Object to test the source geometry for walkable terrain suitable to [NavigationMesh](class_navigationmesh.md) agent properties by creating a voxel world around the meshes bounding area.

The finalized navigation mesh is then returned and stored inside the [NavigationMesh](class_navigationmesh.md) for use as a resource inside [NavigationRegion3D](class_navigationregion3d.md) nodes.

**Note:** Using meshes to not only define walkable surfaces but also obstruct navigation baking does not always work. The navigation baking has no concept of what is a geometry "inside" when dealing with mesh source geometry and this is intentional. Depending on current baking parameters, as soon as the obstructing mesh is large enough to fit a navigation mesh area inside, the baking will generate navigation mesh areas that are inside the obstructing source geometry mesh.



## Tutorials


- [Using NavigationMeshes](../tutorials/navigation/navigation_using_navigationmeshes.md)



## Methods




```text
+--------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`bake<class_NavigationMeshGenerator_method_bake>`\ (\ navigation_mesh\: :ref:`NavigationMesh<class_NavigationMesh>`, root_node\: :ref:`Node<class_Node>`\ )                                                                                                                                                                                                                  |
+--------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`bake_from_source_geometry_data<class_NavigationMeshGenerator_method_bake_from_source_geometry_data>`\ (\ navigation_mesh\: :ref:`NavigationMesh<class_NavigationMesh>`, source_geometry_data\: :ref:`NavigationMeshSourceGeometryData3D<class_NavigationMeshSourceGeometryData3D>`, callback\: :ref:`Callable<class_Callable>` = Callable()\ )                              |
+--------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`clear<class_NavigationMeshGenerator_method_clear>`\ (\ navigation_mesh\: :ref:`NavigationMesh<class_NavigationMesh>`\ )                                                                                                                                                                                                                                                     |
+--------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`parse_source_geometry_data<class_NavigationMeshGenerator_method_parse_source_geometry_data>`\ (\ navigation_mesh\: :ref:`NavigationMesh<class_NavigationMesh>`, source_geometry_data\: :ref:`NavigationMeshSourceGeometryData3D<class_NavigationMeshSourceGeometryData3D>`, root_node\: :ref:`Node<class_Node>`, callback\: :ref:`Callable<class_Callable>` = Callable()\ ) |
+--------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **bake**\ (\ navigation_mesh\: [NavigationMesh](class_navigationmesh.md), root_node\: [Node](class_node.md)\ ) `🔗`

**Deprecated:** This method is deprecated due to core threading changes. To upgrade existing code, first create a [NavigationMeshSourceGeometryData3D](class_navigationmeshsourcegeometrydata3d.md) resource. Use this resource with `parse_source_geometry_data()` to parse the [SceneTree](class_scenetree.md) for nodes that should contribute to the navigation mesh baking. The [SceneTree](class_scenetree.md) parsing needs to happen on the main thread. After the parsing is finished use the resource with `bake_from_source_geometry_data()` to bake a navigation mesh.

Bakes the `navigation_mesh` with source geometry collected starting from the `root_node`.


----



|void| **bake_from_source_geometry_data**\ (\ navigation_mesh\: [NavigationMesh](class_navigationmesh.md), source_geometry_data\: [NavigationMeshSourceGeometryData3D](class_navigationmeshsourcegeometrydata3d.md), callback\: [Callable](class_callable.md) = Callable()\ ) `🔗`

Bakes the provided `navigation_mesh` with the data from the provided `source_geometry_data`. After the process is finished the optional `callback` will be called.


----



|void| **clear**\ (\ navigation_mesh\: [NavigationMesh](class_navigationmesh.md)\ ) `🔗`

Removes all polygons and vertices from the provided `navigation_mesh` resource.


----



|void| **parse_source_geometry_data**\ (\ navigation_mesh\: [NavigationMesh](class_navigationmesh.md), source_geometry_data\: [NavigationMeshSourceGeometryData3D](class_navigationmeshsourcegeometrydata3d.md), root_node\: [Node](class_node.md), callback\: [Callable](class_callable.md) = Callable()\ ) `🔗`

Parses the [SceneTree](class_scenetree.md) for source geometry according to the properties of `navigation_mesh`. Updates the provided `source_geometry_data` resource with the resulting data. The resource can then be used to bake a navigation mesh with `bake_from_source_geometry_data()`. After the process is finished the optional `callback` will be called.

**Note:** This function needs to run on the main thread or with a deferred call as the SceneTree is not thread-safe.

**Performance:** While convenient, reading data arrays from [Mesh](class_mesh.md) resources can affect the frame rate negatively. The data needs to be received from the GPU, stalling the [RenderingServer](class_renderingserver.md) in the process. For performance prefer the use of e.g. collision shapes or creating the data arrays entirely in code.

Related: [Navigation hub](../../Topic%20Hubs/Navigation.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [NavigationMesh](class_navigationmesh.md) · [NavigationRegion3D](class_navigationregion3d.md) · [SceneTree](class_scenetree.md) · [MeshInstance3D](class_meshinstance3d.md) · [CSGShape3D](class_csgshape3d.md) · [CollisionObject3D](class_collisionobject3d.md) · [RenderingServer](class_renderingserver.md) · [PhysicsServer3D](class_physicsserver3d.md) · [Mutex](class_mutex.md) · [Node](class_node.md) · [NavigationMeshSourceGeometryData3D](class_navigationmeshsourcegeometrydata3d.md) · [Callable](class_callable.md) · [Mesh](class_mesh.md) · [Using navigation meshes](../tutorials/navigation/navigation_using_navigationmeshes.md)
