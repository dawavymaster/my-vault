---
title: "Godot 4.7 - Instruments"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "development"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/development/profiling/instruments.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/profiling/instruments.rst) · [Unmodified local source](../../../../Source%20Files/engine_details/development/profiling/instruments.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Instruments



**Seealso:** Please see the [sampling profiler instructions](https://docs.godotengine.org/en/4.7/engine_details/development/profiling/index.html)

             and the [tracing profiler instructions](https://docs.godotengine.org/en/4.7/engine_details/development/profiling/index.html) for
             more information.

- Open [Xcode](https://developer.apple.com/xcode/).
  Select **Open Developer Tool** - **Instruments** from the **Xcode** app menu:
- Double-click on **Time Profiler** in the **Instruments** window:


[Source image: cpp_profiler_xcode_menu.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/profiling/img/cpp_profiler_xcode_menu.png)


- In the Time Profiler window, click on the **Target** menu, select **Choose target...**
  and specify the path to the Godot binary, command line arguments, and environment variables
  in the next window.


[Source image: cpp_profiler_time_profiler.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/profiling/img/cpp_profiler_time_profiler.png)


- You can also attach the Time Profiler to a running process by selecting it from the **Target**
  menu.

- Click the **Start an immediate mode recording** button to start profiling.


[Source image: cpp_profiler_time_profiler_record.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/profiling/img/cpp_profiler_time_profiler_record.png)


- Perform the actions you wish to profile in the editor or project. When you're done,
  click the **Stop** button.

- Wait for the results to appear.
- At the bottom of the window you will see a call tree for all CPU threads started, and
  the **Heaviest Stack Trace** overview.
- Select **Hide system libraries** in the **Call Tree** menu (at the bottom of the window) to
  remove external modules.
- You can use the timeline at the top of the window to display details for the specific time period.


[Source image: cpp_profiler_time_profiler_result.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/profiling/img/cpp_profiler_time_profiler_result.png)

Related: [Development hub](../../../../Topic%20Hubs/Development.md) · [Library index](../../../../INDEX.md)
