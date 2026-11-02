---
title: "Godot 4.7 - ResourceLoader"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_resourceloader.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_resourceloader.rst) · [Unmodified local source](../../Source%20Files/classes/class_resourceloader.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ResourceLoader


**Inherits:** [Object](class_object.md)

A singleton for loading resource files.



## Description


A singleton used to load resource files from the filesystem.

It uses the many [ResourceFormatLoader](class_resourceformatloader.md) classes registered in the engine (either built-in or from a plugin) to load files into memory and convert them to a format that can be used by the engine.

**Note:** You have to import the files into the engine first to load them using `load()`. If you want to load [Image](class_image.md)\ s at run-time, you may use [Image.load()](class_image.md). If you want to import audio files, you can use the snippet described in [AudioStreamMP3.data](class_audiostreammp3.md).

**Note:** Non-resource files such as plain text files cannot be read using **ResourceLoader**. Use [FileAccess](class_fileaccess.md) for those files instead, and be aware that non-resource files are not exported by default (see notes in the [FileAccess](class_fileaccess.md) class description for instructions on exporting them).



## Tutorials


- [Threaded Loading Demo](https://godotengine.org/asset-library/asset/2778)

- [Operating System Testing Demo](https://godotengine.org/asset-library/asset/2789)



## Methods




```text
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`add_resource_format_loader<class_ResourceLoader_method_add_resource_format_loader>`\ (\ format_loader\: :ref:`ResourceFormatLoader<class_ResourceFormatLoader>`, at_front\: :ref:`bool<class_bool>` = false\ )                                                                         |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                       | :ref:`exists<class_ResourceLoader_method_exists>`\ (\ path\: :ref:`String<class_String>`, type_hint\: :ref:`String<class_String>` = ""\ )                                                                                                                                                    |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Resource<class_Resource>`                               | :ref:`get_cached_ref<class_ResourceLoader_method_get_cached_ref>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                                                                  |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`             | :ref:`get_dependencies<class_ResourceLoader_method_get_dependencies>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                                                              |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`             | :ref:`get_recognized_extensions_for_type<class_ResourceLoader_method_get_recognized_extensions_for_type>`\ (\ type\: :ref:`String<class_String>`\ )                                                                                                                                          |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                         | :ref:`get_resource_uid<class_ResourceLoader_method_get_resource_uid>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                                                              |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                       | :ref:`has_cached<class_ResourceLoader_method_has_cached>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                                                                          |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`             | :ref:`list_directory<class_ResourceLoader_method_list_directory>`\ (\ directory_path\: :ref:`String<class_String>`\ )                                                                                                                                                                        |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Resource<class_Resource>`                               | :ref:`load<class_ResourceLoader_method_load>`\ (\ path\: :ref:`String<class_String>`, type_hint\: :ref:`String<class_String>` = "", cache_mode\: :ref:`CacheMode<enum_ResourceLoader_CacheMode>` = 1\ )                                                                                      |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Resource<class_Resource>`                               | :ref:`load_threaded_get<class_ResourceLoader_method_load_threaded_get>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                                                            |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`ThreadLoadStatus<enum_ResourceLoader_ThreadLoadStatus>` | :ref:`load_threaded_get_status<class_ResourceLoader_method_load_threaded_get_status>`\ (\ path\: :ref:`String<class_String>`, progress\: :ref:`Array<class_Array>` = []\ )                                                                                                                   |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                         | :ref:`load_threaded_request<class_ResourceLoader_method_load_threaded_request>`\ (\ path\: :ref:`String<class_String>`, type_hint\: :ref:`String<class_String>` = "", use_sub_threads\: :ref:`bool<class_bool>` = false, cache_mode\: :ref:`CacheMode<enum_ResourceLoader_CacheMode>` = 1\ ) |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`remove_resource_format_loader<class_ResourceLoader_method_remove_resource_format_loader>`\ (\ format_loader\: :ref:`ResourceFormatLoader<class_ResourceFormatLoader>`\ )                                                                                                               |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`set_abort_on_missing_resources<class_ResourceLoader_method_set_abort_on_missing_resources>`\ (\ abort\: :ref:`bool<class_bool>`\ )                                                                                                                                                     |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **ThreadLoadStatus**: `🔗`




The resource is invalid, or has not been loaded with `load_threaded_request()`.




The resource is still being loaded.




Some error occurred during loading and it failed.




The resource was loaded successfully and can be accessed via `load_threaded_get()`.


----



enum **CacheMode**: `🔗`




Neither the main resource (the one requested to be loaded) nor any of its subresources are retrieved from cache nor stored into it. Dependencies (external resources) are loaded with `CACHE_MODE_REUSE`.




The main resource (the one requested to be loaded), its subresources, and its dependencies (external resources) are retrieved from cache if present, instead of loaded. Those not cached are loaded and then stored into the cache. The same rules are propagated recursively down the tree of dependencies (external resources).




Like `CACHE_MODE_REUSE`, but the cache is checked for the main resource (the one requested to be loaded) as well as for each of its subresources. Those already in the cache, as long as the loaded and cached types match, have their data refreshed from storage into the already existing instances. Otherwise, they are recreated as completely new objects.




Like `CACHE_MODE_IGNORE`, but propagated recursively down the tree of dependencies (external resources).




Like `CACHE_MODE_REPLACE`, but propagated recursively down the tree of dependencies (external resources).


----



## Method Descriptions




|void| **add_resource_format_loader**\ (\ format_loader\: [ResourceFormatLoader](class_resourceformatloader.md), at_front\: [bool](class_bool.md) = false\ ) `🔗`

Registers a new [ResourceFormatLoader](class_resourceformatloader.md). The ResourceLoader will use the ResourceFormatLoader as described in `load()`.

This method is performed implicitly for ResourceFormatLoaders written in GDScript (see [ResourceFormatLoader](class_resourceformatloader.md) for more information).


----




Returns whether a recognized resource exists for the given `path`.

An optional `type_hint` can be used to further specify the [Resource](class_resource.md) type that should be handled by the [ResourceFormatLoader](class_resourceformatloader.md). Anything that inherits from [Resource](class_resource.md) can be used as a type hint, for example [Image](class_image.md).

**Note:** If you use [Resource.take_over_path()](class_resource.md), this method will return `true` for the taken path even if the resource wasn't saved (i.e. exists only in resource cache).


----




Returns the cached resource reference for the given `path`.

**Note:** If the resource is not cached, the returned [Resource](class_resource.md) will be invalid.


----




Returns the dependencies for the resource at the given `path`.

Each dependency is a string that can be divided into sections by `::`. There can be either one section or three sections, with the second section always being empty. When there is one section, it contains the file path. When there are three sections, the first section contains the UID and the third section contains the fallback path.


```text
for dependency in ResourceLoader.get_dependencies(path):
    if dependency.contains("::"):
        print(dependency.get_slice("::", 0)) # Prints the UID.
        print(dependency.get_slice("::", 2)) # Prints the fallback path.
    else:
        print(dependency) # Prints the path.
```


----




Returns the list of recognized extensions for a resource type.


----




Returns the ID associated with a given resource path, or `-1` when no such ID exists.


----




Returns whether a cached resource is available for the given `path`.

Once a resource has been loaded by the engine, it is cached in memory for faster access, and future calls to the `load()` method will use the cached version. The cached resource can be overridden by using [Resource.take_over_path()](class_resource.md) on a new resource for that same path.


----




Lists a directory, returning all resources and subdirectories contained within. The resource files have the original file names as visible in the editor before exporting. The directories have `"/"` appended.


```text
# Prints ["extra_data/", "model.gltf", "model.tscn", "model_slime.png"]
print(ResourceLoader.list_directory("res://assets/enemies/slime"))
```

**Note:** The order of files and directories returned by this method is not deterministic, and can vary between operating systems.

**Note:** To normally traverse the filesystem, see [DirAccess](class_diraccess.md).


----




Loads a resource at the given `path`, caching the result for further access.

The registered [ResourceFormatLoader](class_resourceformatloader.md)\ s are queried sequentially to find the first one which can handle the file's extension, and then attempt loading. If loading fails, the remaining ResourceFormatLoaders are also attempted.

An optional `type_hint` can be used to further specify the [Resource](class_resource.md) type that should be handled by the [ResourceFormatLoader](class_resourceformatloader.md). Anything that inherits from [Resource](class_resource.md) can be used as a type hint, for example [Image](class_image.md).

The `cache_mode` property defines whether and how the cache should be used or updated when loading the resource.

Returns an empty resource if no [ResourceFormatLoader](class_resourceformatloader.md) could handle the file, and prints an error if no file is found at the specified path.

GDScript has a simplified [@GDScript.load()](class_@gdscript.md) built-in method which can be used in most situations, leaving the use of **ResourceLoader** for more advanced scenarios.

**Note:** If [ProjectSettings.editor/export/convert_text_resources_to_binary](class_projectsettings.md) is `true`, [@GDScript.load()](class_@gdscript.md) will not be able to read converted files in an exported project. If you rely on run-time loading of files present within the PCK, set [ProjectSettings.editor/export/convert_text_resources_to_binary](class_projectsettings.md) to `false`.

**Note:** Relative paths will be prefixed with `"res://"` before loading, to avoid unexpected results make sure your paths are absolute.


----




Returns the resource loaded by `load_threaded_request()`.

If this is called before the loading thread is done (i.e. `load_threaded_get_status()` is not `THREAD_LOAD_LOADED`), the calling thread will be blocked until the resource has finished loading. However, it's recommended to use `load_threaded_get_status()` to known when the load has actually completed.


----




Returns the status of a threaded loading operation started with `load_threaded_request()` for the resource at `path`.

An array variable can optionally be passed via `progress`, and will return a one-element array containing the ratio of completion of the threaded loading (between `0.0` and `1.0`).

**Note:** The recommended way of using this method is to call it during different frames (e.g., in [Node._process()](class_node.md), instead of a loop).


----




Loads the resource using threads. If `use_sub_threads` is `true`, multiple threads will be used to load the resource, which makes loading faster, but may affect the main thread (and thus cause game slowdowns).

The `cache_mode` parameter defines whether and how the cache should be used or updated when loading the resource.


----



|void| **remove_resource_format_loader**\ (\ format_loader\: [ResourceFormatLoader](class_resourceformatloader.md)\ ) `🔗`

Unregisters the given [ResourceFormatLoader](class_resourceformatloader.md).


----



|void| **set_abort_on_missing_resources**\ (\ abort\: [bool](class_bool.md)\ ) `🔗`

Changes the behavior on missing sub-resources. The default behavior is to abort loading.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [ResourceFormatLoader](class_resourceformatloader.md) · [Image](class_image.md) · [AudioStreamMP3](class_audiostreammp3.md) · [FileAccess](class_fileaccess.md) · [bool](class_bool.md) · [String](class_string.md) · [Resource](class_resource.md) · [PackedStringArray](class_packedstringarray.md) · [int](class_int.md) · [Array](class_array.md) · [@GlobalScope](class_@globalscope.md) · [DirAccess](class_diraccess.md) · [@GDScript](class_@gdscript.md) · [ProjectSettings](class_projectsettings.md) · [Node](class_node.md)
