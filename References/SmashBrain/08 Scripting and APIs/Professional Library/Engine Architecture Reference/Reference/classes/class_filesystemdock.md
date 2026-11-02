---
title: "Godot 4.7 - FileSystemDock"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_filesystemdock.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_filesystemdock.rst) · [Unmodified local source](../../Source%20Files/classes/class_filesystemdock.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# FileSystemDock


**Inherits:** [EditorDock](class_editordock.md) **<** [MarginContainer](class_margincontainer.md) **<** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Godot editor's dock for managing files in the project.



## Description


This class is available only in [EditorPlugin](class_editorplugin.md)\ s and can't be instantiated. You can access it using [EditorInterface.get_file_system_dock()](class_editorinterface.md).

While **FileSystemDock** doesn't expose any methods for file manipulation, it can listen for various file-related signals.



## Methods




```text
+--------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`add_resource_tooltip_plugin<class_FileSystemDock_method_add_resource_tooltip_plugin>`\ (\ plugin\: :ref:`EditorResourceTooltipPlugin<class_EditorResourceTooltipPlugin>`\ )       |
+--------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`navigate_to_path<class_FileSystemDock_method_navigate_to_path>`\ (\ path\: :ref:`String<class_String>`\ )                                                                         |
+--------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`remove_resource_tooltip_plugin<class_FileSystemDock_method_remove_resource_tooltip_plugin>`\ (\ plugin\: :ref:`EditorResourceTooltipPlugin<class_EditorResourceTooltipPlugin>`\ ) |
+--------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**display_mode_changed**\ (\ ) `🔗`

Emitted when the user switches file display mode or split mode.


----



**file_removed**\ (\ file\: [String](class_string.md)\ ) `🔗`

Emitted when the given `file` was removed.


----



**files_moved**\ (\ old_file\: [String](class_string.md), new_file\: [String](class_string.md)\ ) `🔗`

Emitted when a file is moved from `old_file` path to `new_file` path.


----



**folder_color_changed**\ (\ ) `🔗`

Emitted when folders change color.


----



**folder_moved**\ (\ old_folder\: [String](class_string.md), new_folder\: [String](class_string.md)\ ) `🔗`

Emitted when a folder is moved from `old_folder` path to `new_folder` path.


----



**folder_removed**\ (\ folder\: [String](class_string.md)\ ) `🔗`

Emitted when the given `folder` was removed.


----



**inherit**\ (\ file\: [String](class_string.md)\ ) `🔗`

Emitted when a new scene is created that inherits the scene at `file` path.


----



**instantiate**\ (\ files\: [PackedStringArray](class_packedstringarray.md)\ ) `🔗`

Emitted when the given scenes are being instantiated in the editor.


----



**resource_removed**\ (\ resource\: [Resource](class_resource.md)\ ) `🔗`

Emitted when an external `resource` had its file removed.


----



**selection_changed**\ (\ ) `🔗`

Emitted when the selection changes. Use [EditorInterface.get_selected_paths()](class_editorinterface.md) in the connected method to get the selected paths.


----



## Method Descriptions




|void| **add_resource_tooltip_plugin**\ (\ plugin\: [EditorResourceTooltipPlugin](class_editorresourcetooltipplugin.md)\ ) `🔗`

Registers a new [EditorResourceTooltipPlugin](class_editorresourcetooltipplugin.md).


----



|void| **navigate_to_path**\ (\ path\: [String](class_string.md)\ ) `🔗`

Sets the given `path` as currently selected, ensuring that the selected file/directory is visible.


----



|void| **remove_resource_tooltip_plugin**\ (\ plugin\: [EditorResourceTooltipPlugin](class_editorresourcetooltipplugin.md)\ ) `🔗`

Removes an [EditorResourceTooltipPlugin](class_editorresourcetooltipplugin.md). Fails if the plugin wasn't previously added.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [EditorDock](class_editordock.md) · [MarginContainer](class_margincontainer.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [EditorPlugin](class_editorplugin.md) · [EditorInterface](class_editorinterface.md) · [EditorResourceTooltipPlugin](class_editorresourcetooltipplugin.md) · [String](class_string.md) · [PackedStringArray](class_packedstringarray.md) · [Resource](class_resource.md)
