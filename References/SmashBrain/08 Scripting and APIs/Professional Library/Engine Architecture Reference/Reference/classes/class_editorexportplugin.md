---
title: "Godot 4.7 - EditorExportPlugin"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorexportplugin.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorexportplugin.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorexportplugin.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorExportPlugin


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A script that is executed when exporting the project.



## Description


**EditorExportPlugin**\ s are automatically invoked whenever the user exports the project. They can be used to modify scenes and resources during project export based on what [Feature Tags](../tutorials/export/feature_tags.md) are set. For each plugin, `_export_begin()` is called at the beginning of the export process and then `_export_file()` is called for each exported file.

Register a **EditorExportPlugin** by creating a new [EditorPlugin](class_editorplugin.md) and calling its [EditorPlugin.add_export_plugin()](class_editorplugin.md) method.



## Tutorials


- [Export Android plugins](../tutorials/platform/android/android_plugin.md)



## Methods




```text
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`_begin_customize_resources<class_EditorExportPlugin_private_method__begin_customize_resources>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`, features\: :ref:`PackedStringArray<class_PackedStringArray>`\ ) |virtual| |const|                    |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`_begin_customize_scenes<class_EditorExportPlugin_private_method__begin_customize_scenes>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`, features\: :ref:`PackedStringArray<class_PackedStringArray>`\ ) |virtual| |const|                          |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Resource<class_Resource>`                                  | :ref:`_customize_resource<class_EditorExportPlugin_private_method__customize_resource>`\ (\ resource\: :ref:`Resource<class_Resource>`, path\: :ref:`String<class_String>`\ ) |virtual| |required|                                                                                 |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Node<class_Node>`                                          | :ref:`_customize_scene<class_EditorExportPlugin_private_method__customize_scene>`\ (\ scene\: :ref:`Node<class_Node>`, path\: :ref:`String<class_String>`\ ) |virtual| |required|                                                                                                  |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`_end_customize_resources<class_EditorExportPlugin_private_method__end_customize_resources>`\ (\ ) |virtual|                                                                                                                                                                  |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`_end_customize_scenes<class_EditorExportPlugin_private_method__end_customize_scenes>`\ (\ ) |virtual|                                                                                                                                                                        |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`_end_generate_apple_embedded_project<class_EditorExportPlugin_private_method__end_generate_apple_embedded_project>`\ (\ path\: :ref:`String<class_String>`, will_build_archive\: :ref:`bool<class_bool>`\ ) |virtual|                                                        |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`_export_begin<class_EditorExportPlugin_private_method__export_begin>`\ (\ features\: :ref:`PackedStringArray<class_PackedStringArray>`, is_debug\: :ref:`bool<class_bool>`, path\: :ref:`String<class_String>`, flags\: :ref:`int<class_int>`\ ) |virtual|                   |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`_export_end<class_EditorExportPlugin_private_method__export_end>`\ (\ ) |virtual|                                                                                                                                                                                            |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`_export_file<class_EditorExportPlugin_private_method__export_file>`\ (\ path\: :ref:`String<class_String>`, type\: :ref:`String<class_String>`, features\: :ref:`PackedStringArray<class_PackedStringArray>`\ ) |virtual|                                                    |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`                | :ref:`_get_android_dependencies<class_EditorExportPlugin_private_method__get_android_dependencies>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`, debug\: :ref:`bool<class_bool>`\ ) |virtual| |const|                                                   |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`                | :ref:`_get_android_dependencies_maven_repos<class_EditorExportPlugin_private_method__get_android_dependencies_maven_repos>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`, debug\: :ref:`bool<class_bool>`\ ) |virtual| |const|                           |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`                | :ref:`_get_android_libraries<class_EditorExportPlugin_private_method__get_android_libraries>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`, debug\: :ref:`bool<class_bool>`\ ) |virtual| |const|                                                         |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                      | :ref:`_get_android_manifest_activity_element_contents<class_EditorExportPlugin_private_method__get_android_manifest_activity_element_contents>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`, debug\: :ref:`bool<class_bool>`\ ) |virtual| |const|       |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                      | :ref:`_get_android_manifest_application_element_contents<class_EditorExportPlugin_private_method__get_android_manifest_application_element_contents>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`, debug\: :ref:`bool<class_bool>`\ ) |virtual| |const| |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                      | :ref:`_get_android_manifest_element_contents<class_EditorExportPlugin_private_method__get_android_manifest_element_contents>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`, debug\: :ref:`bool<class_bool>`\ ) |virtual| |const|                         |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                            | :ref:`_get_customization_configuration_hash<class_EditorExportPlugin_private_method__get_customization_configuration_hash>`\ (\ ) |virtual| |required| |const|                                                                                                                     |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`                | :ref:`_get_export_features<class_EditorExportPlugin_private_method__get_export_features>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`, debug\: :ref:`bool<class_bool>`\ ) |virtual| |const|                                                             |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`_get_export_option_visibility<class_EditorExportPlugin_private_method__get_export_option_visibility>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`, option\: :ref:`String<class_String>`\ ) |virtual| |const|                                      |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                      | :ref:`_get_export_option_warning<class_EditorExportPlugin_private_method__get_export_option_warning>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`, option\: :ref:`String<class_String>`\ ) |virtual| |const|                                            |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Dictionary<class_Dictionary>`\] | :ref:`_get_export_options<class_EditorExportPlugin_private_method__get_export_options>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`\ ) |virtual| |const|                                                                                                |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`                              | :ref:`_get_export_options_overrides<class_EditorExportPlugin_private_method__get_export_options_overrides>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`\ ) |virtual| |const|                                                                            |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                      | :ref:`_get_name<class_EditorExportPlugin_private_method__get_name>`\ (\ ) |virtual| |required| |const|                                                                                                                                                                             |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`_should_update_export_options<class_EditorExportPlugin_private_method__should_update_export_options>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`\ ) |virtual| |const|                                                                            |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`_supports_platform<class_EditorExportPlugin_private_method__supports_platform>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`\ ) |virtual| |const|                                                                                                  |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedByteArray<class_PackedByteArray>`                    | :ref:`_update_android_prebuilt_manifest<class_EditorExportPlugin_private_method__update_android_prebuilt_manifest>`\ (\ platform\: :ref:`EditorExportPlatform<class_EditorExportPlatform>`, manifest_data\: :ref:`PackedByteArray<class_PackedByteArray>`\ ) |virtual| |const|     |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_apple_embedded_platform_bundle_file<class_EditorExportPlugin_method_add_apple_embedded_platform_bundle_file>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                  |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_apple_embedded_platform_cpp_code<class_EditorExportPlugin_method_add_apple_embedded_platform_cpp_code>`\ (\ code\: :ref:`String<class_String>`\ )                                                                                                                        |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_apple_embedded_platform_embedded_framework<class_EditorExportPlugin_method_add_apple_embedded_platform_embedded_framework>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                    |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_apple_embedded_platform_framework<class_EditorExportPlugin_method_add_apple_embedded_platform_framework>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                      |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_apple_embedded_platform_linker_flags<class_EditorExportPlugin_method_add_apple_embedded_platform_linker_flags>`\ (\ flags\: :ref:`String<class_String>`\ )                                                                                                               |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_apple_embedded_platform_plist_content<class_EditorExportPlugin_method_add_apple_embedded_platform_plist_content>`\ (\ plist_content\: :ref:`String<class_String>`\ )                                                                                                     |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_apple_embedded_platform_project_static_lib<class_EditorExportPlugin_method_add_apple_embedded_platform_project_static_lib>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                    |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_file<class_EditorExportPlugin_method_add_file>`\ (\ path\: :ref:`String<class_String>`, file\: :ref:`PackedByteArray<class_PackedByteArray>`, remap\: :ref:`bool<class_bool>`\ )                                                                                         |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_ios_bundle_file<class_EditorExportPlugin_method_add_ios_bundle_file>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                                          |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_ios_cpp_code<class_EditorExportPlugin_method_add_ios_cpp_code>`\ (\ code\: :ref:`String<class_String>`\ )                                                                                                                                                                |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_ios_embedded_framework<class_EditorExportPlugin_method_add_ios_embedded_framework>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                            |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_ios_framework<class_EditorExportPlugin_method_add_ios_framework>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                                              |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_ios_linker_flags<class_EditorExportPlugin_method_add_ios_linker_flags>`\ (\ flags\: :ref:`String<class_String>`\ )                                                                                                                                                       |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_ios_plist_content<class_EditorExportPlugin_method_add_ios_plist_content>`\ (\ plist_content\: :ref:`String<class_String>`\ )                                                                                                                                             |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_ios_project_static_lib<class_EditorExportPlugin_method_add_ios_project_static_lib>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                            |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_macos_plugin_file<class_EditorExportPlugin_method_add_macos_plugin_file>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                                      |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_shared_object<class_EditorExportPlugin_method_add_shared_object>`\ (\ path\: :ref:`String<class_String>`, tags\: :ref:`PackedStringArray<class_PackedStringArray>`, target\: :ref:`String<class_String>`\ )                                                              |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`EditorExportPlatform<class_EditorExportPlatform>`          | :ref:`get_export_platform<class_EditorExportPlugin_method_get_export_platform>`\ (\ ) |const|                                                                                                                                                                                      |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`EditorExportPreset<class_EditorExportPreset>`              | :ref:`get_export_preset<class_EditorExportPlugin_method_get_export_preset>`\ (\ ) |const|                                                                                                                                                                                          |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                                    | :ref:`get_option<class_EditorExportPlugin_method_get_option>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                                                                            |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`skip<class_EditorExportPlugin_method_skip>`\ (\ )                                                                                                                                                                                                                            |
+------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Return `true` if this plugin will customize resources based on the platform and features used.

When enabled, `_get_customization_configuration_hash()` and `_customize_resource()` will be called and must be implemented.


----




Return `true` if this plugin will customize scenes based on the platform and features used.

When enabled, `_get_customization_configuration_hash()` and `_customize_scene()` will be called and must be implemented.

**Note:** `_customize_scene()` will only be called for scenes that have been modified since the last export.


----




Customize a resource. If changes are made to it, return the same or a new resource. Otherwise, return `null`. When a new resource is returned, `resource` will be replaced by a copy of the new resource.

The `path` argument is only used when customizing an actual file, otherwise this means that this resource is part of another one and it will be empty.

Implementing this method is required if `_begin_customize_resources()` returns `true`.

**Note:** When customizing any of the following types and returning another resource, the other resource should not be skipped using `skip()` in `_export_file()`:

- [AtlasTexture](class_atlastexture.md)\ 

- [CompressedCubemap](class_compressedcubemap.md)\ 

- [CompressedCubemapArray](class_compressedcubemaparray.md)\ 

- [CompressedTexture2D](class_compressedtexture2d.md)\ 

- [CompressedTexture2DArray](class_compressedtexture2darray.md)\ 

- [CompressedTexture3D](https://docs.godotengine.org/en/4.7/classes/class_compressedtexture3d.html)


----




Customize a scene. If changes are made to it, return the same or a new scene. Otherwise, return `null`. If a new scene is returned, it is up to you to dispose of the old one.

Implementing this method is required if `_begin_customize_scenes()` returns `true`.

**Note:** To change a variable in your scene, use the `@export` annotation when declaring it.


----



|void| **_end_customize_resources**\ (\ ) |virtual| `🔗`

This is called when the customization process for resources ends.


----



|void| **_end_customize_scenes**\ (\ ) |virtual| `🔗`

This is called when the customization process for scenes ends.


----



|void| **_end_generate_apple_embedded_project**\ (\ path\: [String](class_string.md), will_build_archive\: [bool](class_bool.md)\ ) |virtual| `🔗`

This is called after Xcode project generation, but before it is built.

**Note:** Only supported on iOS and visionOS.


----



|void| **_export_begin**\ (\ features\: [PackedStringArray](class_packedstringarray.md), is_debug\: [bool](class_bool.md), path\: [String](class_string.md), flags\: [int](class_int.md)\ ) |virtual| `🔗`

Virtual method to be overridden by the user. It is called when the export starts and provides all information about the export. `features` is the list of features for the export, `is_debug` is `true` for debug builds, `path` is the target path for the exported project. `flags` is only used when running a runnable profile, e.g. when using native run on Android.


----



|void| **_export_end**\ (\ ) |virtual| `🔗`

Virtual method to be overridden by the user. Called when the export is finished.


----



|void| **_export_file**\ (\ path\: [String](class_string.md), type\: [String](class_string.md), features\: [PackedStringArray](class_packedstringarray.md)\ ) |virtual| `🔗`

Virtual method to be overridden by the user. Called for each exported file before `_customize_resource()` and `_customize_scene()`. The arguments can be used to identify the file. `path` is the path of the file, `type` is the [Resource](class_resource.md) represented by the file (e.g. [PackedScene](class_packedscene.md)), and `features` is the list of features for the export.

Calling `skip()` inside this callback will make the file not included in the export.


----




Virtual method to be overridden by the user. This is called to retrieve the set of Android dependencies provided by this plugin. Each returned Android dependency should have the format of an Android remote binary dependency: `org.godot.example:my-plugin:0.0.0`\ 

For more information see [Android documentation on dependencies](https://developer.android.com/build/dependencies?agpversion=4.1#dependency-types).

**Note:** Only supported on Android and requires [EditorExportPlatformAndroid.gradle_build/use_gradle_build](class_editorexportplatformandroid.md) to be enabled.


----




Virtual method to be overridden by the user. This is called to retrieve the URLs of Maven repositories for the set of Android dependencies provided by this plugin.

For more information see [Gradle documentation on dependency management](https://docs.gradle.org/current/userguide/dependency_management.html#sec:maven_repo).

**Note:** Google's Maven repo and the Maven Central repo are already included by default.

**Note:** Only supported on Android and requires [EditorExportPlatformAndroid.gradle_build/use_gradle_build](class_editorexportplatformandroid.md) to be enabled.


----




Virtual method to be overridden by the user. This is called to retrieve the local paths of the Android libraries archive (AAR) files provided by this plugin.

**Note:** Relative paths **must** be relative to Godot's `res://addons/` directory. For example, an AAR file located under `res://addons/hello_world_plugin/HelloWorld.release.aar` can be returned as an absolute path using `res://addons/hello_world_plugin/HelloWorld.release.aar` or a relative path using `hello_world_plugin/HelloWorld.release.aar`.

