---
title: "Godot 4.7 - Node2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_node2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_node2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_node2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Node2D


**Inherits:** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [AnimatedSprite2D](class_animatedsprite2d.md), [AudioListener2D](https://docs.godotengine.org/en/4.7/classes/class_audiolistener2d.html), [AudioStreamPlayer2D](class_audiostreamplayer2d.md), [BackBufferCopy](class_backbuffercopy.md), [Bone2D](class_bone2d.md), [Camera2D](class_camera2d.md), [CanvasGroup](class_canvasgroup.md), [CanvasModulate](https://docs.godotengine.org/en/4.7/classes/class_canvasmodulate.html), [CollisionObject2D](class_collisionobject2d.md), [CollisionPolygon2D](class_collisionpolygon2d.md), [CollisionShape2D](class_collisionshape2d.md), [CPUParticles2D](class_cpuparticles2d.md), [GPUParticles2D](class_gpuparticles2d.md), [Joint2D](class_joint2d.md), [Light2D](class_light2d.md), [LightOccluder2D](https://docs.godotengine.org/en/4.7/classes/class_lightoccluder2d.html), [Line2D](class_line2d.md), [Marker2D](https://docs.godotengine.org/en/4.7/classes/class_marker2d.html), [MeshInstance2D](class_meshinstance2d.md), [MultiMeshInstance2D](https://docs.godotengine.org/en/4.7/classes/class_multimeshinstance2d.html), [NavigationLink2D](class_navigationlink2d.md), [NavigationObstacle2D](class_navigationobstacle2d.md), [NavigationRegion2D](class_navigationregion2d.md), [Parallax2D](class_parallax2d.md), [ParallaxLayer](class_parallaxlayer.md), [Path2D](https://docs.godotengine.org/en/4.7/classes/class_path2d.html), [PathFollow2D](class_pathfollow2d.md), [Polygon2D](class_polygon2d.md), [RayCast2D](class_raycast2d.md), [RemoteTransform2D](class_remotetransform2d.md), [ShapeCast2D](class_shapecast2d.md), [Skeleton2D](class_skeleton2d.md), [Sprite2D](class_sprite2d.md), [TileMap](class_tilemap.md), [TileMapLayer](class_tilemaplayer.md), [TouchScreenButton](class_touchscreenbutton.md), [VisibleOnScreenNotifier2D](class_visibleonscreennotifier2d.md)

A 2D game object, inherited by all 2D-related nodes. Has a position, rotation, scale, and skew.



## Description


A 2D game object, with a transform (position, rotation, and scale). All 2D nodes, including physics objects and sprites, inherit from Node2D. Use Node2D as a parent node to move, scale and rotate children in a 2D project. Also gives control of the node's render order.

**Note:** Since both **Node2D** and [Control](class_control.md) inherit from [CanvasItem](class_canvasitem.md), they share several concepts from the class such as the [CanvasItem.z_index](class_canvasitem.md) and [CanvasItem.visible](class_canvasitem.md) properties.



## Tutorials


- [Custom drawing in 2D](../tutorials/2d/custom_drawing_in_2d.md)

- [All 2D Demos](https://github.com/godotengine/godot-demo-projects/tree/master/2d)



## Properties




```text
+---------------------------------------+-------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>`         | :ref:`global_position<class_Node2D_property_global_position>`                 |                   |
+---------------------------------------+-------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`             | :ref:`global_rotation<class_Node2D_property_global_rotation>`                 |                   |
+---------------------------------------+-------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`             | :ref:`global_rotation_degrees<class_Node2D_property_global_rotation_degrees>` |                   |
+---------------------------------------+-------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>`         | :ref:`global_scale<class_Node2D_property_global_scale>`                       |                   |
+---------------------------------------+-------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`             | :ref:`global_skew<class_Node2D_property_global_skew>`                         |                   |
+---------------------------------------+-------------------------------------------------------------------------------+-------------------+
| :ref:`Transform2D<class_Transform2D>` | :ref:`global_transform<class_Node2D_property_global_transform>`               |                   |
+---------------------------------------+-------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>`         | :ref:`position<class_Node2D_property_position>`                               | ``Vector2(0, 0)`` |
+---------------------------------------+-------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`             | :ref:`rotation<class_Node2D_property_rotation>`                               | ``0.0``           |
+---------------------------------------+-------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`             | :ref:`rotation_degrees<class_Node2D_property_rotation_degrees>`               |                   |
+---------------------------------------+-------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>`         | :ref:`scale<class_Node2D_property_scale>`                                     | ``Vector2(1, 1)`` |
+---------------------------------------+-------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`             | :ref:`skew<class_Node2D_property_skew>`                                       | ``0.0``           |
+---------------------------------------+-------------------------------------------------------------------------------+-------------------+
| :ref:`Transform2D<class_Transform2D>` | :ref:`transform<class_Node2D_property_transform>`                             |                   |
+---------------------------------------+-------------------------------------------------------------------------------+-------------------+
```




## Methods




```text
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`apply_scale<class_Node2D_method_apply_scale>`\ (\ ratio\: :ref:`Vector2<class_Vector2>`\ )                                              |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`             | :ref:`get_angle_to<class_Node2D_method_get_angle_to>`\ (\ point\: :ref:`Vector2<class_Vector2>`\ ) |const|                                    |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform2D<class_Transform2D>` | :ref:`get_relative_transform_to_parent<class_Node2D_method_get_relative_transform_to_parent>`\ (\ parent\: :ref:`Node<class_Node>`\ ) |const| |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`global_translate<class_Node2D_method_global_translate>`\ (\ offset\: :ref:`Vector2<class_Vector2>`\ )                                   |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`look_at<class_Node2D_method_look_at>`\ (\ point\: :ref:`Vector2<class_Vector2>`\ )                                                      |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`move_local_x<class_Node2D_method_move_local_x>`\ (\ delta\: :ref:`float<class_float>`, scaled\: :ref:`bool<class_bool>` = false\ )      |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`move_local_y<class_Node2D_method_move_local_y>`\ (\ delta\: :ref:`float<class_float>`, scaled\: :ref:`bool<class_bool>` = false\ )      |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`rotate<class_Node2D_method_rotate>`\ (\ radians\: :ref:`float<class_float>`\ )                                                          |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`         | :ref:`to_global<class_Node2D_method_to_global>`\ (\ local_point\: :ref:`Vector2<class_Vector2>`\ ) |const|                                    |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`         | :ref:`to_local<class_Node2D_method_to_local>`\ (\ global_point\: :ref:`Vector2<class_Vector2>`\ ) |const|                                     |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`translate<class_Node2D_method_translate>`\ (\ offset\: :ref:`Vector2<class_Vector2>`\ )                                                 |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_global_position**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_global_position**\ (\ )

Global position. See also `position`.


----





- |void| **set_global_rotation**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_global_rotation**\ (\ )

Global rotation in radians. See also `rotation`.


----





- |void| **set_global_rotation_degrees**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_global_rotation_degrees**\ (\ )

Helper property to access `global_rotation` in degrees instead of radians. See also `rotation_degrees`.


----





- |void| **set_global_scale**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_global_scale**\ (\ )

Global scale. See also `scale`.


----





- |void| **set_global_skew**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_global_skew**\ (\ )

Global skew in radians. See also `skew`.


----





- |void| **set_global_transform**\ (\ value\: [Transform2D](class_transform2d.md)\ )
- [Transform2D](class_transform2d.md) **get_global_transform**\ (\ )

Global [Transform2D](class_transform2d.md). See also `transform`.


----





- |void| **set_position**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_position**\ (\ )

Position, relative to the node's parent. See also `global_position`.


----





- |void| **set_rotation**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_rotation**\ (\ )

Rotation in radians, relative to the node's parent. See also `global_rotation`.

**Note:** This property is edited in the inspector in degrees. If you want to use degrees in a script, use `rotation_degrees`.


----





- |void| **set_rotation_degrees**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_rotation_degrees**\ (\ )

Helper property to access `rotation` in degrees instead of radians. See also `global_rotation_degrees`.


----





- |void| **set_scale**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_scale**\ (\ )

The node's scale, relative to the node's parent. Unscaled value: `(1, 1)`. See also `global_scale`.

**Note:** Negative X scales in 2D are not decomposable from the transformation matrix. Due to the way scale is represented with transformation matrices in Godot, negative scales on the X axis will be changed to negative scales on the Y axis and a rotation of 180 degrees when decomposed.


----





- |void| **set_skew**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_skew**\ (\ )

If set to a non-zero value, slants the node in one direction or another. This can be used for pseudo-3D effects. See also `global_skew`.

**Note:** Skew is performed on the X axis only, and *between* rotation and scaling.

**Note:** This property is edited in the inspector in degrees. If you want to use degrees in a script, use `skew = deg_to_rad(value_in_degrees)`.


----





- |void| **set_transform**\ (\ value\: [Transform2D](class_transform2d.md)\ )
- [Transform2D](class_transform2d.md) **get_transform**\ (\ )

The node's [Transform2D](class_transform2d.md), relative to the node's parent. See also `global_transform`.


----



## Method Descriptions




|void| **apply_scale**\ (\ ratio\: [Vector2](class_vector2.md)\ ) `🔗`

Multiplies the current scale by the `ratio` vector.


----




Returns the angle between the node and the `point` in radians. See also `look_at()`.

\ [Illustration of the returned angle.](https://raw.githubusercontent.com/godotengine/godot-docs/master/img/node2d_get_angle_to.png)


----




Returns the [Transform2D](class_transform2d.md) relative to this node's parent.


----



|void| **global_translate**\ (\ offset\: [Vector2](class_vector2.md)\ ) `🔗`

Adds the `offset` vector to the node's global position.


----



|void| **look_at**\ (\ point\: [Vector2](class_vector2.md)\ ) `🔗`

Rotates the node so that its local +X axis points towards the `point`, which is expected to use global coordinates. This method is a combination of both `rotate()` and `get_angle_to()`.

\ `point` should not be the same as the node's position, otherwise the node always looks to the right.


----



|void| **move_local_x**\ (\ delta\: [float](class_float.md), scaled\: [bool](class_bool.md) = false\ ) `🔗`

Applies a local translation on the node's X axis with the amount specified in `delta`. If `scaled` is `false`, normalizes the movement to occur independently of the node's `scale`.


----



|void| **move_local_y**\ (\ delta\: [float](class_float.md), scaled\: [bool](class_bool.md) = false\ ) `🔗`

Applies a local translation on the node's Y axis with the amount specified in `delta`. If `scaled` is `false`, normalizes the movement to occur independently of the node's `scale`.


----



|void| **rotate**\ (\ radians\: [float](class_float.md)\ ) `🔗`

Applies a rotation to the node, in radians, starting from its current rotation. This is equivalent to `rotation += radians`.


----




Transforms the provided local position into a position in global coordinate space. The input is expected to be local relative to the **Node2D** it is called on. e.g. Applying this method to the positions of child nodes will correctly transform their positions into the global coordinate space, but applying it to a node's own position will give an incorrect result, as it will incorporate the node's own transformation into its global position.


----




Transforms the provided global position into a position in local coordinate space. The output will be local relative to the **Node2D** it is called on. e.g. It is appropriate for determining the positions of child nodes, but it is not appropriate for determining its own position relative to its parent.


----



|void| **translate**\ (\ offset\: [Vector2](class_vector2.md)\ ) `🔗`

Translates the node by the given `offset` in local coordinates. This is equivalent to `position += offset`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [AnimatedSprite2D](class_animatedsprite2d.md) · [AudioStreamPlayer2D](class_audiostreamplayer2d.md) · [BackBufferCopy](class_backbuffercopy.md) · [Bone2D](class_bone2d.md) · [Camera2D](class_camera2d.md) · [CanvasGroup](class_canvasgroup.md) · [CollisionObject2D](class_collisionobject2d.md) · [CollisionPolygon2D](class_collisionpolygon2d.md) · [CollisionShape2D](class_collisionshape2d.md) · [CPUParticles2D](class_cpuparticles2d.md) · [GPUParticles2D](class_gpuparticles2d.md) · [Joint2D](class_joint2d.md) · [Light2D](class_light2d.md) · [Line2D](class_line2d.md) · [MeshInstance2D](class_meshinstance2d.md) · [NavigationLink2D](class_navigationlink2d.md) · [NavigationObstacle2D](class_navigationobstacle2d.md) · [NavigationRegion2D](class_navigationregion2d.md) · [Parallax2D](class_parallax2d.md) · [ParallaxLayer](class_parallaxlayer.md) · [PathFollow2D](class_pathfollow2d.md)
