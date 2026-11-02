---
title: "Godot 4.7 - AnimationNode"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animationnode.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animationnode.rst) · [Unmodified local source](../../Source%20Files/classes/class_animationnode.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimationNode


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [AnimationNodeExtension](class_animationnodeextension.md), [AnimationNodeOutput](https://docs.godotengine.org/en/4.7/classes/class_animationnodeoutput.html), [AnimationNodeSync](https://docs.godotengine.org/en/4.7/classes/class_animationnodesync.html), [AnimationNodeTimeScale](https://docs.godotengine.org/en/4.7/classes/class_animationnodetimescale.html), [AnimationNodeTimeSeek](class_animationnodetimeseek.md), [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html)

Base class for [AnimationTree](class_animationtree.md) nodes. Not related to scene nodes.



## Description


Base resource for [AnimationTree](class_animationtree.md) nodes. In general, it's not used directly, but you can create custom ones with custom blending formulas.

Inherit this when creating animation nodes mainly for use in [AnimationNodeBlendTree](class_animationnodeblendtree.md), otherwise [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html) should be used instead.

You can access the time information as read-only parameter which is processed and stored in the previous frame for all nodes except [AnimationNodeOutput](https://docs.godotengine.org/en/4.7/classes/class_animationnodeoutput.html).

**Note:** If multiple inputs exist in the **AnimationNode**, which time information takes precedence depends on the type of **AnimationNode**.


```text
var current_length = $AnimationTree["parameters/AnimationNodeName/current_length"]
var current_position = $AnimationTree["parameters/AnimationNodeName/current_position"]
var current_delta = $AnimationTree["parameters/AnimationNodeName/current_delta"]
```



## Tutorials


- [Using AnimationTree](../tutorials/animation/animation_tree.md)



## Properties




```text
+-------------------------+--------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`filter_enabled<class_AnimationNode_property_filter_enabled>` |
+-------------------------+--------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`               | :ref:`_get_caption<class_AnimationNode_private_method__get_caption>`\ (\ ) |virtual| |const|                                                                                                                                                                                                                                                                                                                                                                            |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AnimationNode<class_AnimationNode>` | :ref:`_get_child_by_name<class_AnimationNode_private_method__get_child_by_name>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |virtual| |const|                                                                                                                                                                                                                                                                                                                    |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`       | :ref:`_get_child_nodes<class_AnimationNode_private_method__get_child_nodes>`\ (\ ) |virtual| |const|                                                                                                                                                                                                                                                                                                                                                                    |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`             | :ref:`_get_parameter_default_value<class_AnimationNode_private_method__get_parameter_default_value>`\ (\ parameter\: :ref:`StringName<class_StringName>`\ ) |virtual| |const|                                                                                                                                                                                                                                                                                           |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                 | :ref:`_get_parameter_list<class_AnimationNode_private_method__get_parameter_list>`\ (\ ) |virtual| |const|                                                                                                                                                                                                                                                                                                                                                              |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                   | :ref:`_has_filter<class_AnimationNode_private_method__has_filter>`\ (\ ) |virtual| |const|                                                                                                                                                                                                                                                                                                                                                                              |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                   | :ref:`_is_parameter_read_only<class_AnimationNode_private_method__is_parameter_read_only>`\ (\ parameter\: :ref:`StringName<class_StringName>`\ ) |virtual| |const|                                                                                                                                                                                                                                                                                                     |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                 | :ref:`_process<class_AnimationNode_private_method__process>`\ (\ time\: :ref:`float<class_float>`, seek\: :ref:`bool<class_bool>`, is_external_seeking\: :ref:`bool<class_bool>`, test_only\: :ref:`bool<class_bool>`\ ) |virtual|                                                                                                                                                                                                                                      |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                   | :ref:`add_input<class_AnimationNode_method_add_input>`\ (\ name\: :ref:`String<class_String>`\ )                                                                                                                                                                                                                                                                                                                                                                        |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`blend_animation<class_AnimationNode_method_blend_animation>`\ (\ animation\: :ref:`StringName<class_StringName>`, time\: :ref:`float<class_float>`, delta\: :ref:`float<class_float>`, seeked\: :ref:`bool<class_bool>`, is_external_seeking\: :ref:`bool<class_bool>`, blend\: :ref:`float<class_float>`, looped_flag\: :ref:`LoopedFlag<enum_Animation_LoopedFlag>` = 0\ )                                                                                      |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                 | :ref:`blend_input<class_AnimationNode_method_blend_input>`\ (\ input_index\: :ref:`int<class_int>`, time\: :ref:`float<class_float>`, seek\: :ref:`bool<class_bool>`, is_external_seeking\: :ref:`bool<class_bool>`, blend\: :ref:`float<class_float>`, filter\: :ref:`FilterAction<enum_AnimationNode_FilterAction>` = 0, sync\: :ref:`bool<class_bool>` = true, test_only\: :ref:`bool<class_bool>` = false\ )                                                        |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                 | :ref:`blend_node<class_AnimationNode_method_blend_node>`\ (\ name\: :ref:`StringName<class_StringName>`, node\: :ref:`AnimationNode<class_AnimationNode>`, time\: :ref:`float<class_float>`, seek\: :ref:`bool<class_bool>`, is_external_seeking\: :ref:`bool<class_bool>`, blend\: :ref:`float<class_float>`, filter\: :ref:`FilterAction<enum_AnimationNode_FilterAction>` = 0, sync\: :ref:`bool<class_bool>` = true, test_only\: :ref:`bool<class_bool>` = false\ ) |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                     | :ref:`find_input<class_AnimationNode_method_find_input>`\ (\ name\: :ref:`String<class_String>`\ ) |const|                                                                                                                                                                                                                                                                                                                                                              |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                     | :ref:`get_input_count<class_AnimationNode_method_get_input_count>`\ (\ ) |const|                                                                                                                                                                                                                                                                                                                                                                                        |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`               | :ref:`get_input_name<class_AnimationNode_method_get_input_name>`\ (\ input\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                                                                                                                                                                           |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`             | :ref:`get_parameter<class_AnimationNode_method_get_parameter>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                                                                                                                                                                                                                                                                |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                     | :ref:`get_processing_animation_tree_instance_id<class_AnimationNode_method_get_processing_animation_tree_instance_id>`\ (\ ) |const|                                                                                                                                                                                                                                                                                                                                    |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                   | :ref:`is_path_filtered<class_AnimationNode_method_is_path_filtered>`\ (\ path\: :ref:`NodePath<class_NodePath>`\ ) |const|                                                                                                                                                                                                                                                                                                                                              |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                   | :ref:`is_process_testing<class_AnimationNode_method_is_process_testing>`\ (\ ) |const|                                                                                                                                                                                                                                                                                                                                                                                  |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`remove_input<class_AnimationNode_method_remove_input>`\ (\ index\: :ref:`int<class_int>`\ )                                                                                                                                                                                                                                                                                                                                                                       |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`set_filter_path<class_AnimationNode_method_set_filter_path>`\ (\ path\: :ref:`NodePath<class_NodePath>`, enable\: :ref:`bool<class_bool>`\ )                                                                                                                                                                                                                                                                                                                      |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                   | :ref:`set_input_name<class_AnimationNode_method_set_input_name>`\ (\ input\: :ref:`int<class_int>`, name\: :ref:`String<class_String>`\ )                                                                                                                                                                                                                                                                                                                               |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`set_parameter<class_AnimationNode_method_set_parameter>`\ (\ name\: :ref:`StringName<class_StringName>`, value\: :ref:`Variant<class_Variant>`\ )                                                                                                                                                                                                                                                                                                                 |
+-------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**animation_node_removed**\ (\ object_id\: [int](class_int.md), node_name\: [String](class_string.md)\ ) `🔗`

Emitted by nodes that inherit from this class and that have an internal tree when one of their animation nodes removes. The animation nodes that emit this signal are [AnimationNodeBlendSpace1D](class_animationnodeblendspace1d.md), [AnimationNodeBlendSpace2D](class_animationnodeblendspace2d.md), [AnimationNodeStateMachine](class_animationnodestatemachine.md), and [AnimationNodeBlendTree](class_animationnodeblendtree.md).


----



**animation_node_renamed**\ (\ object_id\: [int](class_int.md), old_name\: [String](class_string.md), new_name\: [String](class_string.md)\ ) `🔗`

Emitted by nodes that inherit from this class and that have an internal tree when one of their animation node names changes. The animation nodes that emit this signal are [AnimationNodeBlendSpace1D](class_animationnodeblendspace1d.md), [AnimationNodeBlendSpace2D](class_animationnodeblendspace2d.md), [AnimationNodeStateMachine](class_animationnodestatemachine.md), and [AnimationNodeBlendTree](class_animationnodeblendtree.md).


----



**node_updated**\ (\ object_id\: [int](class_int.md)\ ) `🔗`

**Experimental:** This signal may be changed or removed in future versions.

Emitted by [AnimationNodeAnimation](class_animationnodeanimation.md) when its [AnimationNodeAnimation.animation](class_animationnodeanimation.md) resource is changed, or by [AnimationNodeBlendTree](class_animationnodeblendtree.md) when its connections change.


----



**tree_changed**\ (\ ) `🔗`

Emitted by nodes that inherit from this class and that have an internal tree when one of their animation nodes changes. The animation nodes that emit this signal are [AnimationNodeBlendSpace1D](class_animationnodeblendspace1d.md), [AnimationNodeBlendSpace2D](class_animationnodeblendspace2d.md), [AnimationNodeStateMachine](class_animationnodestatemachine.md), [AnimationNodeBlendTree](class_animationnodeblendtree.md) and [AnimationNodeTransition](class_animationnodetransition.md).


----



## Enumerations




enum **FilterAction**: `🔗`




Do not use filtering.




Paths matching the filter will be allowed to pass.




Paths matching the filter will be discarded.




Paths matching the filter will be blended (by the blend value).


----



## Property Descriptions






- |void| **set_filter_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_filter_enabled**\ (\ )

If `true`, filtering is enabled.


----



## Method Descriptions





When inheriting from [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html), implement this virtual method to override the text caption for this animation node.


----




When inheriting from [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html), implement this virtual method to return a child animation node by its `name`.


----




When inheriting from [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html), implement this virtual method to return all child animation nodes in order as a `name: node` dictionary.


----




When inheriting from [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html), implement this virtual method to return the default value of a `parameter`. Parameters are custom local memory used for your animation nodes, given a resource can be reused in multiple trees.


----




When inheriting from [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html), implement this virtual method to return a list of the properties on this animation node. Parameters are custom local memory used for your animation nodes, given a resource can be reused in multiple trees. Format is similar to [Object.get_property_list()](class_object.md).


----




When inheriting from [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html), implement this virtual method to return whether the blend tree editor should display filter editing on this animation node.


----




When inheriting from [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html), implement this virtual method to return whether the `parameter` is read-only. Parameters are custom local memory used for your animation nodes, given a resource can be reused in multiple trees.


----




**Deprecated:** Currently this is mostly useless as there is a lack of many APIs to extend AnimationNode by GDScript. It is planned that a more flexible API using structures will be provided in the future.

When inheriting from [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html), implement this virtual method to run some code when this animation node is processed. The `time` parameter is a relative delta, unless `seek` is `true`, in which case it is absolute.

Here, call the `blend_input()`, `blend_node()` or `blend_animation()` functions. You can also use `get_parameter()` and `set_parameter()` to modify local memory.

This function should return the delta.


----




Adds an input to the animation node. This is only useful for animation nodes created for use in an [AnimationNodeBlendTree](class_animationnodeblendtree.md). If the addition fails, returns `false`.


----



|void| **blend_animation**\ (\ animation\: [StringName](class_stringname.md), time\: [float](class_float.md), delta\: [float](class_float.md), seeked\: [bool](class_bool.md), is_external_seeking\: [bool](class_bool.md), blend\: [float](class_float.md), looped_flag\: [LoopedFlag](class_animation.md) = 0\ ) `🔗`

Blends an animation by `blend` amount (name must be valid in the linked [AnimationPlayer](class_animationplayer.md)). A `time` and `delta` may be passed, as well as whether `seeked` happened.

A `looped_flag` is used by internal processing immediately after the loop.


----




Blends an input. This is only useful for animation nodes created for an [AnimationNodeBlendTree](class_animationnodeblendtree.md). The `time` parameter is a relative delta, unless `seek` is `true`, in which case it is absolute. A filter mode may be optionally passed.


----




Blend another animation node (in case this animation node contains child animation nodes). This function is only useful if you inherit from [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html) instead, otherwise editors will not display your animation node for addition.


----




Returns the input index which corresponds to `name`. If not found, returns `-1`.


----




Amount of inputs in this animation node, only useful for animation nodes that go into [AnimationNodeBlendTree](class_animationnodeblendtree.md).


----




Gets the name of an input by index.


----




Gets the value of a parameter. Parameters are custom local memory used for your animation nodes, given a resource can be reused in multiple trees.


----




Returns the object id of the [AnimationTree](class_animationtree.md) that owns this node.

**Note:** This method should only be called from within the [AnimationNodeExtension._process_animation_node()](class_animationnodeextension.md) method, and will return an invalid id otherwise.


----




Returns `true` if the given path is filtered.


----




Returns `true` if this animation node is being processed in test-only mode.


----



|void| **remove_input**\ (\ index\: [int](class_int.md)\ ) `🔗`

Removes an input, call this only when inactive.


----



|void| **set_filter_path**\ (\ path\: [NodePath](class_nodepath.md), enable\: [bool](class_bool.md)\ ) `🔗`

Adds or removes a path for the filter.


----




Sets the name of the input at the given `input` index. If the setting fails, returns `false`.


----



|void| **set_parameter**\ (\ name\: [StringName](class_stringname.md), value\: [Variant](class_variant.md)\ ) `🔗`

Sets a custom parameter. These are used as local memory, because resources can be reused across the tree or scenes.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AnimationNodeExtension](class_animationnodeextension.md) · [AnimationNodeTimeSeek](class_animationnodetimeseek.md) · [AnimationTree](class_animationtree.md) · [AnimationNodeBlendTree](class_animationnodeblendtree.md) · [bool](class_bool.md) · [String](class_string.md) · [StringName](class_stringname.md) · [Dictionary](class_dictionary.md) · [Variant](class_variant.md) · [Array](class_array.md) · [float](class_float.md) · [Animation](class_animation.md) · [int](class_int.md) · [NodePath](class_nodepath.md) · [AnimationNodeBlendSpace1D](class_animationnodeblendspace1d.md) · [AnimationNodeBlendSpace2D](class_animationnodeblendspace2d.md) · [AnimationNodeStateMachine](class_animationnodestatemachine.md) · [AnimationNodeAnimation](class_animationnodeanimation.md) · [AnimationNodeTransition](class_animationnodetransition.md) · [AnimationPlayer](class_animationplayer.md) · [Using AnimationTree](../tutorials/animation/animation_tree.md)
