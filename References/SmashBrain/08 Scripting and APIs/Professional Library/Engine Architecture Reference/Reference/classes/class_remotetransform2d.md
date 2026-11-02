---
title: "Godot 4.7 - RemoteTransform2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "mathematics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_remotetransform2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_remotetransform2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_remotetransform2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RemoteTransform2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

RemoteTransform2D pushes its own [Transform2D](class_transform2d.md) to another [Node2D](class_node2d.md) derived node in the scene.



## Description


RemoteTransform2D pushes its own [Transform2D](class_transform2d.md) to another [Node2D](class_node2d.md) derived node (called the remote node) in the scene.

It can be set to update another node's position, rotation and/or scale. It can use either global or local coordinates.



## Properties




```text
+---------------------------------+----------------------------------------------------------------------------------------+------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`remote_path<class_RemoteTransform2D_property_remote_path>`                       | ``NodePath("")`` |
+---------------------------------+----------------------------------------------------------------------------------------+------------------+
| :ref:`bool<class_bool>`         | :ref:`update_position<class_RemoteTransform2D_property_update_position>`               | ``true``         |
+---------------------------------+----------------------------------------------------------------------------------------+------------------+
| :ref:`bool<class_bool>`         | :ref:`update_rotation<class_RemoteTransform2D_property_update_rotation>`               | ``true``         |
+---------------------------------+----------------------------------------------------------------------------------------+------------------+
| :ref:`bool<class_bool>`         | :ref:`update_scale<class_RemoteTransform2D_property_update_scale>`                     | ``true``         |
+---------------------------------+----------------------------------------------------------------------------------------+------------------+
| :ref:`bool<class_bool>`         | :ref:`use_global_coordinates<class_RemoteTransform2D_property_use_global_coordinates>` | ``true``         |
+---------------------------------+----------------------------------------------------------------------------------------+------------------+
```




## Methods




```text
+--------+------------------------------------------------------------------------------------+
| |void| | :ref:`force_update_cache<class_RemoteTransform2D_method_force_update_cache>`\ (\ ) |
+--------+------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_remote_node**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_remote_node**\ (\ )

The [NodePath](class_nodepath.md) to the remote node, relative to the RemoteTransform2D's position in the scene.


----





- |void| **set_update_position**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_update_position**\ (\ )

If `true`, the remote node's position is updated.


----





- |void| **set_update_rotation**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_update_rotation**\ (\ )

If `true`, the remote node's rotation is updated.


----





- |void| **set_update_scale**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_update_scale**\ (\ )

If `true`, the remote node's scale is updated.


----





- |void| **set_use_global_coordinates**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_global_coordinates**\ (\ )

If `true`, global coordinates are used. If `false`, local coordinates are used.


----



## Method Descriptions




|void| **force_update_cache**\ (\ ) `🔗`

**RemoteTransform2D** caches the remote node. It may not notice if the remote node disappears; `force_update_cache()` forces it to update the cache again.

Related: [Mathematics hub](../../Topic%20Hubs/Mathematics.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Transform2D](class_transform2d.md) · [NodePath](class_nodepath.md) · [bool](class_bool.md)
