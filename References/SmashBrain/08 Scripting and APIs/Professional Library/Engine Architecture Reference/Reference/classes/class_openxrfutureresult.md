---
title: "Godot 4.7 - OpenXRFutureResult"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxrfutureresult.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxrfutureresult.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxrfutureresult.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRFutureResult


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Result object tracking the asynchronous result of an OpenXR Future object.



## Description


Result object tracking the asynchronous result of an OpenXR Future object, you can use this object to track the result status.



## Methods




```text
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`cancel_future<class_OpenXRFutureResult_method_cancel_future>`\ (\ )                                                     |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                     | :ref:`get_future<class_OpenXRFutureResult_method_get_future>`\ (\ ) |const|                                                   |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                             | :ref:`get_result_value<class_OpenXRFutureResult_method_get_result_value>`\ (\ ) |const|                                       |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
| :ref:`ResultStatus<enum_OpenXRFutureResult_ResultStatus>` | :ref:`get_status<class_OpenXRFutureResult_method_get_status>`\ (\ ) |const|                                                   |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`set_result_value<class_OpenXRFutureResult_method_set_result_value>`\ (\ result_value\: :ref:`Variant<class_Variant>`\ ) |
+-----------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**completed**\ (\ result\: `OpenXRFutureResult`\ ) `🔗`

Emitted when the asynchronous function is finished or has been cancelled.


----



## Enumerations




enum **ResultStatus**: `🔗`




The asynchronous function is running.




The asynchronous function has finished.




The asynchronous function has been cancelled.


----



## Method Descriptions




|void| **cancel_future**\ (\ ) `🔗`

Cancel this future, this will interrupt and stop the asynchronous function.


----




Return the `XrFutureEXT` value this result relates to.


----




Returns the result value of our asynchronous function (if set by the extension). The type of this result value depends on the function being called. Consult the documentation of the relevant function.


----




Returns the status of this result.


----



|void| **set_result_value**\ (\ result_value\: [Variant](class_variant.md)\ ) `🔗`

Stores the result value we expose to the user.

**Note:** This method should only be called by an OpenXR extension that implements an asynchronous function.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [int](class_int.md) · [Variant](class_variant.md)
