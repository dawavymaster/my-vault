---
title: "Help System"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: getting_started/help.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/help.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/help.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Help System

Section anchor. ^rst-f3d4ad8aaf3397e6

Blender has a range of built-in and web-based help options.

## Tooltips

Section anchor. ^rst-5fa2441bebcbeda9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/getting-started_help_tooltip.png).
Tooltip of the Renderer selector in the Info Editor.

After hovering the mouse cursor over a button or setting for a few moments, a tooltip will appear.

### Elements

Section anchor. ^rst-a86ada86ad2c3bea

The context-sensitive tooltip might contain some of these elements:

**Short Description**
Related details depending on the control.
**Shortcut**
A keyboard or mouse shortcut associated to the tool.
**Value**
The value of the property.

Hovering over a color property will display a large swatch preview of the color and the color's hexadecimal, RGBA,
and HSVA values.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/getting-started_help_color.png).
Tooltip showing color information.

**Library**
Source file of the active object. See also [Linked Libraries](../files/linked_libraries/index.md).
**Disabled (red)**
The reason why the value is not editable.
**Python**
When [Python Tooltips](../editors/preferences/interface.md#^rst-bab15f23fd0b0537) are enabled, a Python expression is
displayed for [scripting](../advanced/scripting/index.md#^rst-bcd1596da9e7cfee) (usually an operator or property).

Reference anchor: `help-manual-access`. ^rst-c664ad067f252553

Reference anchor: `bpy.ops.wm.doc_view_manual_ui_context`. ^rst-35322c01f9c2d044

## Context-Sensitive Manual Access

Section anchor. ^rst-ebbe7ded310c179d

**UI reference**
:Mode:      All modes
:Menu:      **Context menu → Online Manual**
:Shortcut:  **F1**
You may want to access help for a tool or area from within Blender.

To do so, hover the cursor over the tool or button you need help with and use the keyboard shortcut or context menu
item to visit pages of this reference manual from within Blender. This opens a web page relating to the button under
the cursor, supporting both tool and value buttons.

**Note**
We do not currently have 100% coverage. You may see an alert in the info header if a tool does not have a link to
the manual.

In other cases, buttons may link to more general sections of the documentation.

Reference anchor: `help-menu`. ^rst-d319fe65dbabca13

## Help Menu

Section anchor. ^rst-c149f4dca82b312a

### Web Links

Section anchor. ^rst-1c1b36a481c63dac

The first options of this menu provide direct links to Blender-related websites. The same links can also be found in
the [splash](../interface/window_system/splash.md#^rst-31d58043e5d08e03).

**[Manual](../index.md)**
This is a link to the Official Blender Manual (which you are now reading).
**[Support ](https://www.blender.org/support)**
Links to various sites, providing both community and professional support.
**[User Communities ](https://www.blender.org/community/)**
Lists of many different community sites and support venues.
**[Get Involved ](https://www.blender.org/get-involved)**
Learn how to give back to the Blender community by contributing to projects or donating.
**[Release Notes ](https://developer.blender.org/docs/release_notes/)**
Link to the release notes for the current Blender version.

----

**[Report a Bug ](https://projects.blender.org/blender/blender/issues/new?template=.gitea%2fissue_template%2fbug.yaml)**
The Blender Bug Tracker (registration needed). For more information on bug reporting, please see
[Reporting a Bug](../troubleshooting/report_bug.md).

Reference anchor: `help-system-info`. ^rst-cfada44c6f55c4c6

### Save System Info

Section anchor. ^rst-10e34dba28f454d8

This extracts system information which can be useful for including in bug reports, inspecting the configuration, or
diagnosing problems.

You will be prompted to save a text file called `system-info.txt`.

It contains the following sections:

**Blender**
This section shows you the Blender version, details about the build configuration, and the path in which Blender is
running.
**Python**
The version and path of your Python installation.
**Directories**
Paths used for scripts, data files, presets and temporary files.

Those directories are configured using the [Preferences](../editors/preferences/file_paths.md) Editor.
**FFmpeg**
The version of the installed FFmpeg components and codecs.
**Other Libraries**
The version of other libraries used by Blender such as OpenColorIO, Alembic, USD, etc.
**GPU**
Shows the GPU vendor, version and the capabilities of your hardware and driver.
**Implementation Dependent GPU Limits**
Specific limits on GPU functions related to how the current version of Blender was compiled.
**Cycles**
The instruction sets and capabilities of each hardware render device available for use with Cycles.
**Enabled Add-Ons**
Lists add-ons currently in use along with their versions and paths.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/help.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/getting_started/help.html)
