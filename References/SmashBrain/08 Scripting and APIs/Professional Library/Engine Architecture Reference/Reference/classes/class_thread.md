---
title: "Godot 4.7 - Thread"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_thread.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_thread.rst) · [Unmodified local source](../../Source%20Files/classes/class_thread.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Thread


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A unit of execution in a process.



## Description


A unit of execution in a process. Can run methods on [Object](class_object.md)\ s simultaneously. The use of synchronization via [Mutex](class_mutex.md) or [Semaphore](class_semaphore.md) is advised if working with shared objects.

**Warning:** To ensure proper cleanup without crashes or deadlocks, when a **Thread**'s reference count reaches zero and it is therefore destroyed, the following conditions must be met:

- It must not have any [Mutex](class_mutex.md) objects locked.

- It must not be waiting on any [Semaphore](class_semaphore.md) objects.

- `wait_to_finish()` should have been called on it.



## Tutorials


- [Using multiple threads](../tutorials/performance/using_multiple_threads.md)

- [Thread-safe APIs](../tutorials/performance/thread_safe_apis.md)

- [3D Voxel Demo](https://godotengine.org/asset-library/asset/2755)



## Methods




```text
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`           | :ref:`get_id<class_Thread_method_get_id>`\ (\ ) |const|                                                                                         |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`               | :ref:`is_alive<class_Thread_method_is_alive>`\ (\ ) |const|                                                                                     |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`               | :ref:`is_main_thread<class_Thread_method_is_main_thread>`\ (\ ) |static|                                                                        |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`               | :ref:`is_started<class_Thread_method_is_started>`\ (\ ) |const|                                                                                 |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`set_thread_safety_checks_enabled<class_Thread_method_set_thread_safety_checks_enabled>`\ (\ enabled\: :ref:`bool<class_bool>`\ ) |static| |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`start<class_Thread_method_start>`\ (\ callable\: :ref:`Callable<class_Callable>`, priority\: :ref:`Priority<enum_Thread_Priority>` = 1\ ) |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`         | :ref:`wait_to_finish<class_Thread_method_wait_to_finish>`\ (\ )                                                                                 |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Priority**: `🔗`




A thread running with lower priority than normally.




A thread with a standard priority.




A thread running with higher priority than normally.


----



## Method Descriptions





Returns the current **Thread**'s ID, uniquely identifying it among all threads. If the **Thread** has not started running or if `wait_to_finish()` has been called, this returns an empty string.


----




Returns `true` if this **Thread** is currently running the provided function. This is useful for determining if `wait_to_finish()` can be called without blocking the calling thread.

To check if a **Thread** is joinable, use `is_started()`.


----




Returns `true` if the thread this method was called from is the main thread.

**Note:** This is a static method and isn't associated with a specific **Thread** object.


----




Returns `true` if this **Thread** has been started. Once started, this will return `true` until it is joined using `wait_to_finish()`. For checking if a **Thread** is still executing its task, use `is_alive()`.


----



|void| **set_thread_safety_checks_enabled**\ (\ enabled\: [bool](class_bool.md)\ ) |static| `🔗`

Sets whether the thread safety checks the engine normally performs in methods of certain classes (e.g., [Node](class_node.md)) should happen **on the current thread**.

The default, for every thread, is that they are enabled (as if called with `enabled` being `true`).

Those checks are conservative. That means that they will only succeed in considering a call thread-safe (and therefore allow it to happen) if the engine can guarantee such safety.

Because of that, there may be cases where the user may want to disable them (`enabled` being `false`) to make certain operations allowed again. By doing so, it becomes the user's responsibility to ensure thread safety (e.g., by using [Mutex](class_mutex.md)) for those objects that are otherwise protected by the engine.

**Note:** This is an advanced usage of the engine. You are advised to use it only if you know what you are doing and there is no safer way.

**Note:** This is useful for scripts running on either arbitrary **Thread** objects or tasks submitted to the [WorkerThreadPool](class_workerthreadpool.md). It doesn't apply to code running during [Node](class_node.md) group processing, where the checks will be always performed.

**Note:** Even in the case of having disabled the checks in a [WorkerThreadPool](class_workerthreadpool.md) task, there's no need to re-enable them at the end. The engine will do so.


----




Starts a new **Thread** that calls `callable`.

If the method takes some arguments, you can pass them using [Callable.bind()](class_callable.md).

The `priority` of the **Thread** can be changed by passing a value from the `Priority` enum.

Returns [@GlobalScope.OK](class_@globalscope.md) on success, or [@GlobalScope.ERR_CANT_CREATE](class_@globalscope.md) on failure.


----




Joins the **Thread** and waits for it to finish. Returns the output of the [Callable](class_callable.md) passed to `start()`.

Should either be used when you want to retrieve the value returned from the method called by the **Thread** or before freeing the instance that contains the **Thread**.

To determine if this can be called without blocking the calling thread, check if `is_alive()` is `false`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Mutex](class_mutex.md) · [Semaphore](class_semaphore.md) · [String](class_string.md) · [bool](class_bool.md) · [@GlobalScope](class_@globalscope.md) · [Callable](class_callable.md) · [Variant](class_variant.md) · [Node](class_node.md) · [WorkerThreadPool](class_workerthreadpool.md) · [Using multiple threads](../tutorials/performance/using_multiple_threads.md) · [Thread-safe APIs](../tutorials/performance/thread_safe_apis.md)
