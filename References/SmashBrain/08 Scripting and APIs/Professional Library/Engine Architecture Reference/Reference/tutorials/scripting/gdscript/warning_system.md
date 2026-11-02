---
title: "Godot 4.7 - GDScript warning system"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "scripting"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/scripting/gdscript/warning_system.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/gdscript/warning_system.rst) · [Unmodified local source](../../../../Source%20Files/tutorials/scripting/gdscript/warning_system.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GDScript warning system


The GDScript warning system complements [static typing](static_typing.md)
(but it can work without static typing too). It's here to help you avoid
mistakes that are hard to spot during development, and that may lead
to runtime errors.

You can configure warnings in the Project Settings under the section
called **GDScript**:


[Source image: typed_gdscript_warning_system_settings.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/gdscript/img/typed_gdscript_warning_system_settings.webp)



**Note:** 

   You must enable **Advanced Settings** in order to see the
   GDScript section in the sidebar. You can also search for "GDScript" when
   Advanced Settings is off.

You can find a list of warnings for the active GDScript file in the
script editor's status bar. The example below has 2 warnings:


[Source image: typed_gdscript_warning_example.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/gdscript/img/typed_gdscript_warning_example.webp)


To ignore single warnings within a file, use the
You can click on the ignore link to the left of the warning's description.
Godot will add an annotation above the corresponding line and the code
won't trigger the corresponding warning anymore:


[Source image: typed_gdscript_warning_system_ignore.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/gdscript/img/typed_gdscript_warning_system_ignore.webp)


To ignore multiple warnings in a region within a file, use the
and [@warning_ignore_restore](../../../classes/class_@gdscript.md)
annotations. You can omit `@warning_ignore_restore` if you want to ignore
the specified warning types until the end of the file.

The names of the warnings to ignore match the names of the project settings.
For example, to ignore the warning configured by the
project setting, use `@warning_ignore("unused_variable")`.
An autocompletion dialog displays when entering a warning name in the
annotation, listing all available warnings.

Warnings won't prevent the game from running, but you can turn them into
errors if you'd like. This way your game won't compile unless you fix
all warnings. Head to the `GDScript` section of the Project Settings to
turn on this option to the warning that you want. Here's the same file as
the previous example with the warning `unused_variable` as an error turned on:


[Source image: typed_gdscript_warning_system_errors.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/gdscript/img/typed_gdscript_warning_system_errors.webp)

Related: [Scripting hub](../../../../Topic%20Hubs/Scripting.md) · [Library index](../../../../INDEX.md) · [Static typing in GDScript](static_typing.md) · [@GDScript](../../../classes/class_@gdscript.md) · [ProjectSettings](../../../classes/class_projectsettings.md)
