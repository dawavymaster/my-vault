---
title: "Godot 4.7 - EditorDebuggerPlugin"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editordebuggerplugin.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editordebuggerplugin.rst) · [Unmodified local source](../../Source%20Files/classes/class_editordebuggerplugin.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorDebuggerPlugin


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A base class to implement debugger plugins.



## Description


**EditorDebuggerPlugin** provides functions related to the editor side of the debugger.

To interact with the debugger, an instance of this class must be added to the editor via [EditorPlugin.add_debugger_plugin()](class_editorplugin.md).

Once added, the `_setup_session()` callback will be called for every [EditorDebuggerSession](class_editordebuggersession.md) available to the plugin, and when new ones are created (the sessions may be inactive during this stage).

You can retrieve the available [EditorDebuggerSession](class_editordebuggersession.md)\ s via `get_sessions()` or get a specific one via `get_session()`.




```gdscript
@tool
extends EditorPlugin

class ExampleEditorDebugger extends EditorDebuggerPlugin:

    func _has_capture(capture):
        # Return true if you wish to handle messages with the prefix "my_plugin:".
        return capture == "my_plugin"

    func _capture(message, data, session_id):
        if message == "my_plugin:ping":
            get_session(session_id).send_message("my_plugin:echo", data)
            return true
        return false

    func _setup_session(session_id):
        # Add a new tab in the debugger session UI containing a label.
        var label = Label.new()
        label.name = "Example plugin" # Will be used as the tab title.
        label.text = "Example plugin"
        var session = get_session(session_id)
        # Listens to the session started and stopped signals.
        session.started.connect(func (): print("Session started"))
        session.stopped.connect(func (): print("Session stopped"))
        session.add_session_tab(label)

var debugger = ExampleEditorDebugger.new()

func _enter_tree():
    add_debugger_plugin(debugger)

func _exit_tree():
    remove_debugger_plugin(debugger)
```

To connect on the running game side, use the [EngineDebugger](class_enginedebugger.md) singleton:




```gdscript
extends Node

func _ready():
    EngineDebugger.register_message_capture("my_plugin", _capture)
    EngineDebugger.send_message("my_plugin:ping", ["test"])

func _capture(message, data):
    # Note that the "my_plugin:" prefix is not used here.
    if message == "echo":
        prints("Echo received:", data)
        return true
    return false
```

**Note:** While the game is running, [@GlobalScope.print()](class_@globalscope.md) and similar functions *called in the editor* do not print anything, the Output Log prints only game messages.



## Methods




```text
+-----------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`_breakpoint_set_in_tree<class_EditorDebuggerPlugin_private_method__breakpoint_set_in_tree>`\ (\ script\: :ref:`Script<class_Script>`, line\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ ) |virtual| |
+-----------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`_breakpoints_cleared_in_tree<class_EditorDebuggerPlugin_private_method__breakpoints_cleared_in_tree>`\ (\ ) |virtual|                                                                                              |
+-----------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                   | :ref:`_capture<class_EditorDebuggerPlugin_private_method__capture>`\ (\ message\: :ref:`String<class_String>`, data\: :ref:`Array<class_Array>`, session_id\: :ref:`int<class_int>`\ ) |virtual|                         |
+-----------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`_goto_script_line<class_EditorDebuggerPlugin_private_method__goto_script_line>`\ (\ script\: :ref:`Script<class_Script>`, line\: :ref:`int<class_int>`\ ) |virtual|                                                |
+-----------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                   | :ref:`_has_capture<class_EditorDebuggerPlugin_private_method__has_capture>`\ (\ capture\: :ref:`String<class_String>`\ ) |virtual| |const|                                                                               |
+-----------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`_setup_session<class_EditorDebuggerPlugin_private_method__setup_session>`\ (\ session_id\: :ref:`int<class_int>`\ ) |virtual|                                                                                      |
+-----------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`EditorDebuggerSession<class_EditorDebuggerSession>` | :ref:`get_session<class_EditorDebuggerPlugin_method_get_session>`\ (\ id\: :ref:`int<class_int>`\ )                                                                                                                      |
+-----------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                                 | :ref:`get_sessions<class_EditorDebuggerPlugin_method_get_sessions>`\ (\ )                                                                                                                                                |
+-----------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **_breakpoint_set_in_tree**\ (\ script\: [Script](class_script.md), line\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) |virtual| `🔗`

Override this method to be notified when a breakpoint is set in the editor.


----



|void| **_breakpoints_cleared_in_tree**\ (\ ) |virtual| `🔗`

Override this method to be notified when all breakpoints are cleared in the editor.


----




Override this method to process incoming messages. The `session_id` is the ID of the [EditorDebuggerSession](class_editordebuggersession.md) that received the `message`. Use `get_session()` to retrieve the session. This method should return `true` if the message is recognized.


----



|void| **_goto_script_line**\ (\ script\: [Script](class_script.md), line\: [int](class_int.md)\ ) |virtual| `🔗`

Override this method to be notified when a breakpoint line has been clicked in the debugger breakpoint panel.


----




Override this method to enable receiving messages from the debugger. If `capture` is "my_message" then messages starting with "my_message:" will be passed to the `_capture()` method.


----



|void| **_setup_session**\ (\ session_id\: [int](class_int.md)\ ) |virtual| `🔗`

Override this method to be notified whenever a new [EditorDebuggerSession](class_editordebuggersession.md) is created. Note that the session may be inactive during this stage.


----




Returns the [EditorDebuggerSession](class_editordebuggersession.md) with the given `id`.


----




Returns an array of [EditorDebuggerSession](class_editordebuggersession.md) currently available to this debugger plugin.

**Note:** Sessions in the array may be inactive, check their state via [EditorDebuggerSession.is_active()](class_editordebuggersession.md).

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [EditorPlugin](class_editorplugin.md) · [EditorDebuggerSession](class_editordebuggersession.md) · [EngineDebugger](class_enginedebugger.md) · [@GlobalScope](class_@globalscope.md) · [Script](class_script.md) · [int](class_int.md) · [bool](class_bool.md) · [String](class_string.md) · [Array](class_array.md)
