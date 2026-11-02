---
title: "Command Line Arguments"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/command_line/arguments.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst#L1).

Reference anchor: `command_line-args`. ^rst-ec7688a441fce5a4

# Command Line Arguments

Section anchor. ^rst-bab3e398015a015e

| Blender development snapshot
| Usage: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst)

Reference anchor: `command-line-args-render-options`. ^rst-3139bd363f854ae1

## Render Options

Section anchor. ^rst-41b52d2a6eaee834

**`-b`, `--background`**
Run in background (often used for UI-less rendering).

The audio device is disabled in background-mode by default
and can be re-enabled by passing in `-setaudio Default` afterwards.

**`-a`, `--render-anim`**
Render frames from start to end (inclusive).

**`-S`, `--scene` `<name>`**
Set the active scene `<name>` for rendering.

**`-f`, `--render-frame` `<frame>`**
Render frame `<frame>` and save it.

  * `+<frame>` start frame relative, `-<frame>` end frame relative.
  * A comma separated list of frames can also be used (no spaces).
  * A range of frames can be expressed using `..` separator between the first and last frames (inclusive).

**`-s`, `--frame-start` `<frame>`**
Set start to frame `<frame>`, supports +/- for relative frames too.

**`-e`, `--frame-end` `<frame>`**
Set end to frame `<frame>`, supports +/- for relative frames too.

**`-j`, `--frame-jump` `<frames>`**
Set number of frames to step forward after each rendered frame.

**`-o`, `--render-output` `<path>`**
Set the render path and file name.
Use `//` at the start of the path to render relative to the blend-file.

You can use path templating features such as [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst) in the path.
See Blender's documentation on path templates for more details.

The `#` characters are replaced by the frame number, and used to define zero padding.

  * `animation_##_test.png` becomes `animation_01_test.png`
  * `test-######.png` becomes `test-000001.png`

When the filename does not contain `#`, the suffix `####` is added to the filename.

The frame number will be added at the end of the filename, eg:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst#L65).

`//render_` becomes `//render_####`, writing frames as `//render_0001.png`

**`-E`, `--engine` `<engine>`**
Specify the render engine.
Use `-E help` to list available engines.

**`-t`, `--threads` `<threads>`**
Use amount of `<threads>` for rendering and other operations
[1-1024], 0 to use the system's processor count.

Reference anchor: `command-line-args-cycles-render-options`. ^rst-3c9b9d523982d8a2

## Cycles Render Options

Section anchor. ^rst-010187705e3efa2e

Cycles add-on options must be specified following a double dash.

**`--cycles-device` `<device>`**
Set the device used for rendering.
Valid options are: `CPU` `CUDA` `OPTIX` `HIP` `ONEAPI` `METAL`.

Append +CPU to a GPU device to render on both CPU and GPU.

Example:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst#L94).

**`--cycles-print-stats`**
Log statistics about render memory and time usage.

Reference anchor: `command-line-args-format-options`. ^rst-8e480964f9925291

## Format Options

Section anchor. ^rst-b02afae5d5a29f76

**`-F`, `--render-format` `<format>`**
Set the render format.
Valid options are:
`TGA` `RAWTGA` `JPEG` `IRIS` `PNG` `BMP` `HDR` `TIFF`.

Formats that can be compiled into Blender, not available on all systems:
`OPEN_EXR` `OPEN_EXR_MULTILAYER` `FFMPEG` `CINEON` `DPX` `JP2` `WEBP`.

**`-x`, `--use-extension` `<bool>`**
Set option to add the file extension to the end of the file.

Reference anchor: `command-line-args-animation-playback-options`. ^rst-88256c8be4b60ed6

## Animation Playback Options

Section anchor. ^rst-e826dd57cac6fcb4

**`-a` `<options>` [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst)**
Instead of showing Blender's user interface, this runs Blender as an animation player,
to view movies and image sequences rendered in Blender (ignored if `-b` is set).

