---
title: "Godot 4.7 - KDevelop"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "development"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/development/configuring_an_ide/kdevelop.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/kdevelop.rst) · [Unmodified local source](../../../../Source%20Files/engine_details/development/configuring_an_ide/kdevelop.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# KDevelop


[KDevelop](https://www.kdevelop.org) is a free, open source IDE for all desktop platforms.


## Importing the project


- From the KDevelop's main screen select **Open Project**.


[Source figure: kdevelop_newproject.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/kdevelop_newproject.webp)


   KDevelop's main screen.

- Navigate to the Godot root folder and select it.
- On the next screen, choose **Custom Build System** for the **Project Manager**.


[Source figure: kdevelop_custombuild.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/kdevelop_custombuild.webp)


- After the project has been imported, open the project configuration by right-clicking
  on it in the **Projects** panel and selecting **Open Configuration..** option.


[Source figure: kdevelop_openconfig.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/kdevelop_openconfig.webp)


- Under **Language Support** open the **Includes/Imports** tab and add the following paths:


```none
.  // A dot, to indicate the root of the Godot project
core/
core/os/
core/math/
drivers/
platform/<your_platform>/  // Replace <your_platform> with a folder
                              corresponding to your current platform
```


[Source figure: kdevelop_addincludes.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/kdevelop_addincludes.webp)


- Apply the changes.
- Under **Custom Build System** add a new build configuration with the following settings:


```text
+-----------------+------------------------------------------------------------------------------+
| Build Directory | *blank*                                                                      |
+-----------------+------------------------------------------------------------------------------+
| Enable          | **True**                                                                     |
+-----------------+------------------------------------------------------------------------------+
| Executable      | **scons**                                                                    |
+-----------------+------------------------------------------------------------------------------+
| Arguments       | See :ref:`doc_introduction_to_the_buildsystem` for a full list of arguments. |
+-----------------+------------------------------------------------------------------------------+
```



[Source figure: kdevelop_buildconfig.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/kdevelop_buildconfig.webp)


- Apply the changes and close the configuration window.


## Debugging the project


- Select **Run > Configure Launches...** from the top menu.


[Source figure: kdevelop_configlaunches.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/kdevelop_configlaunches.webp)


- Click **Add** to create a new launch configuration.
- Select **Executable** option and specify the path to your executable located in
  the `<Godot root directory>/bin` folder. The name depends on your build configuration,
  e.g. `godot.linuxbsd.editor.dev.x86_64` for 64-bit LinuxBSD platform with
  `platform=linuxbsd`, `target=editor`, and `dev_build=yes`.


[Source figure: kdevelop_configlaunches2.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/kdevelop_configlaunches2.webp)


If you run into any issues, ask for help in one of
[Godot's community channels](https://godotengine.org/community).

Related: [Development hub](../../../../Topic%20Hubs/Development.md) · [Library index](../../../../INDEX.md) · [Introduction to the buildsystem](../compiling/introduction_to_the_buildsystem.md)
