---
title: "Godot 4.7 - GDExtensionManager"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gdextensionmanager.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gdextensionmanager.rst) · [Unmodified local source](../../Source%20Files/classes/class_gdextensionmanager.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GDExtensionManager


**Inherits:** [Object](class_object.md)

Provides access to GDExtension functionality.



## Description


The GDExtensionManager loads, initializes, and keeps track of all available [GDExtension](class_gdextension.md) libraries in the project.

**Note:** Do not worry about GDExtension unless you know what you are doing.



## Tutorials


- [GDExtension overview](https://docs.godotengine.org/en/4.7/engine_details/engine_api/gdextension/what_is_gdextension.html)

- [GDExtension example in C++](../tutorials/scripting/cpp/gdextension_cpp_example.md)



## Methods




```text
+-------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GDExtension<class_GDExtension>`                 | :ref:`get_extension<class_GDExtensionManager_method_get_extension>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                         |
+-------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`     | :ref:`get_loaded_extensions<class_GDExtensionManager_method_get_loaded_extensions>`\ (\ ) |const|                                                                                                     |
+-------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`is_extension_loaded<class_GDExtensionManager_method_is_extension_loaded>`\ (\ path\: :ref:`String<class_String>`\ ) |const|                                                                     |
+-------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`LoadStatus<enum_GDExtensionManager_LoadStatus>` | :ref:`load_extension<class_GDExtensionManager_method_load_extension>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                       |
+-------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`LoadStatus<enum_GDExtensionManager_LoadStatus>` | :ref:`load_extension_from_function<class_GDExtensionManager_method_load_extension_from_function>`\ (\ path\: :ref:`String<class_String>`, init_func\: ``const GDExtensionInitializationFunction*``\ ) |
+-------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`LoadStatus<enum_GDExtensionManager_LoadStatus>` | :ref:`reload_extension<class_GDExtensionManager_method_reload_extension>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                   |
+-------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`LoadStatus<enum_GDExtensionManager_LoadStatus>` | :ref:`unload_extension<class_GDExtensionManager_method_unload_extension>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                   |
+-------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**extension_loaded**\ (\ extension\: [GDExtension](class_gdextension.md)\ ) `🔗`

Emitted after the editor has finished loading a new extension.

**Note:** This signal is only emitted in editor builds.


----



**extension_unloading**\ (\ extension\: [GDExtension](class_gdextension.md)\ ) `🔗`

Emitted before the editor starts unloading an extension.

**Note:** This signal is only emitted in editor builds.


----



**extensions_reloaded**\ (\ ) `🔗`

Emitted after the editor has finished reloading one or more extensions.


----



## Enumerations




enum **LoadStatus**: `🔗`




The extension has loaded successfully.




The extension has failed to load, possibly because it does not exist or has missing dependencies.




The extension has already been loaded.




The extension has not been loaded.




The extension requires the application to restart to fully load.


----



## Method Descriptions





Returns the [GDExtension](class_gdextension.md) at the given file `path`, or `null` if it has not been loaded or does not exist.


----




Returns the file paths of all currently loaded extensions.


----




Returns `true` if the extension at the given file `path` has already been loaded successfully. See also `get_loaded_extensions()`.


----




Loads an extension by absolute file path. The `path` needs to point to a valid [GDExtension](class_gdextension.md). Returns `LOAD_STATUS_OK` if successful.


----




Loads the extension already in address space via the given path and initialization function. The `path` needs to be unique and start with `"libgodot://"`. Returns `LOAD_STATUS_OK` if successful.


----




Reloads the extension at the given file path. The `path` needs to point to a valid [GDExtension](class_gdextension.md), otherwise this method may return either `LOAD_STATUS_NOT_LOADED` or `LOAD_STATUS_FAILED`.

**Note:** You can only reload extensions in the editor. In release builds, this method always fails and returns `LOAD_STATUS_FAILED`.


----




Unloads an extension by file path. The `path` needs to point to an already loaded [GDExtension](class_gdextension.md), otherwise this method returns `LOAD_STATUS_NOT_LOADED`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [GDExtension](class_gdextension.md) · [String](class_string.md) · [PackedStringArray](class_packedstringarray.md) · [bool](class_bool.md) · [Getting started](../tutorials/scripting/cpp/gdextension_cpp_example.md)
