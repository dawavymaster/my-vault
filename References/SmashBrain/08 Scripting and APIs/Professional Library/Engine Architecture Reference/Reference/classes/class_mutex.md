---
title: "Godot 4.7 - Mutex"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_mutex.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_mutex.rst) · [Unmodified local source](../../Source%20Files/classes/class_mutex.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Mutex


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A binary [Semaphore](class_semaphore.md) for synchronization of multiple [Thread](class_thread.md)\ s.



## Description


A synchronization mutex (mutual exclusion). This is used to synchronize multiple [Thread](class_thread.md)\ s, and is equivalent to a binary [Semaphore](class_semaphore.md). It guarantees that only one thread can access a critical section at a time.

This is a reentrant mutex, meaning that it can be locked multiple times by one thread, provided it also unlocks it as many times.

**Warning:** To ensure proper cleanup without crashes or deadlocks, the following conditions must be met:

- When a **Mutex**'s reference count reaches zero and it is therefore destroyed, no threads (including the one on which the destruction will happen) must have it locked.

- When a [Thread](class_thread.md)'s reference count reaches zero and it is therefore destroyed, it must not have any mutex locked.



## Tutorials


- [Using multiple threads](../tutorials/performance/using_multiple_threads.md)

- [Thread-safe APIs](../tutorials/performance/thread_safe_apis.md)



## Methods




```text
+-------------------------+----------------------------------------------------+
| |void|                  | :ref:`lock<class_Mutex_method_lock>`\ (\ )         |
+-------------------------+----------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`try_lock<class_Mutex_method_try_lock>`\ (\ ) |
+-------------------------+----------------------------------------------------+
| |void|                  | :ref:`unlock<class_Mutex_method_unlock>`\ (\ )     |
+-------------------------+----------------------------------------------------+
```



----



## Method Descriptions




|void| **lock**\ (\ ) `🔗`

Locks this **Mutex**, blocks until it is unlocked by the current owner.

**Note:** This function returns without blocking if the thread already has ownership of the mutex.


----




Tries locking this **Mutex**, but does not block. Returns `true` on success, `false` otherwise.

**Note:** This function returns `true` if the thread already has ownership of the mutex.


----



|void| **unlock**\ (\ ) `🔗`

Unlocks this **Mutex**, leaving it to other threads.

**Note:** If a thread called `lock()` or `try_lock()` multiple times while already having ownership of the mutex, it must also call `unlock()` the same number of times in order to unlock it correctly.

**Warning:** Calling `unlock()` more times than `lock()` on a given thread, thus ending up trying to unlock a non-locked mutex, is wrong and may causes crashes or deadlocks.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Semaphore](class_semaphore.md) · [Thread](class_thread.md) · [bool](class_bool.md) · [Using multiple threads](../tutorials/performance/using_multiple_threads.md) · [Thread-safe APIs](../tutorials/performance/thread_safe_apis.md)
