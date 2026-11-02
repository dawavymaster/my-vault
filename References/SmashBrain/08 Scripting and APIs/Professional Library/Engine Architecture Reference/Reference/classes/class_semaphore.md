---
title: "Godot 4.7 - Semaphore"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_semaphore.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_semaphore.rst) · [Unmodified local source](../../Source%20Files/classes/class_semaphore.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Semaphore


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A synchronization mechanism used to control access to a shared resource by [Thread](class_thread.md)\ s.



## Description


A synchronization semaphore that can be used to synchronize multiple [Thread](class_thread.md)\ s. Initialized to zero on creation. For a binary version, see [Mutex](class_mutex.md).

**Warning:** Semaphores must be used carefully to avoid deadlocks.

**Warning:** To guarantee that the operating system is able to perform proper cleanup (no crashes, no deadlocks), these conditions must be met:

- When a **Semaphore**'s reference count reaches zero and it is therefore destroyed, no threads must be waiting on it.

- When a [Thread](class_thread.md)'s reference count reaches zero and it is therefore destroyed, it must not be waiting on any semaphore.



## Tutorials


- [Using multiple threads](../tutorials/performance/using_multiple_threads.md)

- [Thread-safe APIs](../tutorials/performance/thread_safe_apis.md)



## Methods




```text
+-------------------------+-----------------------------------------------------------------------------------+
| |void|                  | :ref:`post<class_Semaphore_method_post>`\ (\ count\: :ref:`int<class_int>` = 1\ ) |
+-------------------------+-----------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`try_wait<class_Semaphore_method_try_wait>`\ (\ )                            |
+-------------------------+-----------------------------------------------------------------------------------+
| |void|                  | :ref:`wait<class_Semaphore_method_wait>`\ (\ )                                    |
+-------------------------+-----------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **post**\ (\ count\: [int](class_int.md) = 1\ ) `🔗`

Lowers the **Semaphore**, allowing one thread in, or more if `count` is specified.


----




Like `wait()`, but won't block, so if the value is zero, fails immediately and returns `false`. If non-zero, it returns `true` to report success.


----



|void| **wait**\ (\ ) `🔗`

Waits for the **Semaphore**, if its value is zero, blocks until non-zero.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Thread](class_thread.md) · [Mutex](class_mutex.md) · [int](class_int.md) · [bool](class_bool.md) · [Using multiple threads](../tutorials/performance/using_multiple_threads.md) · [Thread-safe APIs](../tutorials/performance/thread_safe_apis.md)
