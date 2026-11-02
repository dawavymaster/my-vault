---
title: "Python Console"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/python_console.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

**Source index terms:** Editors; Python Console
Reference anchor: `bpy.types.ConsoleLine`. ^rst-71d51df0a7df71af

Reference anchor: `bpy.types.SpaceConsole`. ^rst-5b7f42ef142b2600

Reference anchor: `bpy.ops.console`. ^rst-1827780f94e261d4

# Python Console

Section anchor. ^rst-76be03368a084dd2

The Python Console offers a quick way to test code snippets and explore Blender's API.
It executes whatever you type on its `>>>` prompt and has command history and auto-complete.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_python-console_default.png).
Python Console.

## Interface

Section anchor. ^rst-bcb6f35c8dec7da4

### Header Menus

Section anchor. ^rst-c8be6d6e04e9c00a

#### View Menu

Section anchor. ^rst-2123a0ce933c828c

**Zoom In / Zoom Out**
Increases/decreases the font size.
**Move to Previous Word **Ctrl-Left****
Moves the cursor to the beginning of the previous word.
If the cursor is in the middle of a word, the cursor is moved to the beginning of the current word.
**Move to Next Word **Ctrl-Right****
Moves the cursor to the end of the next word.
If the cursor is in the middle of a word, the cursor is moved to the end of the current word.
**Move to Line Begin **Home****
Moves the cursor to the start of the current line.

**Shift-Home**: Selects all text between the cursor and the start of the current line.
**Move to Line End **End****
Moves the cursor to the end of the current line.

**Shift-End**: Selects all text between the cursor and the end of the current line.

#### Console Menu

Section anchor. ^rst-883a5b0596d73c0c

**Clear All**
Refreshes the console, giving the view a fresh start.
Note that command history is not cleared.
**Clear Line **Shift-Return**.**
Removes everything from the prompt line.
**Delete Previous Word **Ctrl-Backspace****
Deletes everything between the cursor and the beginning of the previous word (separated by periods).
If the cursor is in the middle of a word, deletes everything to the beginning of the current word.
**Delete Next Word **Ctrl-Delete****
Deletes everything between the cursor and the end of the next word.
If the cursor is in the middle of a word, deletes everything to the end of the current word.
**Copy as Script **Shift-Ctrl-C****
Copies the full history buffer to the clipboard.
This can be pasted into a text file to be used as a Python script.
**Cut **Ctrl-X****
Copies the selected text into the clipboard and deletes it.
**Copy **Ctrl-C****
Copies the selected text into the clipboard.
**Paste **Ctrl-V****
Pastes into the command line.
**Indent **Tab****
Inserts a tab character at the cursor.
**Unindent **Shift-Tab****
Unindents the selection.
**Backward in History **Up****
Changes the current command to the previous one from the command history.
**Forward in History **Down****
Changes the current command to the next one from the command history.
**Autocomplete **Tab****
See [Auto Completion](python_console.md#^rst-316916720414c53c).

### Main View

Section anchor. ^rst-536800107a32b17c

### Key Bindings
- **LMB** -- Moves the cursor along the input line.
- **Left** / **Right** -- Moves the cursor by one character.
- **Ctrl-Left** / **Ctrl-Right** -- Moves the cursor by one word.
- **Shift-Left** / **Shift-Right** -- Selects characters to the left/right.
- **Shift-Ctrl-Left** / **Shift-Ctrl-Right** -- Selects words to the left/right.
- **Ctrl-A** Selects all text and text history.

- **Backspace** / **Delete** -- Erase characters.
- **Ctrl-Backspace** / **Ctrl-Delete** -- Erase words.

- **Return** -- Execute command.
- **Shift-Return** -- Add to command history without executing.

## Usage

Section anchor. ^rst-611f96be28b645b6

### Aliases

Section anchor. ^rst-ce366d2d3f974c3a

Some variables and modules are available for convenience:

- `C`: Quick access to [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst).
- `D`: Quick access to [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst).
- `bpy`: Top level Blender Python API module.

### First Look at the Console Environment

Section anchor. ^rst-3085462ae93a5214

To see the list of global functions and variables,
type [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst) and press **Return** to execute it.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_python-console_dir.png).
Reference anchor: `bpy.ops.console.autocomplete`. ^rst-80961ad826d99994

### Auto Completion

Section anchor. ^rst-316916720414c53c

The Console can preview the available members of a module or variable.
As an example, type [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst) and press **Tab**:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_python-console_completion.png).
The submodules are listed in green. Attributes and methods will be listed
in the same way, with methods being indicated by a trailing [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst).

## Examples

Section anchor. ^rst-21373256906822a9

### bpy.context

Section anchor. ^rst-95085d99b252a0bb

This module gives you access to the current scene,
the currently selected objects, the current object mode, and so on.

**Note**
For the commands below to show the proper output,
make sure you have selected object(s) in the 3D Viewport.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_python-console_bpy-context.png).
Get the current 3D Viewport mode (Object, Edit, Sculpt, etc.):
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst#L152).

Get the active object:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst#L156).

Change the active object's X coordinate to 1:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst#L161).

Move the active object by 0.5 along the X axis:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst#L165).

Change all three location coordinates in one go:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst#L169).

Change only the X and Y coordinates:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst#L173).

Get the selected objects:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst#L177).

Get the selected objects excluding the active one:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst#L181).

### bpy.data

Section anchor. ^rst-1e014f9d35e999f0

Gives you access to all the data in the blend-file,
regardless of whether it's currently active or selected.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_python-console_bpy-data.png).
### bpy.ops

Section anchor. ^rst-8fffda2acc091668

"Operators" are actions that are normally triggered from a button or menu item
but can also be called programmatically. See the
[bpy.ops ](https://docs.blender.org/api/current/bpy.ops.html)
API documentation for a list of all operators.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/python_console.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/python_console.html)