Playback Arguments:

**`-p` `<sx>` `<sy>`**
Open with lower left corner at `<sx>`, `<sy>`.
**`-m`**
Read from disk (Do not buffer).
**`-f` `<fps>` `<fps_base>`**
Specify FPS to start with.
**`-j` `<frame>`**
Set frame step to `<frame>`.
**`-s` `<frame>`**
Play from `<frame>`.
**`-e` `<frame>`**
Play until `<frame>`.
**`-c` `<cache_memory>`**
Amount of memory in megabytes to allow for caching images during playback.
Zero disables (clamping to a fixed number of frames instead).

Reference anchor: `command-line-args-window-options`. ^rst-39d728cfae124da1

## Window Options

Section anchor. ^rst-86b3a9ec14cc72ff

**`-w`, `--window-border`**
Force opening with borders, in a normal (non maximized) state.

**`-M`, `--window-maximized`**
Force opening maximized.

**`-W`, `--window-fullscreen`**
Force opening full-screen.

**`-p`, `--window-geometry` `<sx>` `<sy>` `<w>` `<h>`**
Open with lower left corner at `<sx>`, `<sy>` and width and height as `<w>`, `<h>`.

**`-con`, `--start-console`**
Start with the console window open (ignored if `-b` is set), (Windows only).

**`--no-native-pixels`**
Do not use native pixel size, for high resolution displays (MacBook `Retina`).

**`--no-window-frame`**
Disable all window decorations (Linux only).

**`--no-window-focus`**
Open behind other windows and without taking focus.

Reference anchor: `command-line-args-python-options`. ^rst-661353bc03611b5e

## Python Options

Section anchor. ^rst-c7884fa690b73e1f

**`-y`, `--enable-autoexec`**
Enable automatic Python script execution.

**`-Y`, `--disable-autoexec`**
Disable automatic Python script execution (Python-drivers & startup scripts), (default).

**`-P`, `--python` `<filepath>`**
Run the given Python script file.

**`--python-text` `<name>`**
Run the given Python script text block.

**`--python-expr` `<expression>`**
Run the given expression as a Python script.

The expression may be a complete multi-line script;
you are limited only by the platform's maximum argument length.

**`--python-console`**
Run Blender with an interactive console.

**`--python-exit-code` `<code>`**
Set the exit-code in [0..255] to exit if a Python exception is raised
(only for scripts executed from the command line), zero disables.

**`--python-use-system-env`**
Allow Python to use system environment variables such as `PYTHONPATH`.
This also enables user environment, see: `--python-use-user-env`.

**`--python-use-user-env`**
Allow Python to use user's site-packages directory.
This disables full isolation for the Python environment.

**`--addons` [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst)**
Comma separated list (no spaces) of add-ons to enable in addition to any default add-ons.

Reference anchor: `command-line-args-network-options`. ^rst-aab4352136109744

## Network Options

Section anchor. ^rst-c574481857337b48

**`--online-mode`**
Allow internet access, overriding the preference.

**`--offline-mode`**
Disallow internet access, overriding the preference.

Reference anchor: `command-line-args-logging-options`. ^rst-7dc882c9946907ef

## Logging Options

Section anchor. ^rst-a41c66958a7ec3d8

**`--log` `<match>`**
Enable logging categories, taking a single comma separated argument.

`--log "*"`: everything
`--log "event"`:  every category starting with `event`.
`--log "render,cycles"`: both render and cycles messages.
`--log "*mesh*"`: every category containing `mesh` sub-string.
`--log "*,^operator"`: everything except operators, with `^prefix` to exclude.

**`--log-level` `<level>`**
Set the logging verbosity level.

fatal: Fatal errors only
error: Errors only
warning: Warnings
info: Information about devices, files, configuration, operations
debug: Verbose messages for developers
trace: Very verbose code execution tracing

**`--log-show-memory`**
Show memory usage for each log message.

