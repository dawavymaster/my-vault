---
title: "Godot 4.7 - Vendor Runtime Module"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "engine-api"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/engine_api/vendor_runtime_module.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/engine_api/vendor_runtime_module.rst) · [Unmodified local source](../../../Source%20Files/engine_details/engine_api/vendor_runtime_module.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Vendor Runtime Module


A Vendor Runtime Module is a [Godot module](custom_modules_in_cpp.md)
which is only applicable at runtime in a running project.
It is created like a regular [custom C++ module](custom_modules_in_cpp.md), but is
packaged using an [editor plugin](../../tutorials/plugins/editor/making_plugins.md) to make the functionality
it provides easily accessible and usable within a *stock* Godot project.


## What for?


Vendor runtime modules provide developers with access to vendor-specific optimizations, features,
and/or platforms for their running projects.

This provides benefits to vendors who are able to expose their technologies to all developers,
and improve and refine them in a rapid, iterative, and frictionless manner.
This also provides benefits to developers and users who are able to access and use a diverse range of vendor
technologies to improve their games.


## Creating a vendor runtime module



### Generating export templates


Make sure to follow the [instructions for creating a custom C++ module](custom_modules_in_cpp.md).

Since this is a runtime module whose functionality is meant to only be accessed from the running project, you must
generate an export template for every platform you plan to support.
See the `Compiling` pages for more information.


### Creating the wrapper editor plugin


Once the export templates are generated, you must create an editor plugin to package them and make them easily
accessible to end users via the [Godot Asset Store](https://store.godotengine.org/).

Follow [these instructions](../../tutorials/plugins/editor/making_plugins.md) to start creating the plugin. Your base plugin script should look like the following:


```gdscript
@tool
extends EditorPlugin


func _enter_tree():
    # Initialization of the plugin goes here.
    pass


func _exit_tree():
    # Clean-up of the plugin goes here.
    pass
```

The next step is to define and instantiate an [EditorExportPlugin](../../classes/class_editorexportplugin.md) instance.
The [EditorExportPlugin](../../classes/class_editorexportplugin.md) instance is used to hook into the export flow and
replace the default export templates with the ones generated from the vendor runtime module.

Using our base editor plugin template code above, an example implementation looks like this:


```gdscript
@tool
extends EditorPlugin

# A class member to hold the editor export plugin during its lifecycle.
var export_plugin: VRMExportPlugin

func _enter_tree():
    # Initialization of the plugin goes here.
    export_plugin = VRMExportPlugin.new()
    add_export_plugin(export_plugin)


func _exit_tree():
    # Clean-up of the plugin goes here.
    remove_export_plugin(export_plugin)
    export_plugin = null


class VRMExportPlugin extends EditorExportPlugin:
    var _path_to_debug_export_template = ""
    var _path_to_release_export_template = ""

    # Return true for all supported platforms.
    func _supports_platform(platform):
        return platform is EditorExportPlatformAndroid

    # Overrides the default export templates.
    func _get_export_options_overrides(platform):
        var overrides = {}
        if not _supports_platform(platform):
            return overrides

        # Overrides Android export preset's "custom_template" options.
        overrides["custom_template/debug"] = _path_to_debug_export_template
        overrides["custom_template/release"] = _path_to_release_export_template

        return overrides

    # Optional: specify additional export preset options to customize the export template.
    func _get_export_options(platform):
        pass

    func _get_name():
        return "VRM Plugin"
```


**Tip:** 


    This section covers the basics to wrap and expose a vendor runtime module via an editor plugin, but
    editor plugins have a lot more functionality that can be used to customize the editor further.
    Feel free to `explore and leverage those functionalities` to improve the
    user experience for your vendor runtime module.

Related: [Engine Api hub](../../../Topic%20Hubs/Engine%20Api.md) · [Library index](../../../INDEX.md) · [Custom modules in C++](custom_modules_in_cpp.md) · [Making plugins](../../tutorials/plugins/editor/making_plugins.md) · [EditorExportPlugin](../../classes/class_editorexportplugin.md)
