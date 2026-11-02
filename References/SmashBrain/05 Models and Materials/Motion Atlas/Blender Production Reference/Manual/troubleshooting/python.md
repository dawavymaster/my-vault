---
title: "Python Errors"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: troubleshooting/python.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/python.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/python.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Python Errors

Section anchor. ^rst-a549c6c6e1111bfa

## Precompiled Libraries

Section anchor. ^rst-4d285d476e9825e3

While not common practice, Python add-ons can be distributed with their own precompiled libraries. Unlike regular
Python scripts, these are not portable between different platforms.

It is possible the library is incompatible with your Blender installation (attempting to load a library built for a
different version of Python, or loading a 32-bit library on a 64-bit system).

If the add-on contains `.pyd` or `.so` files, check that the distribution is compatible with your operating
system.

## Platform Specific

Section anchor. ^rst-2015a29d5e5df341

### Windows

Section anchor. ^rst-921b4fc27148640f

#### Mixed Python Libraries (DLLs)

Section anchor. ^rst-4da383448d3deb0f

If Python is raising errors or you have an add-on that just fails when enabled with an error -- e.g: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/python.rst) -- this may be caused by some inconsistency in the Python libraries. While Blender comes
with its own bundled Python interpreter, duplicate, incompatible libraries can cause problems.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/troubleshooting_python_traceback.png).
A Python traceback.

To find out which Python Library caused the Problem check the error message.

This is normally reported somewhere around the bottom line of the traceback. With the error above you see the problem
is caused while trying to import `_socket`. This corresponds to either a file named `_socket.py` or
`_socket.pyd`.

To help troubleshoot this problem, the following script can be pasted into the Text editor and run to check for
duplicate libraries in your search path.
(The output will show in [Command Line Window](../advanced/command_line/index.md).)

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/python.rst#L46).

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/python.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/troubleshooting/python.html)