**`--log-show-source`**
Show source file and function name in output.

**`--log-show-backtrace`**
Show a back trace for each log message (debug builds only).

**`--log-file` `<filepath>`**
Set a file to output the log to.

**`--log-list-categories`**
List all available logging categories for `--log`, and exit.

Reference anchor: `command-line-args-debug-options`. ^rst-4d2ae5a16159a2d0

## Debug Options

Section anchor. ^rst-9c22f4076c082bf5

**`-d`, `--debug`**
Turn debugging on.

  * Enables memory error detection
  * Disables mouse grab (to interact with a debugger in some cases)
  * Keeps Python's `sys.stdin` rather than setting it to None

**`--debug-value` `<value>`**
Set debug value of `<value>` on startup.

**`--debug-events`**
Enable debug messages for the event system.

**`--debug-handlers`**
Enable debug messages for event handling.

**`--debug-libmv`**
Enable debug messages from libmv library.

**`--debug-memory`**
Enable fully guarded memory allocation and debugging.

**`--debug-jobs`**
Enable time profiling for background jobs.

**`--debug-python`**
Enable debug messages for Python.

**`--debug-depsgraph`**
Enable all debug messages from dependency graph.

**`--debug-depsgraph-eval`**
Enable debug messages from dependency graph related on evaluation.

**`--debug-depsgraph-build`**
Enable debug messages from dependency graph related on graph construction.

**`--debug-depsgraph-tag`**
Enable debug messages from dependency graph related on tagging.

**`--debug-depsgraph-no-threads`**
Switch dependency graph to a single threaded evaluation.

**`--debug-depsgraph-time`**
Enable debug messages from dependency graph related on timing.

**`--debug-depsgraph-pretty`**
Enable colors for dependency graph debug messages.

**`--debug-depsgraph-uid`**
Verify validity of session-wide identifiers assigned to ID data-blocks.

**`--debug-ghost`**
Enable debug messages for Ghost (Linux only).

**`--debug-wintab`**
Enable debug messages for Wintab.

**`--debug-gpu`**
Enable GPU debug context and information for OpenGL 4.3+.

**`--debug-gpu-force-workarounds`**
Enable workarounds for typical GPU issues and disable all GPU extensions.

**`--debug-gpu-compile-shaders`**
Compile all statically defined shaders to test platform compatibility.

**`--debug-gpu-shader-debug-info`**
Enable shader debug info generation (Vulkan only).

**`--debug-gpu-scope-capture`**
Capture the GPU commands issued inside the given scope name.

**`--debug-gpu-shader-source`**
Save the compiled GPU shader source code for the given shader name.
The given name can contain leading or trailing wildcard "*" to match multiple shaders.
Files are saved in the current working directory inside a directory named "Shaders".

**`--debug-gpu-shader-no-preprocessor`**
Skip preprocessor pass and rely on driver or shader compiler preprocessor instead.
Also disable dead code elimination.

**`--debug-gpu-shader-no-dce`**
Skip dead code elimination pass.

**`--debug-gpu-no-texture-pool`**
Disable memory aliasing optimizations in the GPU texture pool.

**`--debug-gpu-backend-no-fallback`**
Fail instead of falling back to another GPU backend when the selected one is not supported. Skips the GPU backend support check.

**`--debug-gpu-renderdoc`**
Enable RenderDoc integration for GPU frame grabbing and debugging.

**`--debug-gpu-vulkan-local-read`**
Force Vulkan dynamic rendering local read when supported by device.

**`--debug-wm`**
Enable debug messages for the window manager, shows all operators in search, shows keymap errors.

**`--debug-xr`**
Enable debug messages for virtual reality contexts.
Enables the OpenXR API validation layer, (OpenXR) debug messages and general information prints.

**`--debug-xr-time`**
Enable debug messages for virtual reality frame rendering times.

**`--debug-all`**
Enable all debug messages.

