---
title: "Godot 4.7 - ScriptEditorBase"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_scripteditorbase.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_scripteditorbase.rst) · [Unmodified local source](../../Source%20Files/classes/class_scripteditorbase.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ScriptEditorBase


**Inherits:** [VBoxContainer](https://docs.godotengine.org/en/4.7/classes/class_vboxcontainer.html) **<** [BoxContainer](class_boxcontainer.md) **<** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Base editor for editing scripts in the [ScriptEditor](class_scripteditor.md).



## Description


Base editor for editing scripts in the [ScriptEditor](class_scripteditor.md). This does not include documentation items.



## Methods




```text
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`add_syntax_highlighter<class_ScriptEditorBase_method_add_syntax_highlighter>`\ (\ highlighter\: :ref:`EditorSyntaxHighlighter<class_EditorSyntaxHighlighter>`\ ) |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Control<class_Control>` | :ref:`get_base_editor<class_ScriptEditorBase_method_get_base_editor>`\ (\ ) |const|                                                                                    |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**edited_script_changed**\ (\ ) `🔗`

Emitted after script validation.


----



**go_to_help**\ (\ what\: [String](class_string.md)\ ) `🔗`

Emitted when the user requests a specific documentation page.


----



**go_to_method**\ (\ script\: [Object](class_object.md), method\: [String](class_string.md)\ ) `🔗`

Emitted when the user requests to view a specific method of a script, similar to `request_open_script_at_line`.


----



**name_changed**\ (\ ) `🔗`

Emitted after script validation or when the edited resource has changed.


----



**replace_in_files_requested**\ (\ text\: [String](class_string.md)\ ) `🔗`

Emitted when the user request to find and replace text in the file system.


----



**request_help**\ (\ topic\: [String](class_string.md)\ ) `🔗`

Emitted when the user requests contextual help.


----



**request_open_script_at_line**\ (\ script\: [Object](class_object.md), line\: [int](class_int.md)\ ) `🔗`

Emitted when the user requests to view a specific line of a script, similar to `go_to_method`.


----



**request_save_history**\ (\ ) `🔗`

Emitted when the user contextual goto and the item is in the same script.


----



**request_save_previous_state**\ (\ state\: [Dictionary](class_dictionary.md)\ ) `🔗`

Emitted when the user changes current script or moves caret by 10 or more columns within the same script.


----



**search_in_files_requested**\ (\ text\: [String](class_string.md)\ ) `🔗`

Emitted when the user request to search text in the file system.


----



## Method Descriptions




|void| **add_syntax_highlighter**\ (\ highlighter\: [EditorSyntaxHighlighter](https://docs.godotengine.org/en/4.7/classes/class_editorsyntaxhighlighter.html)\ ) `🔗`

Adds an [EditorSyntaxHighlighter](https://docs.godotengine.org/en/4.7/classes/class_editorsyntaxhighlighter.html) to the open script.


----




Returns the underlying [Control](class_control.md) used for editing scripts. For text scripts, this is a [CodeEdit](class_codeedit.md).

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [BoxContainer](class_boxcontainer.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [ScriptEditor](class_scripteditor.md) · [String](class_string.md) · [int](class_int.md) · [Dictionary](class_dictionary.md) · [CodeEdit](class_codeedit.md)
