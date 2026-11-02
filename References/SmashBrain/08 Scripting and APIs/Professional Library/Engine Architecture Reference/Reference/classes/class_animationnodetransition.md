---
title: "Godot 4.7 - AnimationNodeTransition"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animationnodetransition.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animationnodetransition.rst) · [Unmodified local source](../../Source%20Files/classes/class_animationnodetransition.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimationNodeTransition


**Inherits:** [AnimationNodeSync](https://docs.godotengine.org/en/4.7/classes/class_animationnodesync.html) **<** [AnimationNode](class_animationnode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A transition within an [AnimationTree](class_animationtree.md) connecting two [AnimationNode](class_animationnode.md)\ s.



## Description


Simple state machine for cases which don't require a more advanced [AnimationNodeStateMachine](class_animationnodestatemachine.md). Animations can be connected to the inputs and transition times can be specified.

After setting the request and changing the animation playback, the transition node automatically clears the request on the next process frame by setting its `transition_request` value to empty.

**Note:** When using a cross-fade, `current_state` and `current_index` change to the next state immediately after the cross-fade begins.




```gdscript
# Play child animation connected to "state_2" port.
animation_tree.set("parameters/Transition/transition_request", "state_2")
# Alternative syntax (same result as above).
animation_tree["parameters/Transition/transition_request"] = "state_2"

# Get current state name (read-only).
animation_tree.get("parameters/Transition/current_state")
# Alternative syntax (same result as above).
animation_tree["parameters/Transition/current_state"]

# Get current state index (read-only).
animation_tree.get("parameters/Transition/current_index")
# Alternative syntax (same result as above).
animation_tree["parameters/Transition/current_index"]
```


```csharp
// Play child animation connected to "state_2" port.
animationTree.Set("parameters/Transition/transition_request", "state_2");

// Get current state name (read-only).
animationTree.Get("parameters/Transition/current_state");

// Get current state index (read-only).
animationTree.Get("parameters/Transition/current_index");
```



## Tutorials


- [Using AnimationTree](../tutorials/animation/animation_tree.md)

- [3D Platformer Demo](https://godotengine.org/asset-library/asset/2748)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+---------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`allow_transition_to_self<class_AnimationNodeTransition_property_allow_transition_to_self>` | ``false`` |
+---------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`     | :ref:`input_count<class_AnimationNodeTransition_property_input_count>`                           | ``0``     |
+---------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`Curve<class_Curve>` | :ref:`xfade_curve<class_AnimationNodeTransition_property_xfade_curve>`                           |           |
+---------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`xfade_time<class_AnimationNodeTransition_property_xfade_time>`                             | ``0.0``   |
+---------------------------+--------------------------------------------------------------------------------------------------+-----------+
```




## Methods




```text
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_input_loop_broken_at_end<class_AnimationNodeTransition_method_is_input_loop_broken_at_end>`\ (\ input\: :ref:`int<class_int>`\ ) |const|                           |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_input_reset<class_AnimationNodeTransition_method_is_input_reset>`\ (\ input\: :ref:`int<class_int>`\ ) |const|                                                     |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_input_set_as_auto_advance<class_AnimationNodeTransition_method_is_input_set_as_auto_advance>`\ (\ input\: :ref:`int<class_int>`\ ) |const|                         |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_input_as_auto_advance<class_AnimationNodeTransition_method_set_input_as_auto_advance>`\ (\ input\: :ref:`int<class_int>`, enable\: :ref:`bool<class_bool>`\ )     |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_input_break_loop_at_end<class_AnimationNodeTransition_method_set_input_break_loop_at_end>`\ (\ input\: :ref:`int<class_int>`, enable\: :ref:`bool<class_bool>`\ ) |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_input_reset<class_AnimationNodeTransition_method_set_input_reset>`\ (\ input\: :ref:`int<class_int>`, enable\: :ref:`bool<class_bool>`\ )                         |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_allow_transition_to_self**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_allow_transition_to_self**\ (\ )

If `true`, allows transition to the self state. When the reset option is enabled in input, the animation is restarted. If `false`, nothing happens on the transition to the self state.


----





- |void| **set_input_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_input_count**\ (\ )

The number of enabled input ports for this animation node.


----





- |void| **set_xfade_curve**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_xfade_curve**\ (\ )

Determines how cross-fading between animations is eased. If empty, the transition will be linear. Should be a unit [Curve](class_curve.md).


----





- |void| **set_xfade_time**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_xfade_time**\ (\ )

Cross-fading time (in seconds) between each animation connected to the inputs.

**Note:** **AnimationNodeTransition** transitions the current state immediately after the start of the fading. The precise remaining time can only be inferred from the main animation. When [AnimationNodeOutput](https://docs.godotengine.org/en/4.7/classes/class_animationnodeoutput.html) is considered as the most upstream, so the `xfade_time` is not scaled depending on the downstream delta. See also [AnimationNodeOneShot.fadeout_time](class_animationnodeoneshot.md).


----



## Method Descriptions





Returns whether the animation breaks the loop at the end of the loop cycle for transition.


----




Returns whether the animation restarts when the animation transitions from the other animation.


----




Returns `true` if auto-advance is enabled for the given `input` index.


----



|void| **set_input_as_auto_advance**\ (\ input\: [int](class_int.md), enable\: [bool](class_bool.md)\ ) `🔗`

Enables or disables auto-advance for the given `input` index. If enabled, state changes to the next input after playing the animation once. If enabled for the last input state, it loops to the first.


----



|void| **set_input_break_loop_at_end**\ (\ input\: [int](class_int.md), enable\: [bool](class_bool.md)\ ) `🔗`

If `true`, breaks the loop at the end of the loop cycle for transition, even if the animation is looping.


----



|void| **set_input_reset**\ (\ input\: [int](class_int.md), enable\: [bool](class_bool.md)\ ) `🔗`

If `true`, the destination animation is restarted when the animation transitions.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [AnimationNode](class_animationnode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AnimationTree](class_animationtree.md) · [AnimationNodeStateMachine](class_animationnodestatemachine.md) · [bool](class_bool.md) · [int](class_int.md) · [Curve](class_curve.md) · [float](class_float.md) · [AnimationNodeOneShot](class_animationnodeoneshot.md) · [Using AnimationTree](../tutorials/animation/animation_tree.md)
