---
title: "Rendering From The Command Line"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/command_line/render.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/render.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/render.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `command_line-render`. ^rst-2bbdd0b986c1b42e

# Rendering From The Command Line

Section anchor. ^rst-7efd3ca539b0fa19

In some situations we want to increase the render speed,
access Blender remotely to render something or build scripts that use the command line.

One advantage of using the command line is that we do not need a graphical display
(no need for X server on Linux for example)
and consequently we can render via a remote shell (typically SSH).

- See [Command Line Arguments](arguments.md)
for a full list of arguments
(for example to specify which scene to render, the end frame number, etc.), or simply run:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/render.rst#L18).

- See [Command Line Launching](launch/index.md#^rst-acabb9b59f51ebb3)
for specific instructions on launching Blender from the command line.

**Note**
Arguments are executed in the order they are given!

The following command will not work, since the output and extension are set after Blender is told to render:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/render.rst#L31).

The following command will behave as expected:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/render.rst#L37).

**Always** position `-f` or `-a` as the last arguments.

## Single Image

Section anchor. ^rst-2f33e1c7189a8fd3

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/render.rst#L47).

**`-b`**
Render in the background (without UI).
**`file.blend`**
Path to the blend-file to render.
**`-f 10`**
Render only the 10th frame.

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/render.rst#L58).

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/render.rst)**
Path of where to save the rendered image, using five padded zeros for the frame number.
**`-F OPEN_EXR`**
Override the image format specified in the blend-file and save to an OpenEXR image.
**`-f -2`**
Render only the second last frame.

**Warning**
Arguments are case sensitive! `-F` and `-f` are not the same.

## Animation

Section anchor. ^rst-70814b991a478b6a

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/render.rst#L77).

**`-a`**
Render the whole animation using all the settings saved in the blend-file.

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/render.rst#L84).

**`-E CYCLES`**
Use the "Cycles Render" engine.
For a list of available render engines, run [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/render.rst).
**`-s 10 -e 500`**
Set the start frame to `10` and the end frame to `500`.
**`-t 2`**
Use only two threads.

## Cycles

Section anchor. ^rst-7dde0d37a4dcbeb6

In addition to the options above, which apply to all render engines,
Cycles has additional options to further control its behavior.
See [Cycles Render Options](arguments.md#^rst-3c9b9d523982d8a2)

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/render.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/command_line/render.html)
