---
title: "Godot 4.7 - EditorFileDialog"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorfiledialog.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorfiledialog.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorfiledialog.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorFileDialog


**Inherits:** [FileDialog](class_filedialog.md) **<** [ConfirmationDialog](https://docs.godotengine.org/en/4.7/classes/class_confirmationdialog.html) **<** [AcceptDialog](class_acceptdialog.md) **<** [Window](class_window.md) **<** [Viewport](class_viewport.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A modified version of [FileDialog](class_filedialog.md) used by the editor.



## Description


**EditorFileDialog** is a [FileDialog](class_filedialog.md) tweaked to work in the editor. It automatically handles favorite and recent directory lists, and synchronizes some properties with their corresponding editor settings.

**EditorFileDialog** will automatically show a native dialog based on the [EditorSettings.interface/editor/appearance/use_native_file_dialogs](class_editorsettings.md) editor setting and ignores [FileDialog.use_native_dialog](class_filedialog.md).

**Note:** **EditorFileDialog** is invisible by default. To make it visible, call one of the `popup_*` methods from [Window](class_window.md) on the node, such as [Window.popup_centered_clamped()](class_window.md).

**Note:** On Linux and macOS, sandboxed apps always use native dialogs to access the host file system.



## Properties




```text
+-------------------------+---------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`disable_overwrite_warning<class_EditorFileDialog_property_disable_overwrite_warning>` | ``false`` |
+-------------------------+---------------------------------------------------------------------------------------------+-----------+
```




## Methods




```text
+--------+---------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`add_side_menu<class_EditorFileDialog_method_add_side_menu>`\ (\ menu\: :ref:`Control<class_Control>`, title\: :ref:`String<class_String>` = ""\ ) |
+--------+---------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_disable_overwrite_warning**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_overwrite_warning_disabled**\ (\ )

**Deprecated:** Use [FileDialog.overwrite_warning_enabled](class_filedialog.md) instead.

If `true`, the **EditorFileDialog** will not warn the user before overwriting files.


----



## Method Descriptions




|void| **add_side_menu**\ (\ menu\: [Control](class_control.md), title\: [String](class_string.md) = ""\ ) `🔗`

**Deprecated:** This feature is no longer supported.

This method is kept for compatibility and does nothing. As an alternative, you can display another dialog after showing the file dialog.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [FileDialog](class_filedialog.md) · [AcceptDialog](class_acceptdialog.md) · [Window](class_window.md) · [Viewport](class_viewport.md) · [Node](class_node.md) · [Object](class_object.md) · [EditorSettings](class_editorsettings.md) · [bool](class_bool.md) · [Control](class_control.md) · [String](class_string.md)
