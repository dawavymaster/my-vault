---
title: "Godot 4.7 - Logger"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_logger.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_logger.rst) · [Unmodified local source](../../Source%20Files/classes/class_logger.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Logger


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Custom logger to receive messages from the internal error/warning stream.



## Description


Custom logger to receive messages from the internal error/warning stream. Loggers are registered via [OS.add_logger()](class_os.md).



## Tutorials


- [Logging](../tutorials/scripting/logging.md)



## Methods




```text
+--------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`_log_error<class_Logger_private_method__log_error>`\ (\ function\: :ref:`String<class_String>`, file\: :ref:`String<class_String>`, line\: :ref:`int<class_int>`, code\: :ref:`String<class_String>`, rationale\: :ref:`String<class_String>`, editor_notify\: :ref:`bool<class_bool>`, error_type\: :ref:`int<class_int>`, script_backtraces\: :ref:`Array<class_Array>`\[:ref:`ScriptBacktrace<class_ScriptBacktrace>`\]\ ) |virtual| |
+--------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`_log_message<class_Logger_private_method__log_message>`\ (\ message\: :ref:`String<class_String>`, error\: :ref:`bool<class_bool>`\ ) |virtual|                                                                                                                                                                                                                                                                                         |
+--------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **ErrorType**: `🔗`




The message received is an error.




The message received is a warning.




The message received is a script error.




The message received is a shader error.


----



## Method Descriptions




|void| **_log_error**\ (\ function\: [String](class_string.md), file\: [String](class_string.md), line\: [int](class_int.md), code\: [String](class_string.md), rationale\: [String](class_string.md), editor_notify\: [bool](class_bool.md), error_type\: [int](class_int.md), script_backtraces\: [Array](class_array.md)\[[ScriptBacktrace](class_scriptbacktrace.md)\]\ ) |virtual| `🔗`

Called when an error is logged. The error provides the `function`, `file`, and `line` that it originated from, as well as either the `code` that generated the error or a `rationale`.

The type of error provided by `error_type` is described in the `ErrorType` enumeration.

Additionally, `script_backtraces` provides backtraces for each of the script languages. These will only contain stack frames in editor builds and debug builds by default. To enable them for release builds as well, you need to enable [ProjectSettings.debug/settings/gdscript/always_track_call_stacks](class_projectsettings.md).

**Warning:** This method will be called from threads other than the main thread, possibly at the same time, so you will need to have some kind of thread-safety in your implementation of it, like a [Mutex](class_mutex.md).

**Note:** `script_backtraces` will not contain any captured variables, due to its prohibitively high cost. To get those, you will need to capture the backtraces yourself, from within the **Logger** virtual methods, using [Engine.capture_script_backtraces()](class_engine.md).

**Note:** Logging errors from this method using functions like [@GlobalScope.push_error()](class_@globalscope.md) or [@GlobalScope.push_warning()](class_@globalscope.md) is not supported, as it could cause infinite recursion. These errors will only show up in the console output.


----



|void| **_log_message**\ (\ message\: [String](class_string.md), error\: [bool](class_bool.md)\ ) |virtual| `🔗`

Called when a message is logged. If `error` is `true`, then this message was meant to be sent to `stderr`.

**Warning:** This method will be called from threads other than the main thread, possibly at the same time, so you will need to have some kind of thread-safety in your implementation of it, like a [Mutex](class_mutex.md).

**Note:** Logging another message from this method using functions like [@GlobalScope.print()](class_@globalscope.md) is not supported, as it could cause infinite recursion. These messages will only show up in the console output.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Description](class_os.md) · [String](class_string.md) · [int](class_int.md) · [bool](class_bool.md) · [Array](class_array.md) · [ScriptBacktrace](class_scriptbacktrace.md) · [ProjectSettings](class_projectsettings.md) · [Mutex](class_mutex.md) · [Engine](class_engine.md) · [@GlobalScope](class_@globalscope.md) · [Logging](../tutorials/scripting/logging.md)