**Note:** Only supported on Android and requires [EditorExportPlatformAndroid.gradle_build/use_gradle_build](class_editorexportplatformandroid.md) to be enabled.


----




Virtual method to be overridden by the user. This is used at export time to update the contents of the `activity` element in the generated Android manifest.

**Note:** Only supported on Android and requires [EditorExportPlatformAndroid.gradle_build/use_gradle_build](class_editorexportplatformandroid.md) to be enabled.


----




Virtual method to be overridden by the user. This is used at export time to update the contents of the `application` element in the generated Android manifest.

**Note:** Only supported on Android and requires [EditorExportPlatformAndroid.gradle_build/use_gradle_build](class_editorexportplatformandroid.md) to be enabled.


----




Virtual method to be overridden by the user. This is used at export time to update the contents of the `manifest` element in the generated Android manifest.

**Note:** Only supported on Android and requires [EditorExportPlatformAndroid.gradle_build/use_gradle_build](class_editorexportplatformandroid.md) to be enabled.


----




Return a hash based on the configuration passed (for both scenes and resources). This helps keep separate caches for separate export configurations.

Implementing this method is required if `_begin_customize_resources()` returns `true`.

**Note:** `_customize_resource()` and `_customize_scene()` will not be called when the **EditorExportPlugin** script is modified unless this hash changes too.