**`--debug-io`**
Enable debug messages for I/O.

**`--debug-fpe`**
Enable floating-point exceptions.

**`--debug-exit-on-error`**
Immediately exit when internal errors are detected.

**`--debug-freestyle`**
Enable debug messages for Freestyle.

**`--console-crash-handler`**
Use the console to report crashes.

**`--disable-crash-handler`**
Disable the crash handler.

**`--disable-abort-handler`**
Disable the abort handler.

**`--verbose` `<verbose>`**
Set the logging verbosity level for debug messages that support it.

**`-q`, `--quiet`**
Suppress status printing (warnings & errors are still printed).

Reference anchor: `command-line-args-gpu-options`. ^rst-d8a9df5d76ea8f2e

## GPU Options

Section anchor. ^rst-fb5b31753889e54d

**`--gpu-backend`**
Force to use a specific GPU backend. Valid options: `vulkan`,  `metal`,  `opengl`.

**`--gpu-device` `<device>`**
Select a specific GPU device, overriding the GPU device from user preferences for this
run only. Accepted forms:

  * `<vendor-hex>/<device-hex>/<index-hex>` (matches the identifier used in user
preferences, with vendor PCI ID, device PCI ID and enumeration index all hex-encoded).
  * ``<index>`` (no slashes) picks the Nth supported device by enumeration order, decimal.
  * `help` prints supported Vulkan devices and exits.

Only used with the Vulkan backend. Other backends print a warning and ignore this option.
If the requested Vulkan device is unavailable, Blender falls back to the saved GPU
preference unless `--gpu-device-no-fallback` is also set.

**`--gpu-device-no-fallback`**
Fail instead of falling back when `--gpu-device` does not match a usable Vulkan device.

**`--gpu-vsync`**
Set the VSync.
Valid options are: `on`, `off` & `auto` for adaptive sync.

  * The default settings depend on the GPU driver.
  * Disabling VSync can be useful for testing performance.
  * `auto` is only supported by the OpenGL backend.

**`--gpu-compilation-subprocesses`**
Override the Max Compilation Subprocesses setting (OpenGL only).

**`--profile-gpu`**
Enable CPU & GPU performance profiling for GPU debug groups
(Outputs a profile.json file in the Trace Event Format to the current directory)

Reference anchor: `command-line-args-misc-options`. ^rst-eeba78be44307d98

## Misc Options

Section anchor. ^rst-05afaf0bdc15d6f3

**`--open-last`**
Open the most recently opened blend file, instead of the default startup file.

**`--app-template` `<template>`**
Set the application template (matching the directory name), use `default` for none.

**`-X`, `--factory-startup`**
Skip reading the `startup.blend` in the user's home directory.

**`--enable-event-simulate`**
Enable event simulation testing feature [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst).

**`--env-system-datafiles`**
Set the `BLENDER_SYSTEM_DATAFILES` environment variable.

**`--env-system-scripts`**
Set the `BLENDER_SYSTEM_SCRIPTS` environment variable.

**`--env-system-extensions`**
Set the `BLENDER_SYSTEM_EXTENSIONS` environment variable.

**`--env-system-python`**
Set the `BLENDER_SYSTEM_PYTHON` environment variable.

**`-noaudio`**
Force sound system to None.

**`-setaudio`**
Force sound system to a specific device.
`None` `Default` `SDL` `OpenAL` `CoreAudio` `JACK` `PulseAudio` `WASAPI`.

**`-c`, `--command` `<command>`**
Run a command which consumes all remaining arguments.
Use `-c help` to list all other commands.
Pass `--help` after the command to see its help text.

This implies `--background` mode.

**`-h`, `--help`**
Print this help text and exit.

**`/?`**
Print this help text and exit (Windows only).

**`-r`, `--register`**
Register blend-file extension for current user, then exit (Windows & Linux only).

**`--register-allusers`**
Register blend-file extension for all users, then exit (Windows & Linux only).

