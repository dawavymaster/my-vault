---
title: "Text Editor"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/text_editor.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/text_editor.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/text_editor.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

**Source index terms:** Editors; Text Editor
Reference anchor: `bpy.types.SpaceTextEditor`. ^rst-e1fb939f0c4317d6

Reference anchor: `bpy.types.Text`. ^rst-d279e6dba6e8b84e

Reference anchor: `bpy.ops.text`. ^rst-46d5f1050bbbccd2

# Text Editor

Section anchor. ^rst-21974a4a3dca2f3c

This editor can be used to write Python scripts, scripting based shaders such as OSL and GLSL,
or just plain text notes. To open it, you can switch to the *Scripting*
[workspace](../interface/window_system/workspaces.md) or press
**Shift-F11** to replace the current editor.

## Header

Section anchor. ^rst-bdd7ea1a829e6eb2

The newly opened Text editor is empty, with a very simple header.
More options become available when a text file is created or opened.

Reference anchor: `fig-text-header-plain`. ^rst-87160b796d8041d0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_text-editor_header.png).
Text header.

Reference anchor: `fig-text-header-full`. ^rst-14b1bdf81814c854

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_text-editor_header-loaded.png).
Text header with a text loaded.

**Editor Type**
The standard editor selection button.
**Menus**
Editor's menus.

Reference anchor: `bpy.ops.text.resolve_conflict`. ^rst-6b4a019d072f6700

**Resolve Conflict**
Resolves modified file conflicts when an external text file is updated from another program.

**Reload from Disk**
Opens the file from drive again, overriding any local changes.
**Make Text Internal**
Converts the external text data-block into an internal one.
**Ignore**
Hides the warning message until the external text file is modified externally again.

**Text**
A [data-block menu](../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) to select a text or to create a new one.
After that the header will change.

Reference anchor: `editors-text-run-script`. ^rst-69846f525cae4290

