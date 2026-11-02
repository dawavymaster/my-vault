---
title: "Godot 4.7 - Xcode"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "development"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/development/configuring_an_ide/xcode.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/xcode.rst) · [Unmodified local source](../../../../Source%20Files/engine_details/development/configuring_an_ide/xcode.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Xcode


[Xcode](https://developer.apple.com/xcode) is a free macOS-only IDE. You can
download it from the Mac App Store.


## Importing the project


- From Xcode's main screen create a new project using the **Other > External Build System** template.


[Source figure: xcode_1_create_external_build_project.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/xcode_1_create_external_build_project.webp)


- Now choose a name for your project and set the path to scons executable in build tool (to find the path you can type `where scons` in a terminal).


[Source figure: xcode_2_set_external_build_project_parameters.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/xcode_2_set_external_build_project_parameters.webp)


- Open the main target from the **Targets** section and select the **Info** tab.


[Source figure: xcode_3_configure_scons.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/xcode_3_configure_scons.webp)


- Fill out the form with the following settings:


```text
+------------+------------------------------------------------------------------------------+
| Arguments  | See :ref:`doc_introduction_to_the_buildsystem` for a full list of arguments. |
+------------+------------------------------------------------------------------------------+
| Directory  | A full path to the Godot root folder                                         |
+------------+------------------------------------------------------------------------------+
```


- Add a Command Line Tool target which will be used for indexing the project by
  choosing **File > New > Target...**.


[Source figure: xcode_4_add_new_target.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/xcode_4_add_new_target.webp)


- Select **macOS > Application > Command Line Tool**.


[Source figure: xcode_5_select_command_line_target.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/xcode_5_select_command_line_target.webp)



**Note:** Name it something so you know not to compile with this target (e.g. `GodotXcodeIndex`).


- For this target open the **Build Settings** tab and look for **Header Search Paths**.
- Set **Header Search Paths** to the absolute path to the Godot root folder. You need to
  include subdirectories as well. To achieve that, add two two asterisks (`**`) to the
  end of the path, e.g. `/Users/me/repos/godot-source/**`.

- Add the Godot source to the project by dragging and dropping it into the project file browser.
- Select **Create groups** for the **Added folders** option and check *only*
  your command line indexing target in the **Add to targets** section.


[Source figure: xcode_6_after_add_godot_source_to_project.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/xcode_6_after_add_godot_source_to_project.webp)


- Xcode will now index the files. This may take a few minutes.
- Once Xcode is done indexing, you should have jump-to-definition,
  autocompletion, and full syntax highlighting.


## Debugging the project


To enable debugging support you need to edit the external build target's build and run schemes.

- Open the scheme editor of the external build target.
- Locate the **Build > Post Actions** section.
- Add a new script run action
- Under **Provide build settings from** select your project. This allows to reference
  the project directory within the script.
- Create a script that will give the binary a name that Xcode can recognize, e.g.:


```shell
ln -f ${PROJECT_DIR}/godot/bin/godot.macos.tools.64 ${PROJECT_DIR}/godot/bin/godot
```


[Source figure: xcode_7_setup_build_post_action.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/xcode_7_setup_build_post_action.webp)


- Build the external build target.

- Open the scheme editor again and select **Run**.


[Source figure: xcode_8_setup_run_scheme.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/xcode_8_setup_run_scheme.webp)


- Set the **Executable** to the file you linked in your post-build action script.
- Check **Debug executable**.
- You can add two arguments on the **Arguments** tab:
  the `-e` flag opens the editor instead of the Project Manager, and the `--path` argument
  tells the executable to open the specified project (must be provided as an *absolute* path
  to the project root, not the `project.godot` file).

To check that everything is working, put a breakpoint in `platform/macos/godot_main_macos.mm` and
run the project.

If you run into any issues, ask for help in one of
[Godot's community channels](https://godotengine.org/community).

Related: [Development hub](../../../../Topic%20Hubs/Development.md) · [Library index](../../../../INDEX.md) · [Introduction to the buildsystem](../compiling/introduction_to_the_buildsystem.md)
