---
title: "Godot 4.7 - EditorCommandPalette"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorcommandpalette.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorcommandpalette.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorcommandpalette.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorCommandPalette


**Inherits:** [ConfirmationDialog](https://docs.godotengine.org/en/4.7/classes/class_confirmationdialog.html) **<** [AcceptDialog](class_acceptdialog.md) **<** [Window](class_window.md) **<** [Viewport](class_viewport.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Godot editor's command palette.



## Description


Object that holds all the available Commands and their shortcuts text. These Commands can be accessed through **Editor > Command Palette** menu.

Command key names use slash delimiters to distinguish sections, for example: `"example/command1"` then `example` will be the section name.




```gdscript
var command_palette = EditorInterface.get_command_palette()
# external_command is a function that will be called with the command is executed.
var command_callable = Callable(self, "external_command").bind(arguments)
command_palette.add_command("command", "test/command",command_callable)
```


```csharp
EditorCommandPalette commandPalette = EditorInterface.Singleton.GetCommandPalette();
// ExternalCommand is a function that will be called with the command is executed.
Callable commandCallable = new Callable(this, MethodName.ExternalCommand);
commandPalette.AddCommand("command", "test/command", commandCallable)
```

**Note:** This class shouldn't be instantiated directly. Instead, access the singleton using [EditorInterface.get_command_palette()](class_editorinterface.md).



## Methods




```text
+--------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`add_command<class_EditorCommandPalette_method_add_command>`\ (\ command_name\: :ref:`String<class_String>`, key_name\: :ref:`String<class_String>`, binded_callable\: :ref:`Callable<class_Callable>`, shortcut_text\: :ref:`String<class_String>` = "None"\ ) |
+--------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`remove_command<class_EditorCommandPalette_method_remove_command>`\ (\ key_name\: :ref:`String<class_String>`\ )                                                                                                                                                |
+--------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **add_command**\ (\ command_name\: [String](class_string.md), key_name\: [String](class_string.md), binded_callable\: [Callable](class_callable.md), shortcut_text\: [String](class_string.md) = "None"\ ) `🔗`

Adds a custom command to EditorCommandPalette.

- `command_name`: [String](class_string.md) (Name of the **Command**. This is displayed to the user.)

- `key_name`: [String](class_string.md) (Name of the key for a particular **Command**. This is used to uniquely identify the **Command**.)

- `binded_callable`: [Callable](class_callable.md) (Callable of the **Command**. This will be executed when the **Command** is selected.)

- `shortcut_text`: [String](class_string.md) (Shortcut text of the **Command** if available.)


----



|void| **remove_command**\ (\ key_name\: [String](class_string.md)\ ) `🔗`

Removes the custom command from EditorCommandPalette.

- `key_name`: [String](class_string.md) (Name of the key for a particular **Command**.)

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [AcceptDialog](class_acceptdialog.md) · [Window](class_window.md) · [Viewport](class_viewport.md) · [Node](class_node.md) · [Object](class_object.md) · [EditorInterface](class_editorinterface.md) · [String](class_string.md) · [Callable](class_callable.md)
