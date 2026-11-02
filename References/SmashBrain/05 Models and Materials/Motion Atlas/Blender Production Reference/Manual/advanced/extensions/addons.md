---
title: "Add-ons"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/extensions/addons.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `extensions-addons`. ^rst-63f39ccd19718960

**Source index terms:** Add-ons Extensions
**Source index terms:** Add-ons
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst#L4).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst#L5).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst#L6).

# Add-ons

Section anchor. ^rst-49c63ac12699cfa6

*Add-ons* let you extend Blender's functionality using Python.
Most of the time you can get add-ons as part of the [Extensions](index.md#^rst-0e839aaabd5cc88f) system.

**Tip**
If the Add-on does not activate when enabled,
check the [Console window](../command_line/index.md#^rst-64df16bba51f5310)
for any errors that may have occurred.

## Internet Access

Section anchor. ^rst-4f78951d6f02ebc4

If the add-on needs to use internet, it must check for the (read-only) property [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst).
This option is controlled by Preferences, which can be overriding via command-line
(`--offline-mode` / `--online-mode`).

For better error messages, you can check also for [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst),
to determine whether users can turn [Allow Online Access](../../editors/preferences/system.md#^rst-e177e3b50a093412)
on the preferences, or not.

**Note**
Add-ons that follow this setting will only connect to the internet if enabled.
However, Blender cannot prevent third-party add-ons from violating this rule.

## Bundle Dependencies

Section anchor. ^rst-2685f3596191a39f

For add-ons to be bundled as extensions, they must be self-contained.
That means they must come with all its dependencies. In particular 3rd party Python modules.

There are a few options for this:

**Bundle with [Python Wheels](python_wheels.md#^rst-0bdda2d54c13d5ac).**
This is the recommended way to bundle dependencies.

**Bundle other add-ons together.**
This is recommended if an add-on depends on another add-on.

Make sure that both the individual and the combined add-on
check for already registered types (Operators, Panels, ...).
This avoids duplication of operators and panels on the interface
if the add-ons are installed as a bundle and individually.

**Bundle with [Vendorize ](https://pypi.org/project/vendorize)**
This can be used as a way to bundle a pure Python dependencies as a sub-module.

This has the advantage of avoiding version conflicts although it requires some work to setup each package.

## Local Storage

Section anchor. ^rst-7417accd6fbcf514

Add-ons must not assume their own directory is user writable since this may not be the case for "System" repositories.
Writing files into the add-on's directory also has the down side that upgrading the extension will remove all files.

Add-ons which need their own user directory should use a utility function provided for this purpose:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst#L72).

If you wish create subdirectories, this can be done with the `path` argument.

This directory will be kept between upgrades but will be removed if the extension is uninstalled.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst#L81).

Reference anchor: `bpy.ops.preferences.addon_install`. ^rst-562d875229a3d5db

## Legacy vs Extension Add-ons

Section anchor. ^rst-839d4ec8b1f85921

With the introduction of Extensions in Blender 4.2, the old way of creating add-ons is considered deprecated.
While the changes are rather small they impact existing add-ons.

In order to allow a smooth transition process, the so-called legacy add-ons will continue to be supported by Blender.
They can be installed via [Install legacy Add-on](../../editors/preferences/addons.md#^rst-bf3963ad43a321b0) button in the User
Preferences.

All add-on maintainers are urged to convert the add-ons they want to share, so they are future proof and can support
features like updating from the extensions platform.

### Converting a Legacy Add-on into an Extension

Section anchor. ^rst-f74e06bbd9c57980

1. Create a [manifest file](getting_started.md#^rst-a068aae099629583).
1. Remove the `bl_info` information (this is now in the manifest).
1. Replace all references to the module name to `__package__`.
1. Make all module imports to use relative import.
1. Use [wheels ](https://pythonwheels.com/) to pack your external Python dependencies.
1. Remember to test it thoroughly.

**Note**
For testing it is important to [install the extension from disk](../../editors/preferences/extensions.md#^rst-51e2fbccff10c4c8) and check if
everything is working well. This will get you as close to the final experience as possible.

### Extensions and Namespace

Section anchor. ^rst-8c2e69cacf876149

The legacy add-ons would use their module name to access the preferences. This could lead to a name clash when
extensions with the same name (from different repositories) would be installed.
To prevent this conflict, the repository name is now part of the namespace.

For example, now instead of `kitsu` the module name would be [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst) instead.

This has a few implications for preferences and module imports.

#### User Preferences and `__package__`

Section anchor. ^rst-34269959104430ba

Add-ons can define their own preferences which use the package name as an identifier.
This can be accessed using `__package__`.

This was already supported in the legacy add-ons, but not reinforced.
As such this can break backward compatibility.

Before:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst#L137).

Now:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst#L148).

**Sub-packages**
An add-on that defines sub-packages (sub-directories with their own `__init__.py` file)
that needs to use this identifier will have to import the top-level package using a relative import.

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst#L161).

Then `base_package` can be used instead of `__package__`.
The `..` imports relative to the packages parent, sub-sub-packages must use `...` and so on.

**Note**
- The value of `__package__` will vary between systems so it should never be replaced with a literal string.
- Extensions must not manipulate the value of `__package__` as this may cause unexpected behavior or errors.

#### Relative Imports

Section anchor. ^rst-276d6612784f370c

- :before: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst)
- :now: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst)

Importing packages within the add-on module need to use relative paths.
This is a standard Python feature and only applicable for add-ons that have multiple folders.

This was already supported in the legacy add-ons, but not reinforced. As such this can break backward compatibility.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/addons.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/extensions/addons.html)
