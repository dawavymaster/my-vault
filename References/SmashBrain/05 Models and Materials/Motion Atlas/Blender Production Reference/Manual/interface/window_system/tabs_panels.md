---
title: "Tabs & Panels"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/window_system/tabs_panels.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/tabs_panels.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/tabs_panels.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Tabs & Panels

Section anchor. ^rst-b601597ed0eeb0cb

## Tabs

Section anchor. ^rst-54848f5a949c1fd8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_tabs-panels_tabs.png).
> Figure option: :align: right
> Figure option: :figwidth: 300px
Top: Horizontal Tab header in the Topbar.
Bottom: Vertical Tab header shows tab icons in the Properties.

Tabs are used to control overlapping sections in the user interface.
The content of only one Tab is visible at a time.
Tabs are listed in a *Tab header*, which can be horizontal or vertical.

### Switching/Cycling

Section anchor. ^rst-12d765e7c96e8828

Vertical tabs can be switched with **Ctrl-Wheel** from anywhere in the tab.
You can also cycle through tabs with **Ctrl-Tab** and
**Shift-Ctrl-Tab**, or press down **LMB** and move the mouse over the tab header icons.
Pressing **NumpadPeriod** scrolls to the active tab in case it is out of view.

Note, these shortcuts do not apply to Workspace tabs; see [Workspace controls](workspaces.md#^rst-367c665edd9ddef6).

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/tabs_panels.rst#L33).

Reference anchor: `ui-panels`. ^rst-96225cc933645c0d

Reference anchor: `bpy.types.Panel`. ^rst-901012d907e3d5bf

## Panels

Section anchor. ^rst-0b18d047970c3441

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_tabs-panels_panels.png).
> Figure option: :align: right
> Figure option: :figwidth: 200px
Panels in Properties.

A panel is highlighted in yellow and a subpanel in red.

The smallest organizational unit in the user interface is a panel.
The panel header shows the title of the panel. It is always visible.
Some panels also include subpanels.

### Collapsing and Expanding

Section anchor. ^rst-948e2b9857a527ab

A panel can either be expanded to show its contents, or collapsed to hide its contents.
An expanded panel is indicated by a down-arrow (▼) in the panel header,
while a collapsed panel is shown with a right-arrow (►).

- Clicking **LMB** on the panel header expands or collapses it.
- Pressing **A** expands/collapses the panel under the mouse pointer.
- Clicking **Ctrl-LMB** on the header of a collapsed panel will expand it and collapse all others.
- Clicking **Ctrl-LMB** on the header of an expanded panel will expand/collapse all its subpanels.
- Dragging with **LMB** over the headers will expand or collapse many at once.

### Position

Section anchor. ^rst-1bdcfbcc77cb92ed

You can change the position of a panel within its region by clicking
and dragging the grip widget (\:\:\:\:) on the right side of its header.

### Pinning

Section anchor. ^rst-41bcf2f7c55ce25b

Sometimes it is desirable to view panels from different tabs at the same time.
Like, for instance, having access to a camera's properties, while other objects are selected.
This has been solved by making panels pinnable.

A pinned panel remains visible regardless of which tab has been selected.
You can pin a panel by clicking on the pin icon in its header.
Panels that do not have a pin icon can be pinned by **RMB** on the panel header
and selecting *Pin*, or by pressing **Shift-LMB**.

**Note**
Pinning is not available for all panels. For example, it's available in the Sidebar
but not in the Properties editor.

Reference anchor: `bpy.ops.script.execute_preset`. ^rst-3aa04a4375ef72f5

Reference anchor: `ui-presets`. ^rst-28d3bddfa6c621d6

### Presets

Section anchor. ^rst-ff79127b6ba55227

Panels in Blender provide a **Presets** menu ([icon omitted: preset]) for quickly reusing common settings.
Presets can save time by storing frequently used configurations, which can then be reapplied with a single click.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_list-presets_preset.png).
> Figure option: :align: center
Example Presets menu.

**Selector [icon omitted: preset]**
A list of available presets. Selecting one will apply the stored values to the relevant properties.

Reference anchor: `bpy.types.WindowManager.preset_name`. ^rst-f200b7edb860bb41

**Preset Name**
The name to use when adding a new preset.
**[icon omitted: add] (Add)**
Create a new preset using the current settings,
the preset is then saved and appears in the list for future reuse.
**[icon omitted: remove] (Remove)**
Deletes the selected preset.

Presets are stored as Python files in Blender's [configuration directory](../../advanced/blender_directory_layout.md#^rst-c5d25f2d3adbe206).
Advanced users can edit these preset files directly to fine-tune settings or copy them to other systems.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/tabs_panels.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/window_system/tabs_panels.html)
