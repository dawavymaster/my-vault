---
title: "Crashes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: troubleshooting/crash.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/crash.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/crash.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Crashes

Section anchor. ^rst-77d6f7e28b13a0a6

The most common causes of Blender crashes:

- Running out of memory.
- Issues with graphics hardware or drivers.
- Bugs in Blender.

Firstly, you may be able to recover your work with [Auto Save](recover.md#^rst-050ed6c1adc7291f).

To prevent the problem from happening again, you can check that the graphics drivers are up to date
([troubleshooting-gpu-index](gpu/index.md#^rst-56318a1d6a6985c8)), upgrade your machine's hardware (the RAM or graphics card), and disable some
options that are more memory intensive:

- Reduce undo steps **Preferences → System → Memory & Limits → Undo Steps**.
- Using multisample anti-aliasing also increases the memory usage and makes the display slower.
- On Linux, the Window Manager (KDE and Gnome for example) may be using hardware accelerated effects (e.g. window
shadows and transparency) that are using up the memory that Blender needs. Try disabling the desktop effects or
switch to a lightweight Window Manager.

To check memory usage by Blender:

- On Windows, use Task Manager and sort by Memory.
- On macOS, use Activity Monitor.app and open Memory tab. Alternatively, run `top -o MEM`.
- On Linux, run [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/crash.rst).

In more extreme cases, you may want to consider reinstalling your operating system. Windows especially tends to build
up latent issues due to successive updates and program leftovers.

## Crash Log

Section anchor. ^rst-1d65fef15226fbf3

When Blender crashes, it writes out a text file which contains information that may help identify the cause of the
crash. Usually, this file is written in the [temp-dir](../advanced/blender_directory_layout.md#^rst-9b4f84683b24b892) directory.

This file contains a log of tools used up until the crash as well as some other debug information. When reporting bugs
about crashes it can be helpful to attach this file to your reports, especially when others are unable to reproduce
the crash.

### Windows

Section anchor. ^rst-2698d31f684cae41

On a crash, a file is written based on the name of the currently loaded blend-file, so `test.blend` will create a
file called `test.crash.txt`.

Batch scripts are provided in Blender installation directory which may be run to obtain the Blender debug log and
system info text files:

- `blender_debug_log.cmd` is used in most cases.
- `blender_debug_gpu.cmd` and `blender_debug_gpu_workaround.cmd` log GPU-related errors.
- `blender_factory_startup.cmd` starts Blender with default settings which is recommended for debugging.

If the crash happens in Blender module, stack trace is also written to a file named `blender.crash.txt`.
The path to that file can be found at the end of `blender_debug_out.txt` file.

### macOS

Section anchor. ^rst-d6d39f3a96807241

After a crash, the macOS Crash Reporter shows a window with backtrace after some time, or when Blender is opened
again. Copy the text in the crash report and save it in a text file. That file should be attached to the bug report
while following other bug reporting guidelines.

Some `.crash` files can also be found in [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/crash.rst) with the name of format:
`Blender_YYYY-MM-DD-HHMMSS_MACNAME.crash`. If a report is present corresponding to the time of crash, that file can
also provide hints about cause of the crash. Alternatively, Console.app can be used to navigate all "User Reports"
(see sidebar in the app).

### Linux

Section anchor. ^rst-05281fceeabbd903

After a crash, a file named `blender.crash.txt` is written to the `/tmp` directory.

**Note**
More logs can be obtained by running Blender from Command Line and using `--factory-startup --debug-all` flags.
See [command_line-launch-index](../advanced/command_line/launch/index.md#^rst-acabb9b59f51ebb3) and [command_line-args](../advanced/command_line/arguments.md#^rst-ec7688a441fce5a4).

## Attaching to a Bug Report

Section anchor. ^rst-be70bd7d84245b86

Crash files should be attached when you are [Reporting a Bug](report_bug.md).

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/crash.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/troubleshooting/crash.html)
