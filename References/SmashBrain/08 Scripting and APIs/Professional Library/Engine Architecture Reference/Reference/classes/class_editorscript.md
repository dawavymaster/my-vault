---
title: "Godot 4.7 - EditorScript"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorscript.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorscript.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorscript.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorScript


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Base script that can be used to add extension functions to the editor.



## Description


Scripts extending this class and implementing its `_run()` method can be executed from the Script Editor's **File > Run** menu option (or by pressing `Ctrl + Shift + X`) while the editor is running. This is useful for adding custom in-editor functionality to Godot. For more complex additions, consider using [EditorPlugin](class_editorplugin.md)\ s instead.

If a script extending this class also has a global class name, it will be included in the editor's command palette.

**Note:** Extending scripts need to have `tool` mode enabled.

**Example:** Running the following script prints "Hello from the Godot Editor!":




```gdscript
@tool
extends EditorScript

func _run():
    print("Hello from the Godot Editor!")
```


```csharp
using Godot;

[Tool]
public partial class HelloEditor : EditorScript
{
    public override void _Run()
    {
        GD.Print("Hello from the Godot Editor!");
    }
}
```

**Note:** EditorScript is [RefCounted](class_refcounted.md), meaning it is destroyed when nothing references it. This can cause errors during asynchronous operations if there are no references to the script.



## Methods




```text
+-----------------------------------------------+-----------------------------------------------------------------------------------------------------+
| |void|                                        | :ref:`_run<class_EditorScript_private_method__run>`\ (\ ) |virtual| |required|                      |
+-----------------------------------------------+-----------------------------------------------------------------------------------------------------+
| |void|                                        | :ref:`add_root_node<class_EditorScript_method_add_root_node>`\ (\ node\: :ref:`Node<class_Node>`\ ) |
+-----------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`EditorInterface<class_EditorInterface>` | :ref:`get_editor_interface<class_EditorScript_method_get_editor_interface>`\ (\ ) |const|           |
+-----------------------------------------------+-----------------------------------------------------------------------------------------------------+
| :ref:`Node<class_Node>`                       | :ref:`get_scene<class_EditorScript_method_get_scene>`\ (\ ) |const|                                 |
+-----------------------------------------------+-----------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **_run**\ (\ ) |virtual| |required| `🔗`

This method is executed by the Editor when **File > Run** is used.


----



|void| **add_root_node**\ (\ node\: [Node](class_node.md)\ ) `🔗`

**Deprecated:** Use [EditorInterface.add_root_node()](class_editorinterface.md) instead.

Makes `node` root of the currently opened scene. Only works if the scene is empty. If the `node` is a scene instance, an inheriting scene will be created.


----




**Deprecated:** [EditorInterface](class_editorinterface.md) is a global singleton and can be accessed directly by its name.

Returns the [EditorInterface](class_editorinterface.md) singleton instance.


----




**Deprecated:** Use [EditorInterface.get_edited_scene_root()](class_editorinterface.md) instead.

Returns the edited (current) scene's root [Node](class_node.md). Equivalent of [EditorInterface.get_edited_scene_root()](class_editorinterface.md).

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [EditorPlugin](class_editorplugin.md) · [Node](class_node.md) · [EditorInterface](class_editorinterface.md)
