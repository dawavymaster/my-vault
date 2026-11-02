---
title: "Installing on Windows"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: getting_started/installing/windows.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/windows.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/windows.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Installing on Windows

Section anchor. ^rst-9e577e4e06b3083b

Check the [Downloading Blender](index.md) page to find the minimum requirements and the
different versions that are available for Blender (if you have not done so yet).

Download the zip-file or Windows Installer File.

**Important**
Blender supports both x64 and arm64 architectures on Windows. Make sure to download a variant that is compatible
with your CPU's architecture.

## Install from Windows Installer File

Section anchor. ^rst-bd3a6a07a0fb7607

The Windows installer will let you choose an installation folder, and will create an entry in the start menu as well
as associate blend-files with Blender. It requires administrator rights.

## Install from Zip

Section anchor. ^rst-d7cc723d04e20e9e

When choosing the zip-file, you have to manually extract Blender to the desired folder, where you can double-click the
executable to run Blender.

No start menu item will be created and no blend-file association will be registered,
but there is also no need for administrator rights. You can register the file association
manually by clicking [Register](../../editors/preferences/system.md#^rst-692a34642470177a) on the System tab of the
[Preferences](../../editors/preferences/system.md). Alternatively, you can run [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/windows.rst)
from the [Command Line](../../advanced/command_line/arguments.md).

To make the installation and configuration fully self-contained, set up a
[Portable Installation](../../advanced/blender_directory_layout.md#^rst-907c9ca54ffe8391).

## Install from Microsoft Store

Section anchor. ^rst-dc0d52ed70900400

Blender can be installed from the Microsoft Store by searching for Blender in the Microsoft Store and installing it.

After installation, Blender can now be launched from the Windows Start menu.

## Updating on Windows

Section anchor. ^rst-d78893e4f9241da6

On Windows there are a few ways to update Blender. This section covers the most common approaches.

### Updating from a Windows Installer File

Section anchor. ^rst-6aa33341e0629a8d

When an update for Blender is released, it can be downloaded directly from the
[Blender website ](https://www.blender.org/download/). The Windows installer can then be run to install the updated
version of Blender. To remove a previously installed version of Blender, use Windows settings or control panel to
uninstall the desired version.

### Updating from a Zip

Section anchor. ^rst-6868fe06437d3258

When an update for Blender is released, it can be downloaded directly from the
[Blender website ](https://www.blender.org/download/) and extracted to the desired folder, where you can
double-click the executable to run Blender. For more information on creating a portable version of Blender, see the
section [Install from Zip](windows.md#^rst-d7cc723d04e20e9e).

Note, you do not have to overwrite your existing Blender installation. It's perfectly possible to have multiple
versions installed side by side.

### Updating from the Microsoft Store

Section anchor. ^rst-0f7b07dee42a0224

When an update for Blender is available on the Microsoft Store, it will be downloaded and installed automatically.

**See also**
The Splash screen [Defaults](../configuration/defaults.md) page for information about importing settings from
previous Blender versions and other quick settings.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/windows.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/getting_started/installing/windows.html)
