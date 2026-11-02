---
title: "Godot 4.7 - AnimationNodeBlendTree"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animationnodeblendtree.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animationnodeblendtree.rst) · [Unmodified local source](../../Source%20Files/classes/class_animationnodeblendtree.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimationNodeBlendTree


**Inherits:** [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html) **<** [AnimationNode](class_animationnode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A sub-tree of many type [AnimationNode](class_animationnode.md)\ s used for complex animations. Used by [AnimationTree](class_animationtree.md).



## Description


This animation node may contain a sub-tree of any other type animation nodes, such as [AnimationNodeTransition](class_animationnodetransition.md), [AnimationNodeBlend2](https://docs.godotengine.org/en/4.7/classes/class_animationnodeblend2.html), [AnimationNodeBlend3](https://docs.godotengine.org/en/4.7/classes/class_animationnodeblend3.html), [AnimationNodeOneShot](class_animationnodeoneshot.md), etc. This is one of the most commonly used animation node roots.

An [AnimationNodeOutput](https://docs.godotengine.org/en/4.7/classes/class_animationnodeoutput.html) node named `output` is created by default.



## Tutorials


- [Using AnimationTree](../tutorials/animation/animation_tree.md)



## Properties




```text
+-------------------------------+-------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`graph_offset<class_AnimationNodeBlendTree_property_graph_offset>` | ``Vector2(0, 0)`` |
+-------------------------------+-------------------------------------------------------------------------+-------------------+
```




## Methods




```text
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_node<class_AnimationNodeBlendTree_method_add_node>`\ (\ name\: :ref:`StringName<class_StringName>`, node\: :ref:`AnimationNode<class_AnimationNode>`, position\: :ref:`Vector2<class_Vector2>` = Vector2(0, 0)\ ) |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`connect_node<class_AnimationNodeBlendTree_method_connect_node>`\ (\ input_node\: :ref:`StringName<class_StringName>`, input_index\: :ref:`int<class_int>`, output_node\: :ref:`StringName<class_StringName>`\ )       |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`disconnect_node<class_AnimationNodeBlendTree_method_disconnect_node>`\ (\ input_node\: :ref:`StringName<class_StringName>`, input_index\: :ref:`int<class_int>`\ )                                                    |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AnimationNode<class_AnimationNode>`                        | :ref:`get_node<class_AnimationNodeBlendTree_method_get_node>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                     |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`StringName<class_StringName>`\] | :ref:`get_node_list<class_AnimationNodeBlendTree_method_get_node_list>`\ (\ ) |const|                                                                                                                                       |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                    | :ref:`get_node_position<class_AnimationNodeBlendTree_method_get_node_position>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                   |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`has_node<class_AnimationNodeBlendTree_method_has_node>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                     |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`remove_node<class_AnimationNodeBlendTree_method_remove_node>`\ (\ name\: :ref:`StringName<class_StringName>`\ )                                                                                                       |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`rename_node<class_AnimationNodeBlendTree_method_rename_node>`\ (\ name\: :ref:`StringName<class_StringName>`, new_name\: :ref:`StringName<class_StringName>`\ )                                                       |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`set_node_position<class_AnimationNodeBlendTree_method_set_node_position>`\ (\ name\: :ref:`StringName<class_StringName>`, position\: :ref:`Vector2<class_Vector2>`\ )                                                 |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**node_changed**\ (\ node_name\: [StringName](class_stringname.md)\ ) `🔗`

Emitted when the input port information is changed.


----



## Constants




**CONNECTION_OK** = `0` `🔗`

The connection was successful.



**CONNECTION_ERROR_NO_INPUT** = `1` `🔗`

The input node is `null`.



**CONNECTION_ERROR_NO_INPUT_INDEX** = `2` `🔗`

The specified input port is out of range.



**CONNECTION_ERROR_NO_OUTPUT** = `3` `🔗`

The output node is `null`.



**CONNECTION_ERROR_SAME_NODE** = `4` `🔗`

Input and output nodes are the same.



**CONNECTION_ERROR_CONNECTION_EXISTS** = `5` `🔗`

The specified connection already exists.


----



## Property Descriptions






- |void| **set_graph_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_graph_offset**\ (\ )

The global offset of all sub animation nodes.


----



## Method Descriptions




|void| **add_node**\ (\ name\: [StringName](class_stringname.md), node\: [AnimationNode](class_animationnode.md), position\: [Vector2](class_vector2.md) = Vector2(0, 0)\ ) `🔗`

Adds an [AnimationNode](class_animationnode.md) at the given `position`. The `name` is used to identify the created sub animation node later.


----



|void| **connect_node**\ (\ input_node\: [StringName](class_stringname.md), input_index\: [int](class_int.md), output_node\: [StringName](class_stringname.md)\ ) `🔗`

Connects the output of an [AnimationNode](class_animationnode.md) as input for another [AnimationNode](class_animationnode.md), at the input port specified by `input_index`.


----



|void| **disconnect_node**\ (\ input_node\: [StringName](class_stringname.md), input_index\: [int](class_int.md)\ ) `🔗`

Disconnects the animation node connected to the specified input.


----




Returns the sub animation node with the specified `name`.


----




Returns a list containing the names of all sub animation nodes in this blend tree.


----




Returns the position of the sub animation node with the specified `name`.


----




Returns `true` if a sub animation node with specified `name` exists.


----



|void| **remove_node**\ (\ name\: [StringName](class_stringname.md)\ ) `🔗`

Removes a sub animation node.


----



|void| **rename_node**\ (\ name\: [StringName](class_stringname.md), new_name\: [StringName](class_stringname.md)\ ) `🔗`

Changes the name of a sub animation node.


----



|void| **set_node_position**\ (\ name\: [StringName](class_stringname.md), position\: [Vector2](class_vector2.md)\ ) `🔗`

Modifies the position of a sub animation node.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [AnimationNode](class_animationnode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AnimationTree](class_animationtree.md) · [AnimationNodeTransition](class_animationnodetransition.md) · [AnimationNodeOneShot](class_animationnodeoneshot.md) · [Vector2](class_vector2.md) · [StringName](class_stringname.md) · [int](class_int.md) · [Array](class_array.md) · [bool](class_bool.md) · [Using AnimationTree](../tutorials/animation/animation_tree.md)
