---
title: "Godot 4.7 - EditorDebuggerSession"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editordebuggersession.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editordebuggersession.rst) · [Unmodified local source](../../Source%20Files/classes/class_editordebuggersession.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorDebuggerSession


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A class to interact with the editor debugger.



## Description


This class cannot be directly instantiated and must be retrieved via an [EditorDebuggerPlugin](class_editordebuggerplugin.md).

You can add tabs to the session UI via `add_session_tab()`, send messages via `send_message()`, and toggle [EngineProfiler](https://docs.godotengine.org/en/4.7/classes/class_engineprofiler.html)\ s via `toggle_profiler()`.



## Methods




```text
+-------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`add_session_tab<class_EditorDebuggerSession_method_add_session_tab>`\ (\ control\: :ref:`Control<class_Control>`\ )                                                                         |
+-------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_active<class_EditorDebuggerSession_method_is_active>`\ (\ )                                                                                                                              |
+-------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_breaked<class_EditorDebuggerSession_method_is_breaked>`\ (\ )                                                                                                                            |
+-------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_debuggable<class_EditorDebuggerSession_method_is_debuggable>`\ (\ )                                                                                                                      |
+-------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`remove_session_tab<class_EditorDebuggerSession_method_remove_session_tab>`\ (\ control\: :ref:`Control<class_Control>`\ )                                                                   |
+-------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`send_message<class_EditorDebuggerSession_method_send_message>`\ (\ message\: :ref:`String<class_String>`, data\: :ref:`Array<class_Array>` = []\ )                                          |
+-------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_breakpoint<class_EditorDebuggerSession_method_set_breakpoint>`\ (\ path\: :ref:`String<class_String>`, line\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )               |
+-------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`toggle_profiler<class_EditorDebuggerSession_method_toggle_profiler>`\ (\ profiler\: :ref:`String<class_String>`, enable\: :ref:`bool<class_bool>`, data\: :ref:`Array<class_Array>` = []\ ) |
+-------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**breaked**\ (\ can_debug\: [bool](class_bool.md)\ ) `🔗`

Emitted when the attached remote instance enters a break state. If `can_debug` is `true`, the remote instance will enter the debug loop.


----



**continued**\ (\ ) `🔗`

Emitted when the attached remote instance exits a break state.


----



**started**\ (\ ) `🔗`

Emitted when a remote instance is attached to this session (i.e. the session becomes active).


----



**stopped**\ (\ ) `🔗`

Emitted when a remote instance is detached from this session (i.e. the session becomes inactive).


----



## Method Descriptions




|void| **add_session_tab**\ (\ control\: [Control](class_control.md)\ ) `🔗`

Adds the given `control` to the debug session UI in the debugger bottom panel. The `control`'s node name will be used as the tab title.


----




Returns `true` if the debug session is currently attached to a remote instance.


----




Returns `true` if the attached remote instance is currently in the debug loop.


----




Returns `true` if the attached remote instance can be debugged.


----



|void| **remove_session_tab**\ (\ control\: [Control](class_control.md)\ ) `🔗`

Removes the given `control` from the debug session UI in the debugger bottom panel.


----



|void| **send_message**\ (\ message\: [String](class_string.md), data\: [Array](class_array.md) = []\ ) `🔗`

Sends the given `message` to the attached remote instance, optionally passing additionally `data`. See [EngineDebugger](class_enginedebugger.md) for how to retrieve those messages.


----



|void| **set_breakpoint**\ (\ path\: [String](class_string.md), line\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

Enables or disables a specific breakpoint based on `enabled`, updating the Editor Breakpoint Panel accordingly.


----



|void| **toggle_profiler**\ (\ profiler\: [String](class_string.md), enable\: [bool](class_bool.md), data\: [Array](class_array.md) = []\ ) `🔗`

Toggle the given `profiler` on the attached remote instance, optionally passing additionally `data`. See [EngineProfiler](https://docs.godotengine.org/en/4.7/classes/class_engineprofiler.html) for more details.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [EditorDebuggerPlugin](class_editordebuggerplugin.md) · [Control](class_control.md) · [bool](class_bool.md) · [String](class_string.md) · [Array](class_array.md) · [int](class_int.md) · [EngineDebugger](class_enginedebugger.md)
