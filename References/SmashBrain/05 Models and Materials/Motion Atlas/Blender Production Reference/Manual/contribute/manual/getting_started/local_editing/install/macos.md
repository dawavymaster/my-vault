---
title: "Installation on macOS"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: contribute/manual/getting_started/local_editing/install/macos.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/macos.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/macos.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

> Source syntax-highlighting declaration retained as metadata: sh
# Installation on macOS

Section anchor. ^rst-e29ee7a99b4ab2ae

This guide covers the following topics:

1. [Installing Dependencies](macos.md#^rst-e675a20f30637826)
1. [Downloading the Repository](macos.md#^rst-8d38d9ec8832d566)
1. [Setting up the Build Environment](macos.md#^rst-ee7085b05629c363)

**Note**
This guide relies heavily on command-line tools. It assumes you are the least familiar with the macOS Terminal
application.

## Installing Dependencies

Section anchor. ^rst-e675a20f30637826

Install those packages or make sure you have them in your system.

- [PIP ](https://pip.pypa.io/en/latest/installing/)
- [Git ](https://git-scm.com/download/mac)
- [Git LFS ](https://git-lfs.com)

When using [Homebrew ](https://brew.sh), run the following commands in the terminal:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/macos.rst#L29).

## Downloading the Repository

Section anchor. ^rst-8d38d9ec8832d566

Simply check out the Blender Manual's repository using:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/macos.rst#L39).

The repository will now be downloaded which may take a few minutes depending on your internet connection.

## Setting up the Build Environment

Section anchor. ^rst-ee7085b05629c363

- Open a Terminal window.
- Enter the `blender-manual` folder which was just added by [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/macos.rst):
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/macos.rst#L51).

- Install dependencies:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/macos.rst#L55).

**Note**
Every now and then you need to re-run this command, to make sure dependencies are up to date.

**Tip**
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/macos.rst) automatically creates a virtual environment using these commands:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/macos.rst#L65).

This avoids interfering with the system Python installation, following [PEP 668 ](https://peps.python.org/pep-0668/)

The Sphinx command is available at:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/macos.rst#L72).

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/getting_started/local_editing/install/macos.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/contribute/manual/getting_started/local_editing/install/macos.html)