----




Return a [PackedStringArray](class_packedstringarray.md) of additional features this preset, for the given `platform`, should have.


----




Validates `option` and returns the visibility for the specified `platform`. The default implementation returns `true` for all options.


----




Check the requirements for the given `option` and return a non-empty warning string if they are not met.

**Note:** Use `get_option()` to check the value of the export options.


----




Return a list of export options that can be configured for this export plugin.

Each element in the return value is a [Dictionary](class_dictionary.md) with the following keys:

- `option`: A dictionary with the structure documented by [Object.get_property_list()](class_object.md), but all keys are optional.

- `default_value`: The default value for this option.

- `update_visibility`: An optional boolean value. If set to `true`, the preset will emit [Object.property_list_changed](class_object.md) when the option is changed.


----




Return a [Dictionary](class_dictionary.md) of override values for export options, that will be used instead of user-provided values. Overridden options will be hidden from the user interface.


```text
class MyExportPlugin extends EditorExportPlugin:
    func _get_name() -> String:
        return "MyExportPlugin"

    func _supports_platform(platform) -> bool:
        if platform is EditorExportPlatformPC:
            # Run on all desktop platforms including Windows, MacOS and Linux.
            return true
        return false

    func _get_export_options_overrides(platform) -> Dictionary:
        # Override "Embed PCK" to always be enabled.
        return {
            "binary_format/embed_pck": true,
        }
```


