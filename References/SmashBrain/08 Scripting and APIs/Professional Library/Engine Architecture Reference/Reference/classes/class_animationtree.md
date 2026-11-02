---
title: "Godot 4.7 - AnimationTree"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animationtree.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animationtree.rst) · [Unmodified local source](../../Source%20Files/classes/class_animationtree.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimationTree


**Inherits:** [AnimationMixer](class_animationmixer.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A node used for advanced animation transitions in an [AnimationPlayer](class_animationplayer.md).



## Description


A node used for advanced animation transitions in an [AnimationPlayer](class_animationplayer.md).

**Note:** When linked with an [AnimationPlayer](class_animationplayer.md), several properties and methods of the corresponding [AnimationPlayer](class_animationplayer.md) will not function as expected. Playback and transitions should be handled using only the **AnimationTree** and its constituent [AnimationNode](class_animationnode.md)\ (s). The [AnimationPlayer](class_animationplayer.md) node should be used solely for adding, deleting, and editing animations.



## Tutorials


- [Using AnimationTree](../tutorials/animation/animation_tree.md)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+-----------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>`                                                         | :ref:`advance_expression_base_node<class_AnimationTree_property_advance_expression_base_node>` | ``NodePath(".")``                                                                             |
+-----------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>`                                                         | :ref:`anim_player<class_AnimationTree_property_anim_player>`                                   | ``NodePath("")``                                                                              |
+-----------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------+
| :ref:`AnimationCallbackModeDiscrete<enum_AnimationMixer_AnimationCallbackModeDiscrete>` | callback_mode_discrete                                                                         | ``2`` (overrides :ref:`AnimationMixer<class_AnimationMixer_property_callback_mode_discrete>`) |
+-----------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                                 | deterministic                                                                                  | ``true`` (overrides :ref:`AnimationMixer<class_AnimationMixer_property_deterministic>`)       |
+-----------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------+
| :ref:`AnimationRootNode<class_AnimationRootNode>`                                       | :ref:`tree_root<class_AnimationTree_property_tree_root>`                                       |                                                                                               |
+-----------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------+
```




## Methods




```text
+------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AnimationProcessCallback<enum_AnimationTree_AnimationProcessCallback>` | :ref:`get_process_callback<class_AnimationTree_method_get_process_callback>`\ (\ ) |const|                                                                              |
+------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                       | :ref:`set_process_callback<class_AnimationTree_method_set_process_callback>`\ (\ mode\: :ref:`AnimationProcessCallback<enum_AnimationTree_AnimationProcessCallback>`\ ) |
+------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**animation_player_changed**\ (\ ) `🔗`

Emitted when the `anim_player` is changed.


----



## Enumerations




enum **AnimationProcessCallback**: `🔗`




**Deprecated:** See [AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_PHYSICS](class_animationmixer.md).






**Deprecated:** See [AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_IDLE](class_animationmixer.md).






**Deprecated:** See [AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL](class_animationmixer.md).




----



## Property Descriptions






- |void| **set_advance_expression_base_node**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_advance_expression_base_node**\ (\ )

The path to the [Node](class_node.md) used to evaluate the [AnimationNode](class_animationnode.md) [Expression](class_expression.md) if one is not explicitly specified internally.


----





- |void| **set_animation_player**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_animation_player**\ (\ )

The path to the [AnimationPlayer](class_animationplayer.md) used for animating.


----





- |void| **set_tree_root**\ (\ value\: [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html)\ )
- [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html) **get_tree_root**\ (\ )

The root animation node of this **AnimationTree**. See [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html).


----



## Method Descriptions





**Deprecated:** Use [AnimationMixer.callback_mode_process](class_animationmixer.md) instead.

Returns the process notification in which to update animations.


----



|void| **set_process_callback**\ (\ mode\: `AnimationProcessCallback`\ ) `🔗`

**Deprecated:** Use [AnimationMixer.callback_mode_process](class_animationmixer.md) instead.

Sets the process notification in which to update animations.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [AnimationMixer](class_animationmixer.md) · [Node](class_node.md) · [Object](class_object.md) · [AnimationPlayer](class_animationplayer.md) · [AnimationNode](class_animationnode.md) · [NodePath](class_nodepath.md) · [bool](class_bool.md) · [Expression](class_expression.md) · [Using AnimationTree](../tutorials/animation/animation_tree.md)
