---
title: "Godot 4.7 - Hotspot"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "development"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/development/profiling/hotspot.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/profiling/hotspot.rst) · [Unmodified local source](../../../../Source%20Files/engine_details/development/profiling/hotspot.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Hotspot



**Seealso:** Please see the [sampling profiler instructions](https://docs.godotengine.org/en/4.7/engine_details/development/profiling/index.html) for more information.


- Open [Hotspot](https://github.com/KDAB/hotspot). Click **Record Data**:


[Source image: cpp_profiler_hotspot_welcome.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/profiling/img/cpp_profiler_hotspot_welcome.png)


- In the next window, specify the path to the Godot binary that includes debug symbols.
- Specify command line arguments to run a specific project, with or without the editor.
- The path to the working directory can be anything if an absolute path is used
  for the `--path` command line argument. Otherwise, it must be set so that
  the relative path to the project is valid.
- Make sure **Elevate Privileges** is checked if you have administrative privileges.
  While not essential for profiling Godot, this will ensure all events can be captured.
  Otherwise, some events may be missing from the capture.
  Your settings should now look something like this:


[Source image: cpp_profiler_hotspot_record.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/profiling/img/cpp_profiler_hotspot_record.png)


- Click **Start Recording** and perform the actions you wish to profile in the editor/project.
- Quit the editor/project normally or use the **Stop Profiling** button in Hotspot
  to stop profiling early. Stopping profiling early can result in cleaner profiles
  if you're not interested in the engine's shutdown procedure.
- Click **View Results** and wait for the profiling visualization to be generated:


[Source image: cpp_profiler_hotspot_view_results.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/profiling/img/cpp_profiler_hotspot_view_results.png)


- Use the tabs at the top to navigate between the different views. These views
  show the same data, but in different ways. The **Flame Graph** tab is a good
  way to see which functions take up the most time at a glance. These functions
  are therefore the most important ones to optimize, since optimizing them will
  improve performance the most.
- At the bottom of all tabs except **Summary**, you will also see a list of CPU threads
  started by the engine along with the CPU utilization for each thread.
  This lets you see threads that can be a bottleneck at a given point in time.


[Source image: cpp_profiler_hotspot_flame_graph.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/profiling/img/cpp_profiler_hotspot_flame_graph.png)



**Note:** 


    If you don't want the startup procedure to be included in the profile, you
    can also attach Hotspot to a running process by clicking **Record Data**
    then setting the **Launch Application** dropdown option to **Attach To
    Process(es)**.

    This process attachment-based workflow is similar to the one used by VerySleepy.

Related: [Development hub](../../../../Topic%20Hubs/Development.md) · [Library index](../../../../INDEX.md)
