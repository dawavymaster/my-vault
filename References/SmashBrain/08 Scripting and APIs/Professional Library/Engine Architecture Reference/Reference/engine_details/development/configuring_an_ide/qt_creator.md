---
title: "Godot 4.7 - Qt Creator"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "development"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/development/configuring_an_ide/qt_creator.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/qt_creator.rst) · [Unmodified local source](../../../../Source%20Files/engine_details/development/configuring_an_ide/qt_creator.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Qt Creator


[Qt Creator](https://doc.qt.io/qtcreator/index.html) is a free, open source IDE for all desktop platforms.


## Importing the project


- From the Qt Creator's main screen select **New Project > Import Project > Import Existing Project**.


[Source figure: qtcreator-new-project.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/qtcreator-new-project.png)


- Under **Location** select the Godot root folder.


[Source figure: qtcreator-set-project-path.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/qtcreator-set-project-path.png)


- Next, you can choose which folders and files will be visible to the project.
  While C/C++ files are added automatically, other extensions can be potentially useful:
  `*.glsl` for shader files, `*.py` for buildsystem files,
  `*.java` for Android platform development, `*.mm` for macOS platform development.


[Source figure: qtcreator-apply-import-filter.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/qtcreator-apply-import-filter.png)



**Note:** You can change this configuration later by right-clicking on your project

          and selecting the **Edit Files...** option.


[Source figure: qtcreator-edit-files-menu.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/qtcreator-edit-files-menu.png)



- Finish the import.
- Open the `project_name.includes` file and add a line containing `.` to it
  to correctly enable the code completion.


[Source figure: qtcreator-project-name-includes.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/qtcreator-project-name-includes.png)


- From the left-side menu select **Projects** and open the **Build** tab.
- Delete the predefined `make` build step.


[Source figure: qtcreator-projects-build.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/qtcreator-projects-build.png)


- Click **Add Build Step > Custom Process Step** to add a new build step
  with the following settings:


```text
+-----------+------------------------------------------------------------------------------+
| Command   | **scons**                                                                    |
+-----------+------------------------------------------------------------------------------+
| Arguments | See :ref:`doc_introduction_to_the_buildsystem` for a full list of arguments. |
+-----------+------------------------------------------------------------------------------+
```



[Source figure: qtcreator-set-scons-command.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/qtcreator-set-scons-command.png)



**Note:** If the build fails with `Could not start process "scons"`, it can mean that `scons`

          is not in your `PATH` environment variable. In this case, you'll have to specify the
          full path to the SCons binary.


## Debugging the project


- From the left-side menu select **Projects** and open the **Run** tab.
- Under **Executable** specify the path to your executable located in
  the `<Godot root directory>/bin` folder. The name depends on your build configuration,
  e.g. `godot.linuxbsd.editor.dev.x86_64` for 64-bit LinuxBSD platform with
  `platform=editor` and `dev_build=yes`.
  You can use `%{buildDir}` to reference the project root, e.g: `%{buildDir}/bin/godot.linuxbsd.editor.dev.x86_64`.
- If you want to run a specific project, specify its root folder under **Working directory**.
- If you want to run the editor, add `-e` to the **Command line arguments** field.


[Source figure: qtcreator-run-command.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/qtcreator-run-command.png)


To learn more about command line arguments, refer to the


## Code style configuration


Developers must follow the project's [code style](https://contributing.godotengine.org/en/latest/engine/guidelines/code_style.html)
and the IDE should help them follow it. By default, Qt Creator uses spaces
for indentation which doesn't match the Godot code style guidelines. You can
change this behavior by changing the **Code Style** in **Tools > Options > C++**.


[Source figure: qtcreator-options-cpp.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/qtcreator-options-cpp.png)


Click on **Edit** to change the current settings, then click on
**Copy Built-in Code Style** button to set a new code style. Set a name for it
(e.g. Godot) and change the Tab policy to be **Tabs Only**.


[Source figure: qtcreator-edit-codestyle.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/qtcreator-edit-codestyle.png)


If you run into any issues, ask for help in one of
[Godot's community channels](https://godotengine.org/community).

Related: [Development hub](../../../../Topic%20Hubs/Development.md) · [Library index](../../../../INDEX.md) · [Introduction to the buildsystem](../compiling/introduction_to_the_buildsystem.md) · [Command line tutorial](../../../tutorials/editor/command_line_tutorial.md)
