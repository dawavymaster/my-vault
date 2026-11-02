---
title: "Godot 4.7 - Visual Studio"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "development"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/development/configuring_an_ide/visual_studio.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/visual_studio.rst) · [Unmodified local source](../../../../Source%20Files/engine_details/development/configuring_an_ide/visual_studio.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Visual Studio


[Visual Studio Community](https://visualstudio.microsoft.com) is a Windows-only IDE
by [Microsoft](https://microsoft.com) that's free for individual use or non-commercial use within organizations.
It has many useful features, such as memory view, performance view, source
control and more.


**Note:** 


    This documentation is for contributions to the game engine, and not using
    Visual Studio as a C# editor. To code C# in an external editor, see


## Importing the project


Visual Studio requires a solution file to work on a project. While Godot does not come
with the solution file, it can be generated using SCons.

- Navigate to the Godot root folder and open a Command Prompt or PowerShell window.
- | Run `scons platform=windows vsproj=yes dev_build=yes` to generate the solution with debug symbols.
  | The `vsproj` parameter signals that you want Visual Studio solution generated.
  | The `dev_build` parameter makes sure the debug symbols are included, allowing to e.g. step through code using breakpoints.
- You can now open the project by double-clicking on the `godot.sln` in the project root
  or by using the **Open a project or solution** option inside of the Visual Studio.
- Use the **Build** top menu to build the project.


**Warning:** Visual Studio must be configured with the C++ package. It can be selected

             in the installer:


[Source figure: vs_1_install_cpp_package.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/vs_1_install_cpp_package.png)



## Debugging the project


Visual Studio features a powerful debugger. This allows the user to examine Godot's
source code, stop at specific points in the code, inspect the current execution context,
and make live changes to the codebase.

You can launch the project with the debugger attached using the **Debug > Start Debugging**
option from the top menu. However, unless you want to debug the Project Manager specifically,
you'd need to configure debugging options first. This is due to the fact that when the Godot
Project Manager opens a project, the initial process is terminated and the debugger gets detached.

- To configure the launch options to use with the debugger use **Project > Properties**
  from the top menu:


[Source figure: vs_2_project_properties.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/vs_2_project_properties.png)


- Open the **Debugging** section and under **Command Arguments** add two new arguments:
  the `-e` flag opens the editor instead of the Project Manager, and the `--path` argument
  tells the executable to open the specified project (must be provided as an *absolute* path
  to the project root, not the `project.godot` file; if the path contains spaces be sure to pass it inside double quotation marks).


[Source figure: vs_3_debug_command_line.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/vs_3_debug_command_line.webp)


To learn more about command line arguments, refer to the

Even if you start the project without a debugger attached it can still be connected to the running
process using **Debug > Attach to Process...** menu.

To check that everything is working, put a breakpoint in `main.cpp` and press `F5` to
start debugging.


[Source figure: vs_4_debugging_main.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/configuring_an_ide/img/vs_4_debugging_main.png)


If you run into any issues, ask for help in one of
[Godot's community channels](https://godotengine.org/community).

Related: [Development hub](../../../../Topic%20Hubs/Development.md) · [Library index](../../../../INDEX.md) · [C# basics](../../../tutorials/scripting/c_sharp/c_sharp_basics.md) · [Command line tutorial](../../../tutorials/editor/command_line_tutorial.md)
