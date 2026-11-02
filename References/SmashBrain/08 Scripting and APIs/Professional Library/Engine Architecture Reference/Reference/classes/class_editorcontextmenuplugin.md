---
title: "Godot 4.7 - EditorContextMenuPlugin"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorcontextmenuplugin.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorcontextmenuplugin.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorcontextmenuplugin.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorContextMenuPlugin


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Plugin for adding custom context menus in the editor.



## Description


**EditorContextMenuPlugin** allows for the addition of custom options in the editor's context menu.

Currently, context menus are supported for three commonly used areas: the file system, scene tree, and editor script list panel.



## Methods




```text
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`_popup_menu<class_EditorContextMenuPlugin_private_method__popup_menu>`\ (\ paths\: :ref:`PackedStringArray<class_PackedStringArray>`\ ) |virtual|                                                                                                     |
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`add_context_menu_item<class_EditorContextMenuPlugin_method_add_context_menu_item>`\ (\ name\: :ref:`String<class_String>`, callback\: :ref:`Callable<class_Callable>`, icon\: :ref:`Texture2D<class_Texture2D>` = null\ )                             |
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`add_context_menu_item_from_shortcut<class_EditorContextMenuPlugin_method_add_context_menu_item_from_shortcut>`\ (\ name\: :ref:`String<class_String>`, shortcut\: :ref:`Shortcut<class_Shortcut>`, icon\: :ref:`Texture2D<class_Texture2D>` = null\ ) |
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`add_context_submenu_item<class_EditorContextMenuPlugin_method_add_context_submenu_item>`\ (\ name\: :ref:`String<class_String>`, menu\: :ref:`PopupMenu<class_PopupMenu>`, icon\: :ref:`Texture2D<class_Texture2D>` = null\ )                         |
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`add_menu_shortcut<class_EditorContextMenuPlugin_method_add_menu_shortcut>`\ (\ shortcut\: :ref:`Shortcut<class_Shortcut>`, callback\: :ref:`Callable<class_Callable>`\ )                                                                              |
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **ContextMenuSlot**: `🔗`




Context menu of Scene dock. `_popup_menu()` will be called with a list of paths to currently selected nodes, while option callback will receive the list of currently selected nodes.




Context menu of FileSystem dock. `_popup_menu()` and option callback will be called with list of paths of the currently selected files.




Context menu of Script editor's script tabs. `_popup_menu()` will be called with the path to the currently edited script, while option callback will receive reference to that script.




The "Create..." submenu of FileSystem dock's context menu, or the "New" section of the main context menu when empty space is clicked. `_popup_menu()` and option callback will be called with the path of the currently selected folder. When clicking the empty space, the list of paths for popup method will be empty.


```text
func _popup_menu(paths):
    if paths.is_empty():
        add_context_menu_item("New Image File...", create_image)
    else:
        add_context_menu_item("Image File...", create_image)
```




Context menu of Script editor's code editor. `_popup_menu()` will be called with the path to the [CodeEdit](class_codeedit.md) node. You can fetch it using this code:


```text
func _popup_menu(paths):
    var code_edit = Engine.get_main_loop().root.get_node(paths[0]);
```

The option callback will receive reference to that node. You can use [CodeEdit](class_codeedit.md) methods to perform symbol lookups etc.




Context menu of scene tabs. `_popup_menu()` will be called with the path of the clicked scene, or empty [PackedStringArray](class_packedstringarray.md) if the menu was opened on empty space. The option callback will receive the path of the clicked scene, or empty [String](class_string.md) if none was clicked.




Context menu of 2D editor's basic right-click menu. `_popup_menu()` will be called with paths to all [CanvasItem](class_canvasitem.md) nodes under the cursor. You can fetch them using this code:


```text
func _popup_menu(paths):
    var canvas_item = Engine.get_main_loop().root.get_node(paths[0]); # Replace 0 with the desired index.
```

The paths array is empty if there weren't any nodes under cursor. The option callback will receive a typed array of [CanvasItem](class_canvasitem.md) nodes.




Context menu of the inspectors right-click menu. `_popup_menu()` will be called with an array of two items: The first will be the object's ID, the second will be the property name. An object can be retrieved from it's ID via [@GlobalScope.instance_from_id()](class_@globalscope.md) after converting it to an int. The option callback will receive the EditorProperty directly.


----



## Method Descriptions




|void| **_popup_menu**\ (\ paths\: [PackedStringArray](class_packedstringarray.md)\ ) |virtual| `🔗`

Called when creating a context menu, custom options can be added by using the `add_context_menu_item()` or `add_context_menu_item_from_shortcut()` functions. `paths` contains currently selected paths (depending on menu), which can be used to conditionally add options.


----



|void| **add_context_menu_item**\ (\ name\: [String](class_string.md), callback\: [Callable](class_callable.md), icon\: [Texture2D](class_texture2d.md) = null\ ) `🔗`

Add custom option to the context menu of the plugin's specified slot. When the option is activated, `callback` will be called. Callback should take single [Array](class_array.md) argument; array contents depend on context menu slot.


```text
func _popup_menu(paths):
    add_context_menu_item("File Custom options", handle, ICON)
```

If you want to assign shortcut to the menu item, use `add_context_menu_item_from_shortcut()` instead.


----



|void| **add_context_menu_item_from_shortcut**\ (\ name\: [String](class_string.md), shortcut\: [Shortcut](class_shortcut.md), icon\: [Texture2D](class_texture2d.md) = null\ ) `🔗`

Add custom option to the context menu of the plugin's specified slot. The option will have the `shortcut` assigned and reuse its callback. The shortcut has to be registered beforehand with `add_menu_shortcut()`.


```text
func _init():
    add_menu_shortcut(SHORTCUT, handle)

func _popup_menu(paths):
    add_context_menu_item_from_shortcut("File Custom options", SHORTCUT, ICON)
```


----



|void| **add_context_submenu_item**\ (\ name\: [String](class_string.md), menu\: [PopupMenu](class_popupmenu.md), icon\: [Texture2D](class_texture2d.md) = null\ ) `🔗`

Add a submenu to the context menu of the plugin's specified slot. The submenu is not automatically handled, you need to connect to its signals yourself. Also the submenu is freed on every popup, so provide a new [PopupMenu](class_popupmenu.md) every time.


```text
func _popup_menu(paths):
    var popup_menu = PopupMenu.new()
    popup_menu.add_item("Blue")
    popup_menu.add_item("White")
    popup_menu.id_pressed.connect(_on_color_submenu_option)

    add_context_submenu_item("Set Node Color", popup_menu)
```


----



|void| **add_menu_shortcut**\ (\ shortcut\: [Shortcut](class_shortcut.md), callback\: [Callable](class_callable.md)\ ) `🔗`

Registers a shortcut associated with the plugin's context menu. This method should be called once (e.g. in plugin's [Object._init()](class_object.md)). `callback` will be called when user presses the specified `shortcut` while the menu's context is in effect (e.g. FileSystem dock is focused). Callback should take single [Array](class_array.md) argument; array contents depend on context menu slot.


```text
func _init():
    add_menu_shortcut(SHORTCUT, handle)
```

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [PackedStringArray](class_packedstringarray.md) · [String](class_string.md) · [Callable](class_callable.md) · [Texture2D](class_texture2d.md) · [Shortcut](class_shortcut.md) · [PopupMenu](class_popupmenu.md) · [CodeEdit](class_codeedit.md) · [CanvasItem](class_canvasitem.md) · [@GlobalScope](class_@globalscope.md) · [Array](class_array.md)
