---
title: "Godot 4.7 - Introduction to editor development"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/editor/introduction_to_editor_development.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/editor/introduction_to_editor_development.rst) · [Unmodified local source](../../../Source%20Files/engine_details/editor/introduction_to_editor_development.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Introduction to editor development


On this page, you will learn:

- The **design decisions** behind the Godot editor.
- How to work efficiently on the Godot editor's C++ code.

This guide is aimed at current or future engine contributors.
To create editor plugins in GDScript, see [doc_making_plugins](../../tutorials/plugins/editor/making_plugins.md) instead.


**Seealso:** 


    If you are new to Godot, we recommended you to read
    is a Godot project written in C++, much of the engine's philosophy applies
    to the editor.


## Technical choices


The Godot editor is drawn using Godot's renderer and
such as GTK or Qt. This is similar in spirit to software like Blender.
While using toolkits makes it easier to achieve a "native" appearance, they are
also quite heavy and their licensing is not compatible with Godot's.

The editor is fully written in C++. It can't contain any GDScript or C# code.


## Directory structure


The editor's code is fully self-contained in the
[editor/](https://github.com/godotengine/godot/tree/master/editor) folder
of the Godot source repository.

Some editor functionality is also implemented via
editor builds to decrease the binary size of export templates. See the
[modules/](https://github.com/godotengine/godot/tree/master/modules) folder
in the Godot source repository.

Some important files in the editor are:

- [editor/editor_node.cpp](https://github.com/godotengine/godot/blob/master/editor/editor_node.cpp):
  Main editor initialization file. Effectively the "main scene" of the editor.
- [editor/project_manager/project_manager.cpp](https://github.com/godotengine/godot/blob/master/editor/project_manager/project_manager.cpp):
  Main Project Manager initialization file. Effectively the "main scene" of the Project Manager.
- [editor/scene/canvas_item_editor_plugin.cpp](https://github.com/godotengine/godot/blob/master/editor/scene/canvas_item_editor_plugin.cpp):
  The 2D editor viewport and related functionality (toolbar at the top, editing modes, overlaid helpers/panels, …).
- [editor/scene/3d/node_3d_editor_plugin.cpp](https://github.com/godotengine/godot/blob/master/editor/scene/3d/node_3d_editor_plugin.cpp):
  The 3D editor viewport and related functionality (toolbar at the top, editing modes, overlaid panels, …).
- [editor/scene/3d/node_3d_editor_gizmos.cpp](https://github.com/godotengine/godot/blob/master/editor/scene/3d/node_3d_editor_gizmos.cpp):
  Where the 3D editor gizmos are defined and drawn.
  This file doesn't have a 2D counterpart as 2D gizmos are drawn by the nodes themselves.


## Editor dependencies in `scene/` files


When working on an editor feature, you may have to modify files in
Godot's GUI nodes, which you can find in the `scene/` folder.

One rule to keep in mind is that you must **not** introduce new dependencies to
`editor/` includes in other folders such as `scene/`. This applies even if
you use `#ifdef TOOLS_ENABLED`.

To make the codebase easier to follow and more self-contained, the allowed
dependency order is:

- `editor/` -> `scene/` -> `servers/` -> `core/`

This means that files in `editor/` can depend on includes from `scene/`,
`servers/`, and `core/`. But, for example, while `scene/` can depend on includes
from `servers/` and `core/`, it cannot depend on includes from `editor/`.

Currently, there are some dependencies to `editor/` includes in `scene/`
files, but
[they are in the process of being removed](https://github.com/godotengine/godot/issues/53295).


## Development tips


To iterate quickly on the editor, we recommend to set up a test project and
the editor. This way, you don't have to go through the Project Manager every
time you start Godot.

Related: [Editor hub](../../../Topic%20Hubs/Editor.md) · [Library index](../../../INDEX.md) · [Making plugins](../../tutorials/plugins/editor/making_plugins.md) · [Godot's design philosophy](../../getting_started/introduction/godot_design_philosophy.md) · [Custom modules in C++](../engine_api/custom_modules_in_cpp.md) · [Command line tutorial](../../tutorials/editor/command_line_tutorial.md)
