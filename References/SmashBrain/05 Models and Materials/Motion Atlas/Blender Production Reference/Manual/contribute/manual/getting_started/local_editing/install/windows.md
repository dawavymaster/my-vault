---
title: "Installation on Windows"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: contribute/manual/getting_started/local_editing/install/windows.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/windows.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/windows.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

> Source syntax-highlighting declaration retained as metadata: sh
# Installation on Windows

Section anchor. ^rst-e6f927e36d5c2038

This guide covers the following topics:

1. [Installing Python](windows.md#^rst-40d7b9a760ff5272) (used to "convert" the source files to HTML)
1. [Installing Git and Downloading the Repository](windows.md#^rst-c56c86c467ef6c13)
1. [Setting up the Build Environment](windows.md#^rst-5242cc97389e3d7d)

## Installing Python

Section anchor. ^rst-40d7b9a760ff5272

1. Download the [Python installation package ](https://www.python.org/downloads/) for Windows. In this guide version
    3.9.x is used.
1. Install Python with the installation wizard. Please make sure that you enable the "Add Python to PATH" option:

    > **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/about_contribute_install_windows_installer.png).
    The option must be enabled so you can build the manual with the make script.

    All other settings can remain as set by default.

## Installing Git and Downloading the Repository

Section anchor. ^rst-c56c86c467ef6c13

In this guide, we will use the official Git client, though any Git client will do.

1. Download and install [Git ](https://git-scm.com/download/win) for Windows.
1. Simply check out the Blender Manual's repository using:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/windows.rst#L35).

1. The repository will now be downloaded which may take a few minutes depending on your internet connection.

**Note**
This process can be completed using a graphical Git client, in that case you will just use the repository address
in the URL field provided by your client:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/windows.rst#L46).

## Setting up the Build Environment

Section anchor. ^rst-5242cc97389e3d7d

- Open a Terminal window.
- Enter the `blender-manual` folder which was just added by [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/windows.rst):
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/windows.rst#L55).

- Install dependencies:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/windows.rst#L59).

- If all goes well, you should see the following message when it is finished:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/windows.rst#L63).

During setup, some warnings may be shown, but do not worry about them. However, if any errors occur, they may cause
some problems.

**Note**
Every now and then you need to re-run this command, to make sure dependencies are up to date.

**Tip**
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/windows.rst) automatically creates a virtual environment using these commands:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/windows.rst#L76).

This avoids interfering with the system Python installation, following [PEP 668 ](https://peps.python.org/pep-0668/)

The Sphinx command is available at:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/windows.rst#L83).

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/windows.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/contribute/manual/getting_started/local_editing/install/windows.html)
