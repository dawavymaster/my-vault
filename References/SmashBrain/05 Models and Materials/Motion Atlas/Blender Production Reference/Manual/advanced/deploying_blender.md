---
title: "Deploying Blender in Production"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/deploying_blender.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/deploying_blender.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/deploying_blender.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `deploying-blender`. ^rst-5021c4ce5c2f884c

# Deploying Blender in Production

Section anchor. ^rst-b205d06561147d94

This page contains tips for setting up Blender in environments
such as animation studios and schools.

These environments often have special requirements regarding
security, automated deployment and customization.

## Installing Blender

Section anchor. ^rst-5bcedf80e86d7bf7

Blender downloads can be extracted to any directory on the system, as
a self contained installation. Multiple Blender versions can
co-exist on the same system, and deployment can be automated using
standard file management tools.

New Blender versions may add, remove or change functionality that
affects the results of production files. For a given project, it is
advisable to use a single LTS (Long-Term-Support) version
of Blender. LTS versions receive bug fixes for two years.

## Working Offline

Section anchor. ^rst-5299dae4e582d578

For security or other reasons, workstation may not have internet access.

By default Blender does not access the internet, however this can be
enabled in the System preferences with the
[Online Access](../editors/preferences/system.md#^rst-e177e3b50a093412) option.

Working offline can be enforced by running with the `--offline-mode`
[command line argument](command_line/arguments.md#^rst-aab4352136109744). Users
will then be unable to enable online access in the preferences.

**Note**
Add-ons that follow this setting will only connect to the internet if enabled.
However, Blender cannot prevent third-party add-ons from violating this rule.

Reference anchor: `deploying-blender-bundling`. ^rst-4f72be26a657147f

## Bundling Extensions

Section anchor. ^rst-7cb99b765faae0e4

When working offline or in a more controlled environment, it may be useful
to provide a set of extensions to all users. For this there is a default
read-only System repository. This repository could be located on a
read-only network drive or in a system directory.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/advanced_deploying-blender_system-extensions.png).
System repository

The `$BLENDER_SYSTEM_EXTENSIONS`
[environment variable](command_line/arguments.md#^rst-4711bc2326feead5)
controls the default location. This should point to a directory, within
which a `system` directory should exist.

Extensions packages should be extracted in this `system` directory,
with a resulting path like this:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/deploying_blender.rst#L69).

In the Extensions preferences, it's possible to manually set a custom
directory for the default System repository, or to create multiple
repositories.

## Bundling Scripts

Section anchor. ^rst-04a8b51726c390c3

Besides extensions, it's possible to bundle scripts for presets,
application templates, legacy add-ons, as well as scripts run on startup.

Script directories can be manually added in the File Paths preferences.
`$BLENDER_SYSTEM_SCRIPTS` can also be used to add script directories
without modifying the preferences.

Script directories are expected to contain specific subdirectories
like `presets`, `addons` and `startup` for different types of
scripts. See [blender-directory-path-layout](blender_directory_layout.md#^rst-c5d25f2d3adbe206) for a complete list.

### Startup Scripts

Section anchor. ^rst-25b90bc53baeeba2

The Blender Python API can be used to customize Blender. This includes
changing preferences, changing the startup file and adding UI elements.

For example, a script can enable add-ons for every user.

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/deploying_blender.rst#L101).

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/deploying_blender.rst#L105).

### Application Templates

Section anchor. ^rst-b9a945fb6363be3c

[app_templates](app_templates.md#^rst-22911d5f3fb17f9f) can be used to set up Blender for particular
tasks or projects, separate from the default configuration. When
creating a new file the user can choose the template.

The files are expected to be placed in the system script directories like this:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/deploying_blender.rst#L127).

### Legacy Add-ons

Section anchor. ^rst-f54c1c2b50987c5a

Add-ons that have not been converted to become an extension yet need
to be placed in the `addons` script directory.

For example, an add-on could be located at:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/deploying_blender.rst#L141).

## Splash Screen

Section anchor. ^rst-0a16d2b10ed2c7fc

When Blender is configured for a particular studio or a project, it can be
helpful to customize the splash screen so artists know which version they
are running.

The `BLENDER_CUSTOM_SPLASH` [environment variable](command_line/arguments.md#^rst-4711bc2326feead5)
replaces the entire splash image, while `BLENDER_CUSTOM_SPLASH_BANNER`
only overlays a banner.

## VFX Platform

Section anchor. ^rst-2295c181ffb2c077

Blender follows the [VFX reference platform ](https://vfxplatform.com),
which means it is able to run on the same systems as other VFX software
and exchange image, volume and scene files with them.

### Python Version

Section anchor. ^rst-73010e7fa0fa58ca

Blender and the [bpy module ](https://pypi.org/project/bpy/) are only compatible
with a single Python version. This makes it possible for add-ons and VFX software
in general to only have to target a single Python version.

Blender bundles a complete Python installation and does not interact with the
system Python by default. This can be changed with the `--python-use-system-env`
[command line argument](command_line/arguments.md#^rst-661353bc03611b5e), if care is
taken to set up a compatible Python version.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/deploying_blender.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/deploying_blender.html)