----




Return the name identifier of this plugin (for future identification by the exporter). The plugins are sorted by name before exporting.

Implementing this method is required.


----




Return `true` if the result of `_get_export_options()` has changed and the export options of the preset corresponding to `platform` should be updated.


----




Return `true` if the plugin supports the given `platform`.


----




Provide access to the Android prebuilt manifest and allows the plugin to modify it if needed.

Implementers of this virtual method should take the binary manifest data from `manifest_data`, copy it, modify it, and then return it with the modifications.

If no modifications are needed, then an empty [PackedByteArray](class_packedbytearray.md) should be returned.


----



|void| **add_apple_embedded_platform_bundle_file**\ (\ path\: [String](class_string.md)\ ) `🔗`

Adds an Apple embedded platform bundle file from the given `path` to the exported project.


----



|void| **add_apple_embedded_platform_cpp_code**\ (\ code\: [String](class_string.md)\ ) `🔗`

Adds C++ code to the Apple embedded platform export. The final code is created from the code appended by each active export plugin.


----



|void| **add_apple_embedded_platform_embedded_framework**\ (\ path\: [String](class_string.md)\ ) `🔗`

Adds a dynamic library (\*.dylib, \*.framework) to the Linking Phase in the Apple embedded platform's Xcode project and embeds it into the resulting binary.

