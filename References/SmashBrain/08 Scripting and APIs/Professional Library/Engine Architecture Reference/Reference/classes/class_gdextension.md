---
title: "Godot 4.7 - GDExtension"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gdextension.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gdextension.rst) · [Unmodified local source](../../Source%20Files/classes/class_gdextension.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GDExtension


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A native library for GDExtension.



## Description


The **GDExtension** resource type represents a [shared library](https://en.wikipedia.org/wiki/Shared_library) which can expand the functionality of the engine. The [GDExtensionManager](class_gdextensionmanager.md) singleton is responsible for loading, reloading, and unloading **GDExtension** resources.

**Note:** GDExtension itself is not a scripting language and has no relation to [GDScript](https://docs.godotengine.org/en/4.7/classes/class_gdscript.html) resources.



## Tutorials


- [GDExtension overview](https://docs.godotengine.org/en/4.7/engine_details/engine_api/gdextension/what_is_gdextension.html)

- [GDExtension example in C++](../tutorials/scripting/cpp/gdextension_cpp_example.md)



## Methods




```text
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------+
| :ref:`InitializationLevel<enum_GDExtension_InitializationLevel>` | :ref:`get_minimum_library_initialization_level<class_GDExtension_method_get_minimum_library_initialization_level>`\ (\ ) |const| |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`is_library_open<class_GDExtension_method_is_library_open>`\ (\ ) |const|                                                   |
+------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **InitializationLevel**: `🔗`




The library is initialized at the same time as the core features of the engine.




The library is initialized at the same time as the engine's servers (such as [RenderingServer](class_renderingserver.md) or [PhysicsServer3D](class_physicsserver3d.md)).




The library is initialized at the same time as the engine's scene-related classes.




The library is initialized at the same time as the engine's editor classes. Only happens when loading the GDExtension in the editor.


----



## Method Descriptions





Returns the lowest level required for this extension to be properly initialized (see the `InitializationLevel` enum).


----




Returns `true` if this extension's library has been opened.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [GDExtensionManager](class_gdextensionmanager.md) · [bool](class_bool.md) · [RenderingServer](class_renderingserver.md) · [PhysicsServer3D](class_physicsserver3d.md) · [Getting started](../tutorials/scripting/cpp/gdextension_cpp_example.md)
