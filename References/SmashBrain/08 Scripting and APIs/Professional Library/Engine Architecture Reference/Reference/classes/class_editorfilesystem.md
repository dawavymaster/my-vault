---
title: "Godot 4.7 - EditorFileSystem"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorfilesystem.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorfilesystem.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorfilesystem.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorFileSystem


**Inherits:** [Node](class_node.md) **<** [Object](class_object.md)

Resource filesystem, as the editor sees it.



## Description


This object holds information of all resources in the filesystem, their types, etc.

**Note:** This class shouldn't be instantiated directly. Instead, access the singleton using [EditorInterface.get_resource_filesystem()](class_editorinterface.md).



## Methods




```text
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                       | :ref:`get_file_type<class_EditorFileSystem_method_get_file_type>`\ (\ path\: :ref:`String<class_String>`\ ) |const|                  |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`EditorFileSystemDirectory<class_EditorFileSystemDirectory>` | :ref:`get_filesystem<class_EditorFileSystem_method_get_filesystem>`\ (\ )                                                            |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`EditorFileSystemDirectory<class_EditorFileSystemDirectory>` | :ref:`get_filesystem_path<class_EditorFileSystem_method_get_filesystem_path>`\ (\ path\: :ref:`String<class_String>`\ )              |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                         | :ref:`get_scanning_progress<class_EditorFileSystem_method_get_scanning_progress>`\ (\ ) |const|                                      |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                           | :ref:`is_importing<class_EditorFileSystem_method_is_importing>`\ (\ ) |const|                                                        |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                           | :ref:`is_scanning<class_EditorFileSystem_method_is_scanning>`\ (\ ) |const|                                                          |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`reimport_files<class_EditorFileSystem_method_reimport_files>`\ (\ files\: :ref:`PackedStringArray<class_PackedStringArray>`\ ) |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`scan<class_EditorFileSystem_method_scan>`\ (\ )                                                                                |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`scan_sources<class_EditorFileSystem_method_scan_sources>`\ (\ )                                                                |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`update_file<class_EditorFileSystem_method_update_file>`\ (\ path\: :ref:`String<class_String>`\ )                              |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**filesystem_changed**\ (\ ) `🔗`

Emitted if the filesystem changed.


----



**resources_reimported**\ (\ resources\: [PackedStringArray](class_packedstringarray.md)\ ) `🔗`

Emitted if a resource is reimported.


----



**resources_reimporting**\ (\ resources\: [PackedStringArray](class_packedstringarray.md)\ ) `🔗`

Emitted before a resource is reimported.


----



**resources_reload**\ (\ resources\: [PackedStringArray](class_packedstringarray.md)\ ) `🔗`

Emitted if at least one resource is reloaded when the filesystem is scanned.


----



**script_classes_updated**\ (\ ) `🔗`

Emitted when the list of global script classes gets updated.


----



**sources_changed**\ (\ exist\: [bool](class_bool.md)\ ) `🔗`

Emitted if the source of any imported file changed.


----



## Method Descriptions





Returns the resource type of the file, given the full path. This returns a string such as `"Resource"` or `"GDScript"`, *not* a file extension such as `".gd"`.


----




Gets the root directory object.


----




Returns a view into the filesystem at `path`.


----




Returns the scan progress for 0 to 1 if the FS is being scanned.


----




Returns `true` if resources are currently being imported.


----




Returns `true` if the filesystem is being scanned.


----



|void| **reimport_files**\ (\ files\: [PackedStringArray](class_packedstringarray.md)\ ) `🔗`

Reimports a set of files. Call this if these files or their `.import` files were directly edited by script or an external program.

If the file type changed or the file was newly created, use `update_file()` or `scan()`.

**Note:** This function blocks until the import is finished. However, the main loop iteration, including timers and [Node._process()](class_node.md), will occur during the import process due to progress bar updates. Avoid calls to `reimport_files()` or `scan()` while an import is in progress.


----



|void| **scan**\ (\ ) `🔗`

Scan the filesystem for changes.


----



|void| **scan_sources**\ (\ ) `🔗`

Check if the source of any imported resource changed.


----



|void| **update_file**\ (\ path\: [String](class_string.md)\ ) `🔗`

Add a file in an existing directory, or schedule file information to be updated on editor restart. Can be used to update text files saved by an external program.

This will not import the file. To reimport, call `reimport_files()` or `scan()` methods.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [Node](class_node.md) · [Object](class_object.md) · [EditorInterface](class_editorinterface.md) · [String](class_string.md) · [EditorFileSystemDirectory](class_editorfilesystemdirectory.md) · [float](class_float.md) · [bool](class_bool.md) · [PackedStringArray](class_packedstringarray.md)