**Run Script (play icon)**
Executes the text as a Python script **Alt-P**. See [Template Menu](text_editor.md#^rst-3a8c1b5ccbc0e660).
**Show**
Toggles for line numbers, word wrapping, and syntax highlighting.
**Script Node Update (refresh icon)**
When an [OSL-file ](https://github.com/AcademySoftwareFoundation/OpenShadingLanguage)
is opened, this updates the [Shader Script](../render/shader_nodes/utilities/script.md#^rst-ae1996c4e8146d95) node
with new options and sockets from the script.

### View Menu

Section anchor. ^rst-1d9389651b0d973e

**Sidebar **Ctrl-T****
Show or hide the [Sidebar](../interface/window_system/regions.md#^rst-c22970fcbe61abc1).

-----

**Line Numbers**
Displays the text file's line numbers on the left of the [Main View](text_editor.md#^rst-b1dc491a407ca8fd).
**Word Wrap**
Wraps words that don't fit into the horizontal space by pushing them to a new "pseudo line".
**Syntax Highlight**
Colors special words, in the [Main View](text_editor.md#^rst-b1dc491a407ca8fd), that are used in the Python programming language.
**Highlight Line**
Emphasizes the active line by altering the color of the background.

-----

**Zoom In/Out**
Increase/decrease the font size of text in the main view.

-----

**Navigation**
**Top **Ctrl-Home****
Moves the view and cursor to the start of the text file.
**Bottom **Ctrl-End****
Moves the view and cursor to the end of the text file.
**Line Begin **Home****
Moves the cursor to the start of the current line.
**Line End **End****
Moves the cursor to the end of the current line.
**Previous Line **Up****
Moves the cursor to the same position in the line above the current line.
**Next Line **Down****
Moves the cursor to the same position in the line below the current line.
**Previous Word **Ctrl-Left****
Moves the cursor to the beginning of the previous word.
If the cursor is in the middle of a word, the cursor is moved to the beginning of the current word.
**Next Word **Ctrl-Right****
Moves the cursor to the end of the next word.
If the cursor is in the middle of a word, the cursor is moved to the end of the current word.

### Text Menu

Section anchor. ^rst-32035433062a08a6

Reference anchor: `bpy.ops.text.new`. ^rst-98a33267afe620db

**New **Alt-N****
Creates a new text Data Block.

Reference anchor: `bpy.ops.text.open`. ^rst-c6f355f860dfc1f6

**Open **Alt-O**.**
Loads an external text file that is selected via the [File Browser](file_browser.md).

Reference anchor: `bpy.ops.text.reload`. ^rst-b2d8b8f6100a9175

**Reload **Alt-R****
Reopens (reloads) the current buffer (all non-saved modifications are lost).

Reference anchor: `bpy.ops.text.jump_to_file_at_point`. ^rst-d3c388594a66fee3

**Edit Externally**
Edit text file in external text editor.
The external editor can be configured in the [User Preferences](preferences/file_paths.md#^rst-abfaefe9fe8ec906).

Reference anchor: `bpy.ops.text.save`. ^rst-1efc9f4a706d259f

**Save **Alt-S****
Saves an already open file.

Reference anchor: `bpy.ops.text.save_as`. ^rst-7a10da7c447ed4a0

**Save As **Shift-Ctrl-Alt-S**.**
Saves text as a new text file.
A [File Browser](file_browser.md) is opened to select the directory
to save the file along with giving the file a name and extension.

Reference anchor: `bpy.types.Text.use_module`. ^rst-3581f92eeb3a755d

**Register**
Runs the text data-block as a Python script on loading the blend-file.
Read more about the registration of Python modules in
[API documentation ](https://docs.blender.org/api/current/info_overview.html#registration).

Reference anchor: `bpy.types.SpaceTextEditor.use_live_edit`. ^rst-cbba072388527704

**Live Edit**
Runs the Python script each time you make a change.

Reference anchor: `bpy.ops.text.run_script`. ^rst-1537c6698ee663c8

**Run Script **Alt-P****
Executes the text as a Python script. See [Running Scripts](text_editor.md#^rst-fc1f4cc4d3073546) for more information.

### Edit Menu

Section anchor. ^rst-637f322d50f16689

**Undo/Redo**
See [Undo & Redo](../interface/undo_redo.md).
**Cut **Ctrl-X****
Cuts out the marked text into the clipboard.
**Copy **Ctrl-C****
Copies the marked text into the clipboard.
**Paste **Ctrl-V****
Pastes the text from the clipboard at the cursor location in the Text editor.
**Duplicate Line **Ctrl-D****
Duplicates the current line.
**Move Line(s) Up **Shift-Ctrl-Up****
Swaps the current/selected line(s) with the above.
**Move Line(s) Down **Shift-Ctrl-Down****
Swaps the current/selected line(s) with the below.
**Find & Replace **Ctrl-F****
Shows the *Find & Replace* panel in the Sidebar.
**Find & Set Selection **Ctrl-G****
Finds the next instance of the selected text.
**Jump To **Ctrl-J****
Shows a pop-up, which lets you select a line number where to move the cursor to.
**Text Auto Complete **Tab****
Shows a selectable list of words already used in the text.
**Text to 3D Object**
Converts the text file to a [Text Object](../modeling/texts/index.md)
either as *One Object* or *One Object Per Line*.

### Select Menu

Section anchor. ^rst-c9f87ad2bdea1c9e

**All **Ctrl-A****
Selects the entire text file.
**Line **Shift-Ctrl-A****
Selects the entire current line.
**Word double-click **LMB****
Selects the entire current word.
**Top **Shift-Ctrl-Home****
Selects everything above the cursor.
**Bottom **Shift-Ctrl-End****
Selects everything below the cursor.
**Line Begin **Shift-Home****
Selects everything between the beginning of the current line and the cursor.
**Line End **Shift-End****
Selects everything between the cursor and the end of the current line.
**Previous Line **Shift-Up****
Selects everything between the cursor and the position of the cursor one line above.
**Next Line **Shift-Down****
Selects everything between the cursor and the position of the cursor one line below.
**Previous Word **Shift-Ctrl-Left****
Selects everything between the cursor and the beginning of the previous word.
If the cursor is in the middle of a word, select everything to the beginning of the current word.
**Next Word **Shift-Ctrl-Right****
Selects everything between the cursor and the end of the next word.
If the cursor is in the middle of a word, select everything to the end of the current word.

### Format Menu

Section anchor. ^rst-db14d8d4fd23f240

**Indent **Tab****
Inserts a tab character at the cursor.
**Unindent **Shift-Tab**.**
Unindents the selection.
**Toggle Comments **Ctrl-Slash**.**
Toggles whether the selected line(s) are a Python comment.
If no lines are selected, the current line is toggled.
**Convert Whitespace**
Converts indentation characters *To Spaces* or *To Tabs*.

### Template Menu

Section anchor. ^rst-3a8c1b5ccbc0e660

Contains a number of templates for both Python and Open Shading Language scripts.

## Main View

Section anchor. ^rst-b1dc491a407ca8fd

Typing on the keyboard produces text in the text buffer.

As usual, pressing, dragging and releasing **LMB** selects text.
Pressing **RMB** opens the context menu.

**Tip**
The Text editor is also handy when you want to share your blend-file with others:
you can leave a note that explains how the file is structured.
Be sure to keep the editor visible when saving so they'll see it!

## Sidebar

Section anchor. ^rst-013d8b52ad7eee05

### Find & Replace

Section anchor. ^rst-d31e88cd819f3186

Reference anchor: `bpy.types.SpaceTextEditor.find_text`. ^rst-b5207789f5910082

Reference anchor: `bpy.ops.text.find`. ^rst-21d57c75aa008312

**Find Text **Ctrl-F****
Searches for instances of a text that occur after the cursor.
Using the eyedropper icon will search for the currently selected text
and sets the selection to the match.
*Find Next* searches for the next instance of the text.

Reference anchor: `bpy.types.SpaceTextEditor.replace_text`. ^rst-efa6b07f701b6436

Reference anchor: `bpy.ops.text.replace`. ^rst-cc278cc59c62e7be

**Replace Text **Ctrl-H****
Searches for the text specified in *Find Text* and replaces it with the new text.
Using the eyedropper icon will set the currently selected text as the replace text.
*Replace* searches for the next match and replaces it.
*Replace All* searches for the match and replaces all occurrences of the match with the new text.

Reference anchor: `bpy.types.SpaceTextEditor.use_match_case`. ^rst-f133f1f276b8eaf6

Reference anchor: `bpy.types.SpaceTextEditor.use_find_wrap`. ^rst-b5bcfb6e5114cf7d

Reference anchor: `bpy.types.SpaceTextEditor.use_find_all`. ^rst-5a419f05a7673360

**Case**
Search is sensitive to uppercase and lowercase letters.
**Wrap**
Search again from the start of the file when reaching the end.
**All**
Search in all text data-blocks instead of only the active one.

### Properties

Section anchor. ^rst-02ba92544e21e075

Reference anchor: `bpy.types.SpaceTextEditor.show_margin`. ^rst-8395d2d1fba35d83

Reference anchor: `bpy.types.SpaceTextEditor.margin_column`. ^rst-102b9acc95479449

**Margin**
Shows a vertical margin line to help keep text lines at a reasonable length.
The position of this margin line is specified by *Margin Column*.

Reference anchor: `bpy.types.SpaceTextEditor.font_size`. ^rst-747cb30f60e840e5

**Font Size **Ctrl-WheelUp****
The size of the font used to display text.

Reference anchor: `bpy.types.SpaceTextEditor.tab_width`. ^rst-f1d504f9daf738a6

**Tab Width**
The number of character spaces to display tab characters with.

Reference anchor: `bpy.types.Text.indentation`. ^rst-233469f09708915f

**Indentation**
Whether to use *Tabs* or *Spaces* for indentation.

## Footer

Section anchor. ^rst-22e073baa6198a3e

The Text editor footer displays whether the text is saved internally or externally and
if there are unsaved changes to an external file.
For external files, this region also displays the file path to the text file.

## Usage

Section anchor. ^rst-6770c82b5cbd6af6

### Running Scripts

Section anchor. ^rst-fc1f4cc4d3073546

The most notable keystroke is **Alt-P** which executes the current text as a Python script.
You can access not just the standard Python modules, but also a whole bunch of Blender-specific ones;
see [Scripting & Extending Blender](../advanced/scripting/index.md).

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/text_editor.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/text_editor.html)
