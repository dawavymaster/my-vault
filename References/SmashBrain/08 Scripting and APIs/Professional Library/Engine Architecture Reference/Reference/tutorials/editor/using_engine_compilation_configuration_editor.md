---
title: "Godot 4.7 - Using the engine compilation configuration editor"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/editor/using_engine_compilation_configuration_editor.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/editor/using_engine_compilation_configuration_editor.rst) · [Unmodified local source](../../../Source%20Files/tutorials/editor/using_engine_compilation_configuration_editor.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Using the engine compilation configuration editor


Godot comes with a large set of built-in features. While this is convenient,
this also means its binary size is larger than it could be, especially
for projects that only use a small portion of its feature set.

To help reduce binary size, it is possible to compile custom export templates
with certain features disabled. This is described in detail in [doc_optimizing_for_size](../../engine_details/development/compiling/optimizing_for_size.md).
However, determining which features need to be disabled can be a tedious task.
The engine compilation configuration editor aims to address this
by providing an interface to view and manage these features easily,
while also being able to detect the features currently being used in the project.

The `Project > Tools > Engine Compilation Configuration Editor`
allows you to create and manage build profiles for your Godot project.

From now on, you have two possibilities:

- View the list and manually uncheck features that you don't need.
- Use the `Detect from Project` button to automatically detect features
  currently used in the project and disable unused features. Note that this will
  override the existing list of features, so if you have manually unchecked some
  items, their state will be reset based on whether the project actually
  uses the feature.


[Source figure: engine_compilation_configuration_editor_detect.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/editor/img/engine_compilation_configuration_editor_detect.webp)


   Opening the Engine Compilation Configuration Editor

Once you click `Detect from Project`, the project detection step will run.
This can take from a few seconds up to several minutes depending on the project size.
Once detection is complete, you'll see an updated list of features with some features disabled:


[Source figure: engine_compilation_configuration_editor_detected.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/editor/img/engine_compilation_configuration_editor_detected.webp)


   Updated features list after using feature detection (example from the 3D platformer demo)


**Warning:** 


    Unchecking features in this dialog will not reduce binary size directly on export.
    Since it is only possible to actually remove features from the binary at compile-time,
    you still need to compile custom export templates with the build profile specified
    to actually benefit from the engine compilation configuration editor.

You can now save the build profile by clicking **Save As** at the top.
The build profile can be saved in any location, but it's a good idea to
save it somewhere in your project folder and add it to version control to be able
to go back to it later when needed. This also allows using version control
to track changes to the build profile.

The build profile is a JSON file (and `.gdbuild` extension) that looks like this
after detection in the above example:


```text
{
    "disabled_build_options": {
        "disable_navigation_3d": true,
        "disable_xr": true,
        "module_godot_physics_3d_enabled": false,
        "module_msdfgen_enabled": false,
        "module_openxr_enabled": false
    },
    "disabled_classes": [
        "AESContext",
        ...
        "ZIPReader"
    ],
    "type": "build_profile"
}
```

This file can be passed as a SCons option when [compiling](https://docs.godotengine.org/en/4.7/engine_details/development/compiling/index.html)
export templates:


```text
scons target=template_release build_profile=/path/to/profile.gdbuild
```

The buildsystem will use this to disable unused classes and reduce binary size as a result.


## Limitations


The `Detect from Project` functionality relies on reading the project's scenes and scripts.
It will not be able to detect used features in the following scenarios:

- Features that are used in GDScripts that are procedurally created then run at runtime.
- Features that are used in [expressions](../scripting/evaluating_expressions.md).
- Features that are used in [GDExtensions](https://docs.godotengine.org/en/4.7/engine_details/engine_api/gdextension/index.html), unless the language binding
  allows for defining used classes and the extension makes use of the functionality.
  See [GH-104129](https://github.com/godotengine/godot/pull/104129) for details.
- Features that are used in [external PCKs loaded at runtime](../export/exporting_pcks.md).
- Certain edge cases may exist. If unsure, please
  [open an issue on GitHub](https://github.com/godotengine/godot/issues)
  with a minimal reproduction project attached.


**Seealso:** 


    You can achieve further size reductions by passing other options that reduce binary size.
    See [doc_optimizing_for_size](../../engine_details/development/compiling/optimizing_for_size.md) for more information.

Related: [Editor hub](../../../Topic%20Hubs/Editor.md) · [Library index](../../../INDEX.md) · [Optimizing a build for size](../../engine_details/development/compiling/optimizing_for_size.md) · [Evaluating expressions](../scripting/evaluating_expressions.md) · [Exporting packs, patches, and mods](../export/exporting_pcks.md)