**Note:** For static libraries (\*.a), this works in the same way as `add_apple_embedded_platform_framework()`.

**Note:** This method should not be used for System libraries as they are already present on the device.


----



|void| **add_apple_embedded_platform_framework**\ (\ path\: [String](class_string.md)\ ) `🔗`

Adds a static library (\*.a) or a dynamic library (\*.dylib, \*.framework) to the Linking Phase to the Apple embedded platform's Xcode project.


----



|void| **add_apple_embedded_platform_linker_flags**\ (\ flags\: [String](class_string.md)\ ) `🔗`

Adds linker flags for the Apple embedded platform export.


----



|void| **add_apple_embedded_platform_plist_content**\ (\ plist_content\: [String](class_string.md)\ ) `🔗`

Adds additional fields to the Apple embedded platform's project Info.plist file.


----



|void| **add_apple_embedded_platform_project_static_lib**\ (\ path\: [String](class_string.md)\ ) `🔗`

Adds a static library from the given `path` to the Apple embedded platform project.


----



|void| **add_file**\ (\ path\: [String](class_string.md), file\: [PackedByteArray](class_packedbytearray.md), remap\: [bool](class_bool.md)\ ) `🔗`

Adds a custom file to be exported. `path` is the virtual path that can be used to load the file, `file` is the binary data of the file.

When called inside `_export_file()` and `remap` is `true`, the current file will not be exported, but instead remapped to this custom file. `remap` is ignored when called in other places.

\ `file` will not be imported, so consider using `_customize_resource()` to remap imported resources.


----



