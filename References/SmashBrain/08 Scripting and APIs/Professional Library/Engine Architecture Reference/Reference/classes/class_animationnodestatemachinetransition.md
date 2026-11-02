---
title: "Godot 4.7 - AnimationNodeStateMachineTransition"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animationnodestatemachinetransition.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animationnodestatemachinetransition.rst) · [Unmodified local source](../../Source%20Files/classes/class_animationnodestatemachinetransition.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimationNodeStateMachineTransition


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A transition within an [AnimationNodeStateMachine](class_animationnodestatemachine.md) connecting two [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html)\ s.



## Description


The path generated when using [AnimationNodeStateMachinePlayback.travel()](class_animationnodestatemachineplayback.md) is limited to the nodes connected by **AnimationNodeStateMachineTransition**.

You can set the timing and conditions of the transition in detail.



## Tutorials


- [Using AnimationTree](../tutorials/animation/animation_tree.md)



## Properties




```text
+--------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`StringName<class_StringName>`                                      | :ref:`advance_condition<class_AnimationNodeStateMachineTransition_property_advance_condition>`   | ``&""``   |
+--------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`String<class_String>`                                              | :ref:`advance_expression<class_AnimationNodeStateMachineTransition_property_advance_expression>` | ``""``    |
+--------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`AdvanceMode<enum_AnimationNodeStateMachineTransition_AdvanceMode>` | :ref:`advance_mode<class_AnimationNodeStateMachineTransition_property_advance_mode>`             | ``1``     |
+--------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                                  | :ref:`break_loop_at_end<class_AnimationNodeStateMachineTransition_property_break_loop_at_end>`   | ``false`` |
+--------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                                    | :ref:`priority<class_AnimationNodeStateMachineTransition_property_priority>`                     | ``1``     |
+--------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                                  | :ref:`reset<class_AnimationNodeStateMachineTransition_property_reset>`                           | ``true``  |
+--------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`SwitchMode<enum_AnimationNodeStateMachineTransition_SwitchMode>`   | :ref:`switch_mode<class_AnimationNodeStateMachineTransition_property_switch_mode>`               | ``0``     |
+--------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`Curve<class_Curve>`                                                | :ref:`xfade_curve<class_AnimationNodeStateMachineTransition_property_xfade_curve>`               |           |
+--------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                                | :ref:`xfade_time<class_AnimationNodeStateMachineTransition_property_xfade_time>`                 | ``0.0``   |
+--------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
```



----



## Signals




**advance_condition_changed**\ (\ ) `🔗`

Emitted when `advance_condition` is changed.


----



## Enumerations




enum **SwitchMode**: `🔗`




Switch to the next state immediately. The current state will end and blend into the beginning of the new one.




Switch to the next state immediately, but will seek the new state to the playback position of the old state.




Wait for the current state playback to end, then switch to the beginning of the next state animation.


----



enum **AdvanceMode**: `🔗`




Don't use this transition.




Only use this transition during [AnimationNodeStateMachinePlayback.travel()](class_animationnodestatemachineplayback.md).




Automatically use this transition if the `advance_condition` and `advance_expression` checks are `true` (if assigned).


----



## Property Descriptions






- |void| **set_advance_condition**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_advance_condition**\ (\ )

Turn on auto advance when this condition is set. The provided name will become a boolean parameter on the [AnimationTree](class_animationtree.md) that can be controlled from code (see `Using AnimationTree <../tutorials/animation/animation_tree.html#controlling-from-code>`__). For example, if [AnimationTree.tree_root](class_animationtree.md) is an [AnimationNodeStateMachine](class_animationnodestatemachine.md) and `advance_condition` is set to `"idle"`:




```gdscript
$animation_tree.set("parameters/conditions/idle", is_on_floor and (linear_velocity.x == 0))
```


```csharp
GetNode<AnimationTree>("animation_tree").Set("parameters/conditions/idle", IsOnFloor && (LinearVelocity.X == 0));
```


----





- |void| **set_advance_expression**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_advance_expression**\ (\ )

Use an expression as a condition for state machine transitions. It is possible to create complex animation advance conditions for switching between states and gives much greater flexibility for creating complex state machines by directly interfacing with the script code.


----





- |void| **set_advance_mode**\ (\ value\: `AdvanceMode`\ )
- `AdvanceMode` **get_advance_mode**\ (\ )

Determines whether the transition should be disabled, enabled when using [AnimationNodeStateMachinePlayback.travel()](class_animationnodestatemachineplayback.md), or traversed automatically if the `advance_condition` and `advance_expression` checks are `true` (if assigned).


----





- |void| **set_break_loop_at_end**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_loop_broken_at_end**\ (\ )

If `true`, breaks the loop at the end of the loop cycle for transition, even if the animation is looping.


----





- |void| **set_priority**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_priority**\ (\ )

Lower priority transitions are preferred when travelling through the tree via [AnimationNodeStateMachinePlayback.travel()](class_animationnodestatemachineplayback.md) or `advance_mode` is set to `ADVANCE_MODE_AUTO`.


----





- |void| **set_reset**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_reset**\ (\ )

If `true`, the destination animation is played back from the beginning when switched.


----





- |void| **set_switch_mode**\ (\ value\: `SwitchMode`\ )
- `SwitchMode` **get_switch_mode**\ (\ )

The transition type.


----





- |void| **set_xfade_curve**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_xfade_curve**\ (\ )

Ease curve for better control over cross-fade between this state and the next. Should be a unit [Curve](class_curve.md).


----





- |void| **set_xfade_time**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_xfade_time**\ (\ )

The time to cross-fade between this state and the next.

**Note:** [AnimationNodeStateMachine](class_animationnodestatemachine.md) transitions the current state immediately after the start of the fading. The precise remaining time can only be inferred from the main animation. When [AnimationNodeOutput](https://docs.godotengine.org/en/4.7/classes/class_animationnodeoutput.html) is considered as the most upstream, so the `xfade_time` is not scaled depending on the downstream delta. See also [AnimationNodeOneShot.fadeout_time](class_animationnodeoneshot.md).

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AnimationNodeStateMachine](class_animationnodestatemachine.md) · [AnimationNodeStateMachinePlayback](class_animationnodestatemachineplayback.md) · [StringName](class_stringname.md) · [String](class_string.md) · [bool](class_bool.md) · [int](class_int.md) · [Curve](class_curve.md) · [float](class_float.md) · [AnimationTree](class_animationtree.md) · [AnimationNodeOneShot](class_animationnodeoneshot.md) · [Using AnimationTree](../tutorials/animation/animation_tree.md)
