---
title: "Scripting & Security"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/scripting/security.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/security.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/security.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Scripting & Security

Section anchor. ^rst-b4a22768531c934b

The ability to include Python scripts within blend-files is valuable for advanced tasks
such as rigging and automation. However, it poses a security risk since
Python does not restrict what a script can do.
Therefore, you should only run scripts from sources you know and trust.
Automatic execution is disabled by default;
however, some blend-files need this to function properly.

When a blend-file tries to execute a script and is not allowed, a dialog will appear.
In it, you can choose to *Allow Execution* or to *Ignore* the scripts.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/advanced_scripting_security_autorun-scripts-dialog.png).
An Auto-run warning in the Info editor's header.

## Scripts in Blend-Files

Section anchor. ^rst-30a27a6a21b5ef50

### Auto Execution

Section anchor. ^rst-bfd97f3785e3ff48

Here are the different ways blend-files may automatically run scripts.

**Registered Text-Blocks**
A text data-block can have its *Register* option enabled which means it will load on start.
**Animation Drivers**
Python expressions can be used to *Drive* values and are often used in more advanced rigs and animations.

### Manual Execution

Section anchor. ^rst-894e323bdc68932a

There are other ways scripts in a blend-file may execute that require user
interaction (therefore will run even when auto execution is off),
but you should be aware that this is the case since it is not necessarily obvious.

- Running a script in the Text editor.
- Rendering with Freestyle, because Freestyle uses scripts to control line styles.

## Controlling Script Execution

Section anchor. ^rst-604737375cb30740

Blender provides a number of ways to control whether scripts
from a blend-file are allowed to automatically execute.

First, the File Browser has the option **Trusted Source** which you can use on
a case-by-case basis to control auto execution.
Since you may forget to set this,
or may open a file without going through the File Browser,
you can change the default (described next).

### Setting Defaults

Section anchor. ^rst-5b5d85fb71574283

In the Preferences, there is the toggle to
[Auto Run Python Scripts](../../editors/preferences/save_load.md#^rst-9e4523784c26ff4c).
This means the **Trusted Source** option in the File Browser will be enabled by default,
and scripts can run when blend-files are loaded without using the File Browser.
Once enabled you have the option to exclude certain directories;
a typical configuration would be to trust all paths except for the download directory.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_troubleshooting_autorun-user-preference.png).
The Auto Run Python Scripts checkbox.

### Command Line

Section anchor. ^rst-35fb2752cd280e34

You may want to perform batch rendering or some other task from the command line,
running Blender without an interface.
In this case, the Preferences are still used but you may want to override them:

- Enable with `-y` or `--enable-autoexec`
- Disable with `-Y` or `--disable-autoexec`

#### Example

Section anchor. ^rst-b6e7a246004300be

To render an animation in background mode, allowing drivers and other scripts to run:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/security.rst#L90).

**Note**
These command-line arguments can be used to start a regular Blender instance and
will still override the Preferences.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/security.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/scripting/security.html)
