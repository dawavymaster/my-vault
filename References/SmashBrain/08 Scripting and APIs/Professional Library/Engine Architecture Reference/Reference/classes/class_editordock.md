---
title: "Godot 4.7 - EditorDock"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editordock.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editordock.rst) · [Unmodified local source](../../Source%20Files/classes/class_editordock.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorDock


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [MarginContainer](class_margincontainer.md) **<** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [FileSystemDock](class_filesystemdock.md)

Dockable container for the editor.



## Description


EditorDock is a [Container](class_container.md) node that can be docked in one of the editor's dock slots. Docks are added by plugins to provide space for controls related to an [EditorPlugin](class_editorplugin.md). The editor comes with a few built-in docks, such as the Scene dock, FileSystem dock, etc.

You can add a dock by using [EditorPlugin.add_dock()](class_editorplugin.md). The dock can be customized by changing its properties.


```text
@tool
extends EditorPlugin

# Dock reference.
var dock

# Plugin initialization.
func _enter_tree():
    dock = EditorDock.new()
    dock.title = "My Dock"
    dock.dock_icon = preload("./dock_icon.png")
    dock.default_slot = EditorDock.DOCK_SLOT_RIGHT_UL
    var dock_content = preload("./dock_content.tscn").instantiate()
    dock.add_child(dock_content)
    add_dock(dock)

# Plugin clean-up.
func _exit_tree():
    remove_dock(dock)
    dock.queue_free()
    dock = null
```



## Tutorials


- [Making plugins](../tutorials/plugins/editor/making_plugins.md)



## Properties




```text
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                     | accessibility_region                                                  | ``true`` (overrides :ref:`Container<class_Container_property_accessibility_region>`) |
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
| |bitfield|\[:ref:`DockLayout<enum_EditorDock_DockLayout>`\] | :ref:`available_layouts<class_EditorDock_property_available_layouts>` | ``5``                                                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`closable<class_EditorDock_property_closable>`                   | ``false``                                                                            |
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
| :ref:`DockSlot<enum_EditorDock_DockSlot>`                   | :ref:`default_slot<class_EditorDock_property_default_slot>`           | ``-1``                                                                               |
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                           | :ref:`dock_icon<class_EditorDock_property_dock_icon>`                 |                                                                                      |
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
| :ref:`Shortcut<class_Shortcut>`                             | :ref:`dock_shortcut<class_EditorDock_property_dock_shortcut>`         |                                                                                      |
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`force_show_icon<class_EditorDock_property_force_show_icon>`     | ``false``                                                                            |
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`global<class_EditorDock_property_global>`                       | ``true``                                                                             |
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                         | :ref:`icon_name<class_EditorDock_property_icon_name>`                 | ``&""``                                                                              |
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                 | :ref:`layout_key<class_EditorDock_property_layout_key>`               | ``""``                                                                               |
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                 | :ref:`title<class_EditorDock_property_title>`                         | ``""``                                                                               |
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`                                   | :ref:`title_color<class_EditorDock_property_title_color>`             | ``Color(0, 0, 0, 0)``                                                                |
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`transient<class_EditorDock_property_transient>`                 | ``false``                                                                            |
+-------------------------------------------------------------+-----------------------------------------------------------------------+--------------------------------------------------------------------------------------+
```




## Methods




```text
+--------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`_load_layout_from_config<class_EditorDock_private_method__load_layout_from_config>`\ (\ config\: :ref:`ConfigFile<class_ConfigFile>`, section\: :ref:`String<class_String>`\ ) |virtual|     |
+--------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`_save_layout_to_config<class_EditorDock_private_method__save_layout_to_config>`\ (\ config\: :ref:`ConfigFile<class_ConfigFile>`, section\: :ref:`String<class_String>`\ ) |virtual| |const| |
+--------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`_update_layout<class_EditorDock_private_method__update_layout>`\ (\ layout\: :ref:`int<class_int>`\ ) |virtual|                                                                              |
+--------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`close<class_EditorDock_method_close>`\ (\ )                                                                                                                                                  |
+--------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`make_visible<class_EditorDock_method_make_visible>`\ (\ )                                                                                                                                    |
+--------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`open<class_EditorDock_method_open>`\ (\ )                                                                                                                                                    |
+--------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**closed**\ (\ ) `🔗`

Emitted when the dock is closed with the Close button in the context popup, before it's removed from its parent. See `closable`.


----



**opened**\ (\ ) `🔗`

Emitted when the dock is opened via the Editor > Editor Docks menu, before it's made visible.


----



## Enumerations




flags **DockLayout**: `🔗`




Allows placing the dock in the vertical dock slots on either side of the editor.




Allows placing the dock in the horizontal dock slots at the bottom.




Allows making the dock floating (opened as a separate window).




Allows placing the dock in all available slots.


----



enum **DockSlot**: `🔗`




The dock is closed.




Dock slot, left side, upper-left (empty in default layout).




Dock slot, left side, bottom-left (empty in default layout).




Dock slot, left side, upper-right (in default layout includes Scene and Import docks).




Dock slot, left side, bottom-right (in default layout includes FileSystem and History docks).




Dock slot, right side, upper-left (in default layout includes Inspector, Signal, and Group docks).




Dock slot, right side, bottom-left (empty in default layout).




Dock slot, right side, upper-right (empty in default layout).




Dock slot, right side, bottom-right (empty in default layout).




Bottom panel.




Dock slot at the bottom, below bottom panel, on the left side.




Dock slot at the bottom, below bottom panel, on the right side.




Represents the size of the `DockSlot` enum.


----



## Property Descriptions




|bitfield|\[`DockLayout`\] **available_layouts** = `5` `🔗`


- |void| **set_available_layouts**\ (\ value\: |bitfield|\[`DockLayout`\]\ )
- |bitfield|\[`DockLayout`\] **get_available_layouts**\ (\ )

The available layouts for this dock, as a bitmask. By default, the dock allows vertical and floating layouts.


----





- |void| **set_closable**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_closable**\ (\ )

If `true`, the dock can be closed with the Close button in the context popup. Docks with `global` enabled are always closable.


----





- |void| **set_default_slot**\ (\ value\: `DockSlot`\ )
- `DockSlot` **get_default_slot**\ (\ )

The default dock slot used when adding the dock with [EditorPlugin.add_dock()](class_editorplugin.md).

After the dock is added, it can be moved to a different slot and the editor will automatically remember its position between sessions. If you remove and re-add the dock, it will be reset to default.


----





- |void| **set_dock_icon**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_dock_icon**\ (\ )

The icon for the dock, as a texture. If specified, it will override `icon_name`.


----





- |void| **set_dock_shortcut**\ (\ value\: [Shortcut](class_shortcut.md)\ )
- [Shortcut](class_shortcut.md) **get_dock_shortcut**\ (\ )

The shortcut used to open the dock.


----





- |void| **set_force_show_icon**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_force_show_icon**\ (\ )

If `true`, the dock will always display an icon, regardless of [EditorSettings.interface/editor/docks/dock_tab_style](class_editorsettings.md) or [EditorSettings.interface/editor/docks/bottom_dock_tab_style](class_editorsettings.md).


----





- |void| **set_global**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_global**\ (\ )

If `true`, the dock appears in the **Editor > Editor Docks** menu and can be closed. Non-global docks can still be closed using `close()` or when `closable` is `true`.


----





- |void| **set_icon_name**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_icon_name**\ (\ )

The icon for the dock, as a name from the `EditorIcons` theme type in the editor theme. You can find the list of available icons [here](https://godot-editor-icons.github.io/).


----





- |void| **set_layout_key**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_layout_key**\ (\ )

The key representing this dock in the editor's layout file. If empty, the dock's displayed name will be used instead.


----





- |void| **set_title**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_title**\ (\ )

The title of the dock's tab. If empty, the dock's [Node.name](class_node.md) will be used. If the name is auto-generated (contains `@`), the first child's name will be used instead.


----





- |void| **set_title_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_title_color**\ (\ )

The color of the dock tab's title. If its alpha is `0.0`, the default font color will be used.


----





- |void| **set_transient**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_transient**\ (\ )

If `true`, the dock is not automatically opened or closed when loading an editor layout, only moved. It also can't be opened using a shortcut. This is meant for docks that are opened and closed in specific cases, such as when selecting a [TileMap](class_tilemap.md) or [AnimationTree](class_animationtree.md) node.


----



## Method Descriptions




|void| **_load_layout_from_config**\ (\ config\: [ConfigFile](class_configfile.md), section\: [String](class_string.md)\ ) |virtual| `🔗`

Implement this method to handle loading this dock's layout. It's equivalent to [EditorPlugin._set_window_layout()](class_editorplugin.md). `section` is a unique section based on `layout_key`.


----



|void| **_save_layout_to_config**\ (\ config\: [ConfigFile](class_configfile.md), section\: [String](class_string.md)\ ) |virtual| |const| `🔗`

Implement this method to handle saving this dock's layout. It's equivalent to [EditorPlugin._get_window_layout()](class_editorplugin.md). `section` is a unique section based on `layout_key`.


----



|void| **_update_layout**\ (\ layout\: [int](class_int.md)\ ) |virtual| `🔗`

Implement this method to handle the layout switching for this dock. `layout` is one of the `DockLayout` constants.


```text
func _update_layout(layout):
    box_container.vertical = (layout == DOCK_LAYOUT_VERTICAL)
```


----



|void| **close**\ (\ ) `🔗`

Closes the dock, making its tab hidden.


----



|void| **make_visible**\ (\ ) `🔗`

Focuses the dock's tab (or window if it's floating). If the dock was closed, it will be opened. If it's a bottom dock, makes the bottom panel visible.


----



|void| **open**\ (\ ) `🔗`

Opens the dock. It will appear in the last used dock slot. If the dock has no default slot, it will be opened floating.

**Note:** This does not focus the dock. If you want to open and focus the dock, use `make_visible()`.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [MarginContainer](class_margincontainer.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [FileSystemDock](class_filesystemdock.md) · [EditorPlugin](class_editorplugin.md) · [bool](class_bool.md) · [Texture2D](class_texture2d.md) · [Shortcut](class_shortcut.md) · [StringName](class_stringname.md) · [String](class_string.md) · [Color](class_color.md) · [ConfigFile](class_configfile.md) · [int](class_int.md) · [EditorSettings](class_editorsettings.md) · [TileMap](class_tilemap.md) · [AnimationTree](class_animationtree.md) · [Making plugins](../tutorials/plugins/editor/making_plugins.md)
