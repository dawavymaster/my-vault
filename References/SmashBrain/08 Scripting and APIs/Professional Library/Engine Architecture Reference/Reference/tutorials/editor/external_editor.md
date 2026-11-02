---
title: "Godot 4.7 - Using an external text editor"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/editor/external_editor.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/editor/external_editor.rst) · [Unmodified local source](../../../Source%20Files/tutorials/editor/external_editor.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Using an external text editor


This page explains how to code using an external text editor.


**Note:** 


    To code C# in an external editor, see

Godot can be used with an external text editor, such as Sublime Text or Visual
Studio Code. Browse to the relevant editor settings:
**Editor > Editor Settings > Text Editor > External**


[Source figure: editor_external_editor_settings.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/editor/img/editor_external_editor_settings.webp)


   **Text Editor > External** section of the Editor Settings

There are two text fields: the executable path and command-line flags. The flags
allow you to integrate the editor with Godot, passing it the file path to open
and other relevant arguments. Godot will replace the following placeholders in
the flags string:


```text
+---------------------+-----------------------------------------------------+
| Field in Exec Flags | Is replaced with                                    |
+=====================+=====================================================+
| ``{project}``       | The absolute path to the project directory          |
+---------------------+-----------------------------------------------------+
| ``{file}``          | The absolute path to the file                       |
+---------------------+-----------------------------------------------------+
| ``{col}``           | The column number of the error                      |
+---------------------+-----------------------------------------------------+
| ``{line}``          | The line number of the error                        |
+---------------------+-----------------------------------------------------+
```


Some example **Exec Flags** for various editors include:


```text
+---------------------+-----------------------------------------------------+
| Editor              | Exec Flags                                          |
+=====================+=====================================================+
| Geany/Kate          | ``{file} --line {line} --column {col}``             |
+---------------------+-----------------------------------------------------+
| Atom                | ``{file}:{line}``                                   |
+---------------------+-----------------------------------------------------+
| JetBrains Rider     | ``{project} --line {line} {file}``                  |
+---------------------+-----------------------------------------------------+
| Visual Studio Code  | ``{project} --goto {file}:{line}:{col}``            |
+---------------------+-----------------------------------------------------+
| Vim (gVim)          | ``"+call cursor({line}, {col})" {file}``            |
+---------------------+-----------------------------------------------------+
| Emacs               | ``emacs +{line}:{col} {file}``                      |
+---------------------+-----------------------------------------------------+
| Sublime Text/Zed    | ``{project} {file}:{line}:{col}``                   |
+---------------------+-----------------------------------------------------+
| Visual Studio*      | ``/edit "{file}"``                                  |
+---------------------+-----------------------------------------------------+
```


\*: Arguments are not automatically detected, so you must fill them in manually.

Since Godot 4.5, **Exec Flags** are automatically detected for all editors
listed above (unless denoted with an asterisk). You don't need to paste them
from this page for it to work, unless your editor has an executable name not
recognized automatically (e.g. a fork of an editor listed here).


**Note:** 


    For Visual Studio Code on Windows, you will have to point to the `code.cmd`
    file.

    For Emacs, you can call `emacsclient` instead of `emacs` if
    you use the server mode.

    For Visual Studio, you will have to open the solution file `.sln`
    manually to get access to the IDE features. Additionally, it will not go to a specific line.


## Automatically reloading your changes

To have the Godot Editor automatically reload any script that has been changed by an external text editor,
enable **Editor > Editor Settings > Text Editor > Behavior > Auto Reload Scripts on External Change**.


## Using External Editor in Debugger


Using external editor in debugger is determined by a separate option in settings.
For details, see [Script editor debug tools and options](../scripting/debug/overview_of_debugging_tools.md).


## Official editor plugins


We have official plugins for the following code editors:

- [Visual Studio Code](https://github.com/godotengine/godot-vscode-plugin)
- [Emacs](https://github.com/godotengine/emacs-gdscript-mode)


## LSP/DAP support


Godot supports the [Language Server Protocol](https://microsoft.github.io/language-server-protocol/) (**LSP**) for code completion and the [Debug Adapter Protocol](https://microsoft.github.io/debug-adapter-protocol/) (**DAP**) for debugging. You can check the [LSP client list](https://microsoft.github.io/language-server-protocol/implementors/tools/) and [DAP client list](https://microsoft.github.io/debug-adapter-protocol/implementors/tools/) to find if your editor supports them. If this is the case, you should be able to take advantage of these features without the need of a custom plugin.

To use these protocols, a Godot instance must be running on your current project. You should then configure your editor to communicate to the running adapter ports in Godot, which by default are `6005` for **LSP**, and `6006` for **DAP**. You can change these ports and other settings in the **Editor Settings**, under the **Network > Language Server** and **Network > Debug Adapter** sections respectively.

Below are some configuration steps for specific editors:


### Visual Studio Code


You need to install the official [Visual Studio Code plugin](https://github.com/godotengine/godot-vscode-plugin).

For **LSP**, follow [these instructions](https://github.com/godotengine/godot-vscode-plugin#gdscript_lsp_server_port) to change the default LSP port. The connection status can be checked on the status bar:


[Source image: lsp_vscode_status.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/editor/img/lsp_vscode_status.png)


For **DAP**, specify the `debugServer` property in your `launch.json` file:


```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "GDScript Godot",
            "type": "godot",
            "request": "launch",
            "project": "${workspaceFolder}",
            "port": 6007,
            "debugServer": 6006,
        }
    ]
}
```


### Emacs


Check the official instructions to configure [LSP](https://github.com/godotengine/emacs-gdscript-mode#auto-completion-with-the-language-server-protocol-lsp), and [DAP](https://github.com/godotengine/emacs-gdscript-mode#using-the-debugger).

Related: [Editor hub](../../../Topic%20Hubs/Editor.md) · [Library index](../../../INDEX.md) · [C# basics](../scripting/c_sharp/c_sharp_basics.md) · [Overview of debugging tools](../scripting/debug/overview_of_debugging_tools.md)
