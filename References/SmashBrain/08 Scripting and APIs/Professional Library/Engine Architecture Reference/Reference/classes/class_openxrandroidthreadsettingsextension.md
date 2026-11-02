---
title: "Godot 4.7 - OpenXRAndroidThreadSettingsExtension"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxrandroidthreadsettingsextension.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxrandroidthreadsettingsextension.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxrandroidthreadsettingsextension.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRAndroidThreadSettingsExtension


**Inherits:** [OpenXRExtensionWrapper](class_openxrextensionwrapper.md) **<** [Object](class_object.md)

Wraps the [XR_KHR_android_thread_settings](https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html#XR_KHR_android_thread_settings) extension.



## Description


For XR to be comfortable, it is important for applications to deliver frames quickly and consistently. In order to make sure the important application threads get their full share of time, these threads must be identified to the system, which will adjust their scheduling priority accordingly.



## Methods




```text
+-------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`set_application_thread_type<class_OpenXRAndroidThreadSettingsExtension_method_set_application_thread_type>`\ (\ thread_type\: :ref:`ThreadType<enum_OpenXRAndroidThreadSettingsExtension_ThreadType>`, thread_id\: :ref:`int<class_int>` = 0\ ) |
+-------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **ThreadType**: `🔗`




Hints to the XR runtime that the thread is doing time critical CPU tasks.




Hints to the XR runtime that the thread is doing background CPU tasks.




Hints to the XR runtime that the thread is doing time critical graphics device tasks.




Hints to the XR runtime that the thread is doing background graphics device tasks.


----



## Method Descriptions





Sets the thread type of the given thread, so that the XR runtime can adjust its scheduling priority accordingly.

\ `thread_id` refers to the OS thread id (ie from `gettid()`). When `thread_id` is `0`, it will set the thread type of the current thread.

**NOTE:** The id returned by [Thread.get_id()](class_thread.md) is incompatible with `thread_id`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [OpenXRExtensionWrapper](class_openxrextensionwrapper.md) · [Object](class_object.md) · [bool](class_bool.md) · [int](class_int.md) · [Thread](class_thread.md)
