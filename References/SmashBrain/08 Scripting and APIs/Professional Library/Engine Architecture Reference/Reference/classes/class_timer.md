---
title: "Godot 4.7 - Timer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_timer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_timer.rst) · [Unmodified local source](../../Source%20Files/classes/class_timer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Timer


**Inherits:** [Node](class_node.md) **<** [Object](class_object.md)

A countdown timer.



## Description


The **Timer** node is a countdown timer and is the simplest way to handle time-based logic in the engine. When a timer reaches the end of its `wait_time`, it will emit the `timeout` signal.

After a timer enters the scene tree, it can be manually started with `start()`. A timer node is also started automatically if `autostart` is `true`.

Without requiring much code, a timer node can be added and configured in the editor. The `timeout` signal it emits can also be connected through the Signals dock in the editor:


```text
func _on_timer_timeout():
    print("Time to attack!")
```

**Note:** To create a one-shot timer without instantiating a node, use [SceneTree.create_timer()](class_scenetree.md).

**Note:** Timers are affected by [Engine.time_scale](class_engine.md) unless `ignore_time_scale` is `true`. The higher the time scale, the sooner timers will end. How often a timer processes may depend on the framerate or [Engine.physics_ticks_per_second](class_engine.md).



## Tutorials


- [2D Dodge The Creeps Demo](https://godotengine.org/asset-library/asset/2712)



## Properties




```text
+--------------------------------------------------------------+------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                      | :ref:`autostart<class_Timer_property_autostart>`                 | ``false`` |
+--------------------------------------------------------------+------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                      | :ref:`ignore_time_scale<class_Timer_property_ignore_time_scale>` | ``false`` |
+--------------------------------------------------------------+------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                      | :ref:`one_shot<class_Timer_property_one_shot>`                   | ``false`` |
+--------------------------------------------------------------+------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                      | :ref:`paused<class_Timer_property_paused>`                       |           |
+--------------------------------------------------------------+------------------------------------------------------------------+-----------+
| :ref:`TimerProcessCallback<enum_Timer_TimerProcessCallback>` | :ref:`process_callback<class_Timer_property_process_callback>`   | ``1``     |
+--------------------------------------------------------------+------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                    | :ref:`time_left<class_Timer_property_time_left>`                 |           |
+--------------------------------------------------------------+------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                    | :ref:`wait_time<class_Timer_property_wait_time>`                 | ``1.0``   |
+--------------------------------------------------------------+------------------------------------------------------------------+-----------+
```




## Methods




```text
+-------------------------+-----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_stopped<class_Timer_method_is_stopped>`\ (\ ) |const|                          |
+-------------------------+-----------------------------------------------------------------------------------------+
| |void|                  | :ref:`start<class_Timer_method_start>`\ (\ time_sec\: :ref:`float<class_float>` = -1\ ) |
+-------------------------+-----------------------------------------------------------------------------------------+
| |void|                  | :ref:`stop<class_Timer_method_stop>`\ (\ )                                              |
+-------------------------+-----------------------------------------------------------------------------------------+
```



----



## Signals




**timeout**\ (\ ) `🔗`

Emitted when the timer reaches the end.


----



## Enumerations




enum **TimerProcessCallback**: `🔗`




Update the timer every physics process frame (see [Node.NOTIFICATION_INTERNAL_PHYSICS_PROCESS](class_node.md)).




Update the timer every process (rendered) frame (see [Node.NOTIFICATION_INTERNAL_PROCESS](class_node.md)).


----



## Property Descriptions






- |void| **set_autostart**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **has_autostart**\ (\ )

If `true`, the timer will start immediately when it enters the scene tree.

**Note:** After the timer enters the tree, this property is automatically set to `false`.

**Note:** This property does nothing when the timer is running in the editor.


----





- |void| **set_ignore_time_scale**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_ignoring_time_scale**\ (\ )

If `true`, the timer will ignore [Engine.time_scale](class_engine.md) and update with the real, elapsed time.


----





- |void| **set_one_shot**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_one_shot**\ (\ )

If `true`, the timer will stop after reaching the end. Otherwise, as by default, the timer will automatically restart.


----





- |void| **set_paused**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_paused**\ (\ )

If `true`, the timer is paused. A paused timer does not process until this property is set back to `false`, even when `start()` is called. See also `stop()`.


----





- |void| **set_timer_process_callback**\ (\ value\: `TimerProcessCallback`\ )
- `TimerProcessCallback` **get_timer_process_callback**\ (\ )

Specifies when the timer is updated during the main loop.


----





- [float](class_float.md) **get_time_left**\ (\ )

The timer's remaining time in seconds. This is always `0` if the timer is stopped.

**Note:** This property is read-only and cannot be modified. It is based on `wait_time`.


----





- |void| **set_wait_time**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_wait_time**\ (\ )

The time required for the timer to end, in seconds. This property can also be set every time `start()` is called.

**Note:** Timers can only process once per physics or process frame (depending on the `process_callback`). An unstable framerate may cause the timer to end inconsistently, which is especially noticeable if the wait time is lower than roughly `0.05` seconds. For very short timers, it is recommended to write your own code instead of using a **Timer** node. Timers are also affected by [Engine.time_scale](class_engine.md).


----



## Method Descriptions





Returns `true` if the timer is stopped or has not started.


----



|void| **start**\ (\ time_sec\: [float](class_float.md) = -1\ ) `🔗`

Starts the timer, or resets the timer if it was started already. Fails if the timer is not inside the scene tree. If `time_sec` is greater than `0`, this value is used for the `wait_time`.

**Note:** This method does not resume a paused timer. See `paused`.


----



|void| **stop**\ (\ ) `🔗`

Stops the timer. See also `paused`. Unlike `start()`, this can safely be called if the timer is not inside the scene tree.

**Note:** Calling `stop()` does not emit the `timeout` signal, as the timer is not considered to have timed out. If this is desired, use `$Timer.timeout.emit()` after calling `stop()` to manually emit the signal.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node](class_node.md) · [Object](class_object.md) · [SceneTree](class_scenetree.md) · [Engine](class_engine.md) · [bool](class_bool.md) · [float](class_float.md)