|void| **add_ios_bundle_file**\ (\ path\: [String](class_string.md)\ ) `🔗`

**Deprecated:** Use `add_apple_embedded_platform_bundle_file()` instead.

Adds an iOS bundle file from the given `path` to the exported project.


----



|void| **add_ios_cpp_code**\ (\ code\: [String](class_string.md)\ ) `🔗`

**Deprecated:** Use `add_apple_embedded_platform_cpp_code()` instead.

Adds C++ code to the iOS export. The final code is created from the code appended by each active export plugin.


----



|void| **add_ios_embedded_framework**\ (\ path\: [String](class_string.md)\ ) `🔗`

**Deprecated:** Use `add_apple_embedded_platform_embedded_framework()` instead.

Adds a dynamic library (\*.dylib, \*.framework) to Linking Phase in iOS's Xcode project and embeds it into resulting binary.

**Note:** For static libraries (\*.a), this works the in same way as `add_apple_embedded_platform_framework()`.

**Note:** This method should not be used for System libraries as they are already present on the device.


----



|void| **add_ios_framework**\ (\ path\: [String](class_string.md)\ ) `🔗`

**Deprecated:** Use `add_apple_embedded_platform_framework()` instead.

Adds a static library (\*.a) or a dynamic library (\*.dylib, \*.framework) to the Linking Phase to the iOS Xcode project.


----



|void| **add_ios_linker_flags**\ (\ flags\: [String](class_string.md)\ ) `🔗`

**Deprecated:** Use `add_apple_embedded_platform_linker_flags()` instead.

Adds linker flags for the iOS export.


----



|void| **add_ios_plist_content**\ (\ plist_content\: [String](class_string.md)\ ) `🔗`

**Deprecated:** Use `add_apple_embedded_platform_plist_content()` instead.

Adds additional fields to the iOS project Info.plist file.


----



|void| **add_ios_project_static_lib**\ (\ path\: [String](class_string.md)\ ) `🔗`

**Deprecated:** Use `add_apple_embedded_platform_project_static_lib()` instead.

Adds a static library from the given `path` to the iOS project.


----



|void| **add_macos_plugin_file**\ (\ path\: [String](class_string.md)\ ) `🔗`

Adds file or directory matching `path` to `PlugIns` directory of macOS app bundle.

**Note:** This is useful only for macOS exports.


----



|void| **add_shared_object**\ (\ path\: [String](class_string.md), tags\: [PackedStringArray](class_packedstringarray.md), target\: [String](class_string.md)\ ) `🔗`

Adds a shared object or a directory containing only shared objects with the given `tags` and destination `path`.

**Note:** In case of macOS exports, those shared objects will be added to `Frameworks` directory of app bundle.

In case of a directory code-sign will error if you place non code object in directory.


----




Returns currently used export platform.


----




Returns currently used export preset.


----




Returns the current value of an export option supplied by `_get_export_options()`.


----



|void| **skip**\ (\ ) `🔗`

To be called inside `_export_file()`. Skips the current file, so it's not included in the export.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [EditorPlugin](class_editorplugin.md) · [bool](class_bool.md) · [EditorExportPlatform](class_editorexportplatform.md) · [PackedStringArray](class_packedstringarray.md) · [Resource](class_resource.md) · [String](class_string.md) · [Node](class_node.md) · [int](class_int.md) · [Array](class_array.md) · [Dictionary](class_dictionary.md) · [PackedByteArray](class_packedbytearray.md) · [EditorExportPreset](class_editorexportpreset.md) · [Variant](class_variant.md) · [StringName](class_stringname.md) · [AtlasTexture](class_atlastexture.md) · [CompressedCubemap](class_compressedcubemap.md) · [CompressedCubemapArray](class_compressedcubemaparray.md) · [CompressedTexture2D](class_compressedtexture2d.md) · [CompressedTexture2DArray](class_compressedtexture2darray.md) · [PackedScene](class_packedscene.md) · [EditorExportPlatformAndroid](class_editorexportplatformandroid.md) · [Feature tags](../tutorials/export/feature_tags.md)
