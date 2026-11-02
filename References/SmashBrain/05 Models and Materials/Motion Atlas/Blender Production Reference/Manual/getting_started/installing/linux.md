---
title: "Installing on Linux"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: getting_started/installing/linux.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Installing on Linux

Section anchor. ^rst-c18cc97010d0991e

Check the [Downloading Blender](index.md) page to find the minimum requirements and the
different versions that are available for Blender (if you have not done so yet).

## Install from blender.org

Section anchor. ^rst-99a15d955b8d21b4

Download the Linux version for your architecture and decompress the file to the desired location (e.g. `~/software`
or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux.rst)).

Blender can now be launched by double-clicking the executable.

When using this method of installation, it is possible to have multiple versions of Blender installed.

For ease of access, you may wish to add a menu entry and create blend-file associations for the file-browser. This can
be done by [Registering Blender](../../editors/preferences/system.md#^rst-692a34642470177a).

To make the installation and configuration fully self-contained, set up a [Portable Installation](../../advanced/blender_directory_layout.md#^rst-907c9ca54ffe8391).

## Install from a Package Manager

Section anchor. ^rst-3a757e84599d436e

Some Linux distributions may have a specific package for Blender in their repositories.

Installing Blender via the distribution's native mechanisms ensures consistency with other packages on the system and
may provide other features (given by the package manager), such as listing of packages, update notifications and
automatic menu configuration. Be aware, though, that the package may be outdated compared to the latest official
release, or not include some features of Blender. For example, some distributions do not build Blender with Cycles GPU
rendering support, for licensing or other reasons.

If there is a specific package for your distribution, you may choose what is preferable and most convenient.
Otherwise, the official binary is available on [blender.org ](https://www.blender.org/download/).

## Install from Snap

Section anchor. ^rst-f9c535352dd586f0

[Snap ](https://snapcraft.io/) is a universal package manager designed to work across a range of distributions.
Assuming snap is already installed, Blender can be installed through snap with:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux.rst#L47).

Installing from this method has a benefit that updates to Blender are automatically installed.
Blender from Snap should have a more consistent distribution than individual package managers.

## Running from the Terminal

Section anchor. ^rst-23edb7db2032d421

See [Launching from the terminal](../../advanced/command_line/launch/linux.md).

## Graphics System (X11 & Wayland)

Section anchor. ^rst-fc9bf017f3c9559f

Blender supports both X11 and Wayland. See [linux-windowing-environment](linux_windowing_environment.md#^rst-6e8029b4bb5ed78a) for details.

## Avoiding Alt-Mouse Conflict

Section anchor. ^rst-95293579344b0f15

Some window managers default to **Alt-LMB** and **Alt-RMB** for moving and resizing windows.

Blender uses these for various operations, notably:

- [Emulate 3 Button Mouse](../../editors/preferences/input.md#^rst-73df7689932a8e71).
- [bpy.ops.mesh.loop_multi_select](../../modeling/meshes/selecting/loops.md#^rst-2b3967af2981567f).
- [Changing multiple properties at once](../../interface/keymap/blender_default.md#^rst-e6ec1d8d2c9703f2).

To access Blender's full feature set, you can change the window manager settings to use the *Meta* key instead (also
called *Super* or *Windows* key):

**Gnome**
Enter the following in a command line (effective at next login):

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux.rst#L83).

**KDE**
**System Settings → Window Management → Window Behavior → Window Actions**,
Switch from 'Alt' to 'Meta' key.

## Updating on Linux

Section anchor. ^rst-0450c8e0d55f2814

On Linux there are two ways to update Blender. This section covers the most common approaches.

### Updating from blender.org

Section anchor. ^rst-a2c9e8fff0a1e127

When an update for Blender is released, it can be downloaded directly from the
[Blender website ](https://www.blender.org/download/) and installed using the steps described in the section
[Install from blender.org](linux.md#^rst-99a15d955b8d21b4).

### Updating with a Package Manager

Section anchor. ^rst-e3fc746fd9e6c677

Many Linux distributions have packages for Blender available, which can be installed using the distribution's package
manager. After installation, Blender can be updated using the same steps as updating any other application.

**See also**
The Splash screen [Defaults](../configuration/defaults.md) page for information about importing settings from
previous Blender versions and other quick settings.

## Known Limitations

Section anchor. ^rst-1454918c55d71412

### Archive Extraction

Section anchor. ^rst-0e7f45ff2dd03be5

Extracting Blender's archive using **7-zip** is not supported. TAR must be used instead. For more details, see issue
[#104070 ](https://projects.blender.org/blender/blender/issues/104070#issuecomment-1276521).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/getting_started/installing/linux.html)
