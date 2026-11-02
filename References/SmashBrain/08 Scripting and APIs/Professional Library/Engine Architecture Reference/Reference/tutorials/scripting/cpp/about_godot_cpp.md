---
title: "Godot 4.7 - About godot-cpp"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "scripting"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/scripting/cpp/about_godot_cpp.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/cpp/about_godot_cpp.rst) · [Unmodified local source](../../../../Source%20Files/tutorials/scripting/cpp/about_godot_cpp.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# About godot-cpp


[godot-cpp](https://github.com/godotengine/godot-cpp) are the official C++ GDExtension bindings, maintained
as part of the Godot project.

godot-cpp is built with the [GDExtension system](https://docs.godotengine.org/en/4.7/engine_details/engine_api/gdextension/index.html), which allows access to Godot in almost the
same way as [modules](../../../engine_details/engine_api/custom_modules_in_cpp.md): A lot of [engine code](https://github.com/godotengine/godot)
can be used in your godot-cpp project almost exactly as it is.

In particular, godot-cpp has access to all functions that [GDScript](https://docs.godotengine.org/en/4.7/tutorials/scripting/gdscript/index.html) and [C#](https://docs.godotengine.org/en/4.7/tutorials/scripting/c_sharp/index.html)
have, and additional access to a few more for fast low-level access of data, or deeper integration with Godot.


## Differences between godot-cpp and C++ modules


You can use both [godot-cpp](https://github.com/godotengine/godot-cpp)
and [C++ modules](../../../engine_details/engine_api/custom_modules_in_cpp.md) to run C or C++ code in a Godot project.

They also both allow you to integrate third-party libraries into Godot. The one
you should choose depends on your needs.


### Advantages of godot-cpp


Unlike modules, godot-cpp (and GDExtensions, in general) don't require
compiling the engine's source code, making it easier to distribute your work.
It gives you access to most of the API available to GDScript and C#, allowing
you to code game logic with full control regarding performance. It's ideal if
you need high-performance code you'd like to distribute as an add-on in the

Also:

- You can use the same compiled godot-cpp library in the editor and exported
  project. With C++ modules, you have to recompile all the export templates you
  plan to use if you require its functionality at runtime.
- godot-cpp only requires you to compile your library, not the whole engine.
  That's unlike C++ modules, which are statically compiled into the engine.
  Every time you change a module, you need to recompile the engine. Even with
  incremental builds, this process is slower than using godot-cpp.


### Advantages of C++ modules


We recommend [C++ modules](../../../engine_details/engine_api/custom_modules_in_cpp.md) in cases where
godot-cpp (or another GDExtension system) isn't enough:

- C++ modules provide deeper integration into the engine. GDExtension's access
  is not as deep as static modules.
- You can use C++ modules to provide additional features in a project without
  carrying native library files around. This extends to exported projects.


**Note:** 


    If you notice that specific systems are not accessible via godot-cpp
    but are via custom modules, feel free to open an issue on the
    [godot-cpp repository](https://github.com/godotengine/godot-cpp)
    to discuss implementation options for exposing the missing functionality.



## Version compatibility


GDExtensions targeting an earlier version of Godot should work in later
minor versions, but not vice-versa. For example, a GDExtension targeting Godot 4.2
should work just fine in Godot 4.3, but one targeting Godot 4.3 won't work in Godot 4.2.

For this reason, when creating GDExtensions, you may want to target the lowest version of
Godot that has the features you need, *not* the most recent version of Godot. This can
save you from needing to create multiple builds for different versions of Godot.

There is one exception to this: extensions targeting Godot 4.0 will **not** work with
Godot 4.1 and later (see [updating_your_gdextension_for_godot_4_1](../../migrating/upgrading_to_godot_4.1.md)).

GDExtensions are also only compatible with engine builds that use the same
level of floating-point precision the extension was compiled for. This means
that if you use an engine build with double-precision floats, the extension must
also be compiled for double-precision floats and use an `extension_api.json`
file generated by your custom engine build. See [doc_large_world_coordinates](../../physics/large_world_coordinates.md)
for details.

Generally speaking, if you build a custom version of Godot, you should generate an
`extension_api.json` from it for your GDExtensions, because it may have some differences
from official Godot builds. You can learn more about the process of using custom
`extension_api.json` files in the [build system section](build_system/scons.md).

Related: [Scripting hub](../../../../Topic%20Hubs/Scripting.md) · [Library index](../../../../INDEX.md) · [Custom modules in C++](../../../engine_details/engine_api/custom_modules_in_cpp.md) · [About the Asset Store](../../../community/asset_store/what_is_asset_store.md) · [Upgrading from Godot 4.0 to Godot 4.1](../../migrating/upgrading_to_godot_4.1.md) · [Large world coordinates](../../physics/large_world_coordinates.md) · [Main build system: Working with SCons](build_system/scons.md)
