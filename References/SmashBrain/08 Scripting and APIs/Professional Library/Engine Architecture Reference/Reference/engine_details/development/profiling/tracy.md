---
title: "Godot 4.7 - Tracy"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "development"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/development/profiling/tracy.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/profiling/tracy.rst) · [Unmodified local source](../../../../Source%20Files/engine_details/development/profiling/tracy.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Tracy



**Seealso:** Please see the [tracing profiler instructions](https://docs.godotengine.org/en/4.7/engine_details/development/profiling/index.html) for more information.


[Tracy](https://github.com/wolfpld/tracy) is an Open Source profiler that runs on a wide variety of platforms,
including Windows, Linux, and macOS. While it is primarily a tracing profiler,
it can also periodically sample data like a
of both approaches.


## Build Godot with Tracy support


First, clone the latest version of the Tracy source code ("0.13.0" at the
time of writing) using Git:


```shell
git clone -b v0.13.0 --single-branch https://github.com/wolfpld/tracy.git
```

This will create a `tracy` directory - you can place this anywhere.

Next, build the release templates for your platform using `scons`, but adding
the `profiler=tracy profiler_path=path/to/tracy` arguments with the real path
to the `tracy` directory, as well as `debug_symbols=yes` to allow Tracy's
sampling features to work.


**Note:** 


    You don't have to build release templates, you could also build debug
    templates, or even the editor. However, it's generally recommended to
    profile release templates, because that is the version your players will
    use, and it will perform differently than other types of builds.

For example, to build release templates for Windows:


```shell
scons platform=windows target=template_release debug_symbols=yes profiler=tracy profiler_path=path/to/tracy
```


## Get the Tracy "server"


In Tracy terminology, the application you are profiling is the "client", and
the one receiving the data is the "server".

If you are on Windows, you can download a pre-built `tracy-profiler.exe`
from the Tracy [releases page](https://github.com/wolfpld/tracy/releases).

However, if you're on Linux or macOS, you'll either need to find a pre-built
binary from a package manager (like `brew` or `nix`), or build it from
source yourself.


**Note:** 


    If you do use a pre-built binary, be sure to use the same version that
    you used when building Godot.


### Build the Tracy server from source


In order to build Tracy, you'll need to install `cmake`, which can be
downloaded from the [CMake website](https://cmake.org/download/), or
possibly installed via a package manager (like `brew` or `nix`).

The full instructions for building Tracy from source can be found in the
[Tracy manual](https://github.com/wolfpld/tracy/releases/latest/download/tracy.pdf),
but here is the TL;DR:


```shell
# On Linux, Tracy uses Wayland by default, so if you use X11 add -DLEGACY=1
cmake -B profiler/build -S profiler -DCMAKE_BUILD_TYPE=Release
cmake --build profiler/build --config Release --parallel
```

This will place the binary at `tracy/profiler/build/tracy-profiler` or
`tracy/profiler/build/tracy-profiler.exe` (on Windows).


## Record a trace


Launch the Tracy server - you'll see something like this:


[Source image: cpp_profiler_tracy_start.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/profiling/img/cpp_profiler_tracy_start.webp)


Press "connect". This will ensure tracy makes a connection immediately when
the game launches. If you forget to press "connect", Tracy will store system
events in RAM, which can quickly blow up your memory usage (see the
`TRACY_ON_DEMAND` documentation).

Now, export your game using the release templates you built above, and run it.
As soon as both are running, and you have pressed the "Connect" button in
Tracy, you'll see data coming in:


[Source image: cpp_profiler_tracy_recording.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/profiling/img/cpp_profiler_tracy_recording.webp)


When you think you've gathered enough data, press the "Stop" button. If you
clicked somewhere and the box with the "Stop" button disappeared, you can
click the top-left most icon to bring it back.


## Examining the trace


Here are some of the basic controls:

- Zoom in/out with the mouse wheel
- Right click and drag to move forward/backward on the timeline
- In the top bar, click the left and right arrow buttons by "Frames" to move a single frame on the timeline

To learn more, see the
[Tracy manual](https://github.com/wolfpld/tracy/releases/latest/download/tracy.pdf).

Related: [Development hub](../../../../Topic%20Hubs/Development.md) · [Library index](../../../../INDEX.md)
