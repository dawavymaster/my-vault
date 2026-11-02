---
title: "Godot 4.7 - Godot's architecture overview"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "architecture"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/architecture/godot_architecture_diagram.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/architecture/godot_architecture_diagram.rst) · [Unmodified local source](../../../Source%20Files/engine_details/architecture/godot_architecture_diagram.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Godot's architecture overview


The following diagram describes the most important aspects of Godot's architecture.
It's not designed to be exhaustive, with the purpose of just giving a high-level overview of
the main components and their relationships to each other.


[Source figure: godot-architecture-diagram.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/architecture/img/godot-architecture-diagram.webp)


   Credit: [Hendrik Brucker](https://github.com/Geometror/godot-architecture-diagram)


### Scene Layer


The Scene layer is the highest level of Godot's architecture, providing the scene system, which is the main way to build and structure your applications or games.
See [class_SceneTree](../../classes/class_scenetree.md) / [doc_scene_tree](../../tutorials/scripting/scene_tree.md) and [class_Node](../../classes/class_node.md) for more information.

Corresponding source code: [/scene/*](https://github.com/godotengine/godot/tree/master/scene)


### Server Layer


Server components implement most of Godot's subsystems (rendering, audio, physics, etc.). They are singleton objects initialized at engine startup.

[Why does Godot use servers and RIDs?](https://godotengine.org/article/why-does-godot-use-servers-and-rids)

Corresponding source code: [/servers/*](https://github.com/godotengine/godot/tree/master/servers)


### Drivers / Platform Interface


This layer abstracts low-level platform-specific details, containing drivers for graphics APIs, audio backends and operating system interfaces
(all platform-specific [class_OS](../../classes/class_os.md) and [class_DisplayServer](../../classes/class_displayserver.md) implementations).

Corresponding source code: [/drivers/*](https://github.com/godotengine/godot/tree/master/drivers) and [/platform/*](https://github.com/godotengine/godot/tree/master/platform)


### Core


The Engine's core contains essential functionality and data structures used throughout the engine,
like [class_Object](../../classes/class_object.md) and [class_ClassDB](../../classes/class_classdb.md), [memory management](core_types.md), [containers](core_types.md), file I/O, [Variant](variant_class.md), and [other utilities](common_engine_methods_and_macros.md).

Corresponding source code: [/core/*](https://github.com/godotengine/godot/tree/master/core)


### Main


The Main component is responsible for initializing and managing the engine lifecycle, including startup, shutdown, and the main loop. See [class_MainLoop](../../classes/class_mainloop.md) for more details.

Corresponding source code: [/main/*](https://github.com/godotengine/godot/tree/master/main)

Related: [Architecture hub](../../../Topic%20Hubs/Architecture.md) · [Library index](../../../INDEX.md) · [SceneTree](../../classes/class_scenetree.md) · [Using SceneTree](../../tutorials/scripting/scene_tree.md) · [Node](../../classes/class_node.md) · [Description](../../classes/class_os.md) · [DisplayServer](../../classes/class_displayserver.md) · [Object](../../classes/class_object.md) · [ClassDB](../../classes/class_classdb.md) · [Core types](core_types.md) · [Variant class](variant_class.md) · [Common engine methods and macros](common_engine_methods_and_macros.md) · [MainLoop](../../classes/class_mainloop.md)