**`--unregister`**
Unregister blend-file extension for current user, then exit (Windows & Linux only).

**`--unregister-allusers`**
Unregister blend-file extension for all users, then exit (Windows & Linux only).

**`--qos` `<level>`**
Set the Quality of Service (QoS) mode for hybrid CPU architectures (Windows only).

default: Uses the default behavior of the OS.
high: Always makes use of performance cores.
eco: Schedules Blender threads exclusively to efficiency cores.

**`-v`, `--version`**
Print Blender version and exit.

**`--`**
End option processing, following arguments passed unchanged. Access via Python's `sys.argv`.

Reference anchor: `command-line-args-other-options`. ^rst-1c5b0cd4961be80e

## Other Options

Section anchor. ^rst-c0fe737e2bc6419e

**`--disable-depsgraph-on-file-load`**
Background mode: Do not systematically build and evaluate ViewLayers' dependency graphs
when loading a blend-file in background mode (`-b` or `-c` options).

Scripts requiring evaluated data then need to explicitly ensure that
an evaluated depsgraph is available
(e.g. by calling [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst)).

NOTE: this is a temporary option, in the future depsgraph will never be
automatically generated on file load in background mode.

**`--disable-liboverride-auto-resync`**
Do not perform library override automatic resync when loading a new blend-file.

NOTE: this is an alternative way to get the same effect as when setting the
`No Override Auto Resync` User Preferences Debug option.

**`--debug-ffmpeg`**
Enable debug messages from FFmpeg video input and output.

**`--debug-cycles`**
Enable debug messages from Cycles.

Reference anchor: `command-line-args-argument-parsing`. ^rst-88ae2b4634352455

## Argument Parsing

Section anchor. ^rst-e685b627ed6c6edd

Arguments must be separated by white space, eg:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst#L572).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst#L576).

Reference anchor: `command-line-args-argument-order`. ^rst-b179b63ed79eae55

## Argument Order

Section anchor. ^rst-15e99b53d32628e9

Arguments are executed in the order they are given. eg:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst#L585).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst#L589).

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst#L591).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst#L595).

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst#L597).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst#L601).

Reference anchor: `command-line-args-environment-variables`. ^rst-4711bc2326feead5

## Environment Variables

Section anchor. ^rst-b4051e3f60ee1949

- :BLENDER_USER_RESOURCES:  Replace default directory of all user files.
Other `BLENDER_USER_*` variables override when set.
- :BLENDER_USER_CONFIG:     Directory for user configuration files.
- :BLENDER_USER_SCRIPTS:    Directory for user scripts.
- :BLENDER_USER_EXTENSIONS: Directory for user extensions.
- :BLENDER_USER_DATAFILES:  Directory for user data files (icons, translations, ..).

- :BLENDER_SYSTEM_RESOURCES:  Replace default directory of all bundled resource files.
- :BLENDER_SYSTEM_SCRIPTS:    Directories to add extra scripts.
- :BLENDER_SYSTEM_EXTENSIONS: Directory for system extensions repository.
- :BLENDER_SYSTEM_DATAFILES:  Directory to replace bundled datafiles.
- :BLENDER_SYSTEM_PYTHON:     Directory to replace bundled Python libraries.
- :BLENDER_CUSTOM_SPLASH:     Full path to an image that replaces the splash screen.
- :BLENDER_CUSTOM_SPLASH_BANNER: Full path to an image to overlay on the splash screen.
- :BLENDER_OCIO:              Path to override the OpenColorIO configuration file.
If not set, the `OCIO` environment variable is used.
- :SPNAV_SOCKET:              The socket path to connect to the 3D-mouse daemon (Unix only).
- :TEMP:                      Store temporary files here (MS-Windows).
- :TMPDIR:                    Store temporary files here (UNIX Systems).
The path must reference an existing directory or it will be ignored.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/arguments.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/command_line/arguments.html)
