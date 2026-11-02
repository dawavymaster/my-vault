---
title: "Tool System"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/tool_system.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/tool_system.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/tool_system.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `ui-tool_system`. ^rst-bd810aec6bf66f8f

Reference anchor: `bpy.ops.wm.tool`. ^rst-f458094d052c3f45

# Tool System

Section anchor. ^rst-b737744a5c139a68

Tools are accessed from the [Toolbar](tool_system.md#^rst-355662d27dcee9e0).

This is a general introduction to tools. Individual tools have their own documentation.

There can only be one active tool per [Workspace](window_system/workspaces.md)
and [mode](../editors/3dview/modes.md).
This tool is remembered: if you're in Edit Mode and have the Extrude tool selected,
then switch to Object Mode (which has no Extrude tool) and back to Edit Mode,
the Extrude tool will still be active.

Most tools are controlled using just **LMB**, though some also have modifier keys
(shown in the [Status Bar](window_system/status_bar.md) while using the tool).
This can all be customized in the [Keymap Preferences](../editors/preferences/keymap.md).

Some tools define gizmos (*Shear* and *Spin* for example) to help control them.

Reference anchor: `ui-region-toolbar`. ^rst-355662d27dcee9e0

## Toolbar

Section anchor. ^rst-c31f3c9fbf91530a

**UI reference**
:Shortcut:  **T**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_tool-system_buttons-popup.png).
> Figure option: :align: right
Expanded tool group.

The Toolbar contains buttons for the various tools.
Buttons with a small triangle in their bottom right corner are tool groups
which can be opened by holding **LMB** on them for a moment
(or dragging **LMB** to open them instantly).

Hovering your cursor over a tool for a short time will show its name,
while hovering longer will show the full tooltip.

Resizing the Toolbar horizontally will display the icons with two columns.
Expanding it further will display the icon and its text.

Reference anchor: `bpy.ops.wm.toolbar`. ^rst-42509e1d089ee570

## Pop-Up Toolbar

Section anchor. ^rst-7ab3b32389ec1f2d

**UI reference**
:Shortcut:  **Shift-Spacebar**
Pressing **Shift-Spacebar** will pop up a small toolbar right at
your cursor for faster access.
The shortcuts for selecting the tools are displayed on the right.

Alternatively, you can map this action to **Spacebar** in the Keymap Preferences.
Then you'll be able use **Spacebar** like a modifier key
(similar to holding **Ctrl** or **Shift**).
For example, you can press **Spacebar T** for Transform,
**Spacebar D** for Annotate, **Spacebar M** for Measure and so on.
See [Spacebar Action](../editors/preferences/keymap.md#^rst-a824ad41a5c149fd).

## Quick Favorites

Section anchor. ^rst-484f7980d6c54f37

**UI reference**
:Shortcut:  **Q**
The Quick Favorites menu gathers your favorite tools.
Any tool or menu item can be added to this pop-up menu via its context menu.

## Changing Tools

Section anchor. ^rst-47f0bf3bde37b1e6

If you have *Alt Click Tool Prompt* enabled in the Keymap Preferences,
tapping **Alt** will display a tool prompt in the Status Bar.
You can then press a key to select the corresponding tool, or tap **Alt** again to cancel the prompt.

Reference anchor: `bpy.ops.wm.toolbar_fallback_pie`. ^rst-9459bd735d3eb1ac

### Fallback Tool

Section anchor. ^rst-9b992897e05102b0

The fallback tool is the one that's selected by default (so the one at the top of the Toolbar).
You can change it by either holding **LMB** on the toolbar button or pressing **Alt-W**
to get a pie menu.

### Cycling Tools

Section anchor. ^rst-90238e05505d98b4

If you bind a key to a tool which is part of a group, you can enable the *Cycle* option in the keymap editor.
Successive presses will then cycle through the tools in that group.

This is enabled by default for the selection tools in the 3D Viewport, for example:
pressing **W** will cycle between Select Box, Select Circle and so on.

## Properties

Section anchor. ^rst-20e76cdc753625f1

Tools can have their own settings, which are available from multiple places:

- The **Tool → Active Tool** panel in the Sidebar **N**.
- The *Active Tool* tab in the [Properties editor](../editors/properties_editor.md).
- The *Tool Settings* region below the area header.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/tool_system.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/tool_system.html)
