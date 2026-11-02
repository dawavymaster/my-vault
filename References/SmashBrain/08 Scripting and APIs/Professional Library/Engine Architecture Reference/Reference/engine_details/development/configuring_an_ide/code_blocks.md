---
title: "Godot 4.7 - Code::Blocks"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "development"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/development/configuring_an_ide/code_blocks.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/code_blocks.rst) · [Unmodified local source](../../../../Source%20Files/engine_details/development/configuring_an_ide/code_blocks.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Code::Blocks


[Code::Blocks](https://codeblocks.org/) is a free, open-source, cross-platform IDE.


## Creating a new project


From Code::Blocks' main screen, click **Create a new project** or select **File > New > Project...**.


[Source figure: code_blocks_file_new_project.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_file_new_project.png)


In the **New from template** window, from **Projects**, select **Empty project**, and click **Go**.


[Source figure: code_blocks_new_empty_project.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_new_empty_project.png)


Click Next, to pass the welcome to the new empty project wizard.


[Source figure: code_blocks_wizard_welcome.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_wizard_welcome.png)


The project file should be created in the root of the cloned project folder. To achieve this, first, ensure that the **Project title** is the same as the folder name that Godot was cloned into. Unless you cloned the project into a folder with a different name, this will be `godot`.

Second, ensure that the **Folder to create project in** is the folder you ran the Git clone command from, not the `godot` project folder. Confirm that the **Resulting filename** field will create the project file in the root of the cloned project folder.


[Source figure: code_blocks_project_title_and_location.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_project_title_and_location.png)


The compiler and configuration settings are managed through **SCons** and will be configured later. However, it's worth deselecting the **Create "Release" configuration** option; so only a single build target is created before clicking **Finish**.


[Source figure: code_blocks_compiler_and_configuration.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_compiler_and_configuration.png)



## Configuring the build


The first step is to change the project properties. Right-click on the new project and select **Properties...**.


[Source figure: code_blocks_open_properties.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_open_properties.png)


Check the **This is a custom Makefile** property. Click OK to save the changes.


[Source figure: code_blocks_project_properties.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_project_properties.png)


The next step is to change the build options. Right-click on the new project and select **Build Options...**.


[Source figure: code_blocks_open_build_options.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_open_build_options.png)


Select the **"Make" commands** tab and remove all the existing commands for all the build targets. For each build target enter the **SCons** command for creating the desired build in the **Build project/target** field. The minimum is `scons`. For details on the **SCons** build options, see [doc_introduction_to_the_buildsystem](../compiling/introduction_to_the_buildsystem.md). It's also useful to add the `scons --clean` command in the **Clean project/target** field to the project's default commands.

If you're using Windows, all the commands need to be preceded with `cmd /c` to initialize the command interpreter.


[Source figure: code_blocks_scons_minimum.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_scons_minimum.png)



[Source figure: code_blocks_scons_clean.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_scons_clean.png)


Windows example:


[Source figure: code_blocks_scons_windows.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_scons_windows.png)


Code::Blocks should now be configured to build Godot; so either select **Build > Build**, click the gear button, or press `Ctrl + F9`.


## Configuring the run


Once **SCons** has successfully built the desired target, reopen the project **Properties...** and select the **Build targets** tab. In the **Output filename** field, browse to the `bin` folder and select the compiled file.

Deselect the **Auto-generate filename prefix** and **Auto-generate filename extension** options.


[Source figure: code_blocks_build_targets.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_build_targets.png)


Code::Blocks should now be configured to run your compiled Godot executable; so either select **Build > Run**, click the green arrow button, or press `Ctrl + F10`.

There are two additional points worth noting. First, if required, the **Execution working dir** field can be used to test specific projects, by setting it to the folder containing the `project.godot` file. Second, the **Build targets** tab can be used to add and remove build targets for working with and creating different builds.


## Adding files to the project


To add all the Godot code files to the project, right-click on the new project and select **Add files recursively...**.


[Source figure: code_blocks_add_files_recursively.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_add_files_recursively.png)


It should automatically select the project folder; so simply click **Open**. By default, all code files are included, so simply click **OK**.


[Source figure: code_blocks_select_files.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_select_files.png)



## Code style configuration


Before editing any files, remember that all code needs to comply with the [code style guidelines](https://contributing.godotengine.org/en/latest/engine/guidelines/code_style.html). One important difference with Godot is the use of tabs for indents. Therefore, the key default editor setting that needs to be changed in Code::Blocks is to enable tabs for indents. This setting can be found by selecting **Settings > Editor**.


[Source figure: code_blocks_update_editor_settings.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_blocks_update_editor_settings.png)


Under **General Settings**, on the **Editor Settings** tab, under **Tab Options** check **Use TAB character**.


[Source figure: code_block_use_tab_character.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/code_block_use_tab_character.png)


That's it. You're ready to start contributing to Godot using the Code::Blocks IDE. Remember to save the project file and the **Workspace**. If you run into any issues, ask for help in one of [Godot's community channels](https://godotengine.org/community).

Related: [Development hub](../../../../Topic%20Hubs/Development.md) · [Library index](../../../../INDEX.md) · [Introduction to the buildsystem](../compiling/introduction_to_the_buildsystem.md)
