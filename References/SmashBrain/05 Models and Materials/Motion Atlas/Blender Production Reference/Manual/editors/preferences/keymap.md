---
title: "Keymap"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/keymap.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/keymap.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/keymap.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `prefs-input-keymap-editor`. ^rst-4adfd426b5ee846e

# Keymap

Section anchor. ^rst-adddf03e05ade1ce

On this screen, you can configure keyboard and mouse shortcuts.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_keymap.webp).
Blender Preferences Keymap section.

**See also**
[Keymap](../../interface/keymap/index.md)
## Presets

Section anchor. ^rst-00cc9c58d012341b

At the top of the window, you can select and manage presets.

**Keymap Presets**
The selector lets you choose from builtin presets:

  - [Blender](../../interface/keymap/blender_default.md): the default keymap,
which is the one used throughout this manual.
  - Blender 27x: legacy keymap as used in Blender 2.79 and before.
  - [Industry Compatible](../../interface/keymap/industry_compatible.md): a keymap
which more closely matches other 3D editing applications.

Reference anchor: `bpy.ops.wm.keyconfig_preset_add`. ^rst-896a3374ffa5485f

**[icon omitted: add] Add Custom Keymap Configuration**
Add a custom keymap configuration.

Reference anchor: `bpy.ops.wm.keyconfig_preset_remove`. ^rst-2571648172901ee1

**[icon omitted: remove] Remove Keymap Configuration**
Remove a custom keymap configuration.

Reference anchor: `bpy.ops.preferences.keyconfig_import`. ^rst-5c9ce42ec2c4fc38

**Import**
Opens a File Browser to select a `.py` file containing a custom preset.

Reference anchor: `bpy.ops.preferences.keyconfig_export`. ^rst-f22bc11cee341e42

**Export**
Saves the current keymap configuration as a preset others may use.

**All Keymaps**
When disabled, only the shortcut assignments that have been modified will be exported.
This exported file may be thought of as a "keymap delta" instead of a full export.

When enabled, the entire keymap is written.

## Filtering

Section anchor. ^rst-ac2ee9d6faa5431b

Below the preset list, you can filter the list of operations so you can quickly find the one you need.

Reference anchor: `bpy.types.SpacePreferences.filter_type`. ^rst-3d0f64a44d7a678d

**Filter Type**
**:Name:**
Filter the operations by their name (such as `New File`).
**:Key Binding:**
Filter the operations by their currently assigned shortcut (such as `ctrl n`).

Reference anchor: `bpy.types.SpacePreferences.filter_text`. ^rst-2c42f7bab4959189

**Search**
The text to search (leave blank to show all operations).

## Preferences

Section anchor. ^rst-7a26c2300faaa8e5

These preferences only apply to the *Blender* keymap.

Reference anchor: `keymap-blender_default-prefs-select_with`. ^rst-dfafeb963e992c13

**Select with Mouse Button**
Controls which mouse button is used to select items.

While left-click select is the default as it is consistent with most other software,
right-click select has workflow advantages in certain scenarios.

**:Left:**
**LMB** selects items while **RMB** opens the context menu.

**Pros:**
      - Familiar behavior for users coming from other applications.
      - Context menu access matches common industry standards.
      - Easier transition from other 3D and design software.

**Cons:**
      - Selection and transformation both use the primary mouse button,
which can increase accidental movement when clicking near gizmos.
      - The 3D Cursor requires a modifier (e.g., **Shift-RMB**) to place.

**:Right:**
**RMB** selects items while **LMB** places the [3D Cursor](../3dview/3d_cursor.md).

**Pros:**
      - Separates selection from transformation actions,
reducing accidental edits during modeling.
      - Quick and direct 3D Cursor placement with **LMB**.
      - Historically optimized for precision modeling workflows.

**Cons:**
      - Less familiar to new users.
      - Context menu requires an alternate shortcut,
depending on configuration.

Reference anchor: `keymap-blender_default-spacebar_action`. ^rst-a824ad41a5c149fd

**Spacebar Action**
Controls the action of **Spacebar**.

**:Play:**
Starts/stops [animation playback](../../animation/index.md).
This option is good for animation or video editing work.
**:Tools:**
Opens the Toolbar underneath the cursor to quickly change the active tool.
This option is good if you are doing a lot of modeling or rigging work.

You can select tools in multiple ways:

    - Press **Spacebar**, then click a tool with the mouse.
    - Hold **Spacebar**, move the mouse to a tool, and release **Spacebar**.
    - Press **Spacebar**, then press the key that's shown in the popover (e.g. **T** for
the Transform tool).
    - Press **Spacebar** and the tool's key together, e.g. **Spacebar-T** to select the
Transform tool in one go.
**:Search:**
Opens up the [Menu Search](../../interface/operators.md#^rst-40786cc9bf0e37da).
This option is good for someone who is new to Blender and is unfamiliar with the menus and shortcuts.
Even if you don't select this option, however, you can still access the search with **F3**.

If you select something other than *Play*, you can instead use **Shift-Spacebar**
to start/stop playback.

**Activate Gizmo Event**
The activation event for [gizmos](../3dview/display/gizmo.md) that support drag motion.
This option is only available when *Select with Mouse Button* is set to *Left*.

**:Press:**
The gizmo's operation gets initiated (and additional options become available in the Status Bar)
the moment you press down the mouse button on the gizmo.
**:Drag:**
The operation only gets initiated once you start dragging the gizmo.

**Tool Keys**
Determines the behavior of tool activation keyboard shortcuts.

- :Immediate: The tool is immediately in use. For example, if you press **Ctrl-B** while editing a mesh,
this will immediately initiate a Bevel: you can move the mouse to change the size and then
click **LMB** to confirm.
- :Active Tool: The tool is only selected (same behavior as if you were to click on it in the Toolbar).
For example, if you press **Ctrl-B** while editing a mesh, the Bevel tool will be selected
and the gizmo will become visible in the viewport; to actually perform a bevel, you then
need to drag this gizmo.

**Alt Click Tool Prompt**
Tapping **Alt** shows a prompt in the status bar prompting a second keystroke to activate the tool.
Note that this option is not available when using
[Emulate 3 Button Mouse](input.md#^rst-73df7689932a8e71).

**Alt Tool Access**
Hold **Alt** to use the [Active Tool](../../interface/tool_system.md) when the gizmo would normally be required.
(For example, with the Move tool selected, you can hold **Alt** and drag the mouse anywhere in the viewport
to move the selected object, rather than having to drag its gizmo.)
This option is only available when *Select with Mouse Button* is set to *Left*
and [Emulate 3 Button Mouse](input.md#^rst-73df7689932a8e71) is disabled.

**Select All Toggles**
Causes the *Select All* shortcut **A** to deselect all when any selection exists.

**Region Toggle Pie**
**N** opens a [pie menu](../../interface/controls/buttons/menus.md#^rst-95d4c7eb5621a67b) to toggle [Regions](../../interface/window_system/regions.md)
rather than always toggling the Sidebar region.

### 3D Viewport

Section anchor. ^rst-6ba8c66a5a8d5f30

**Grave Accent / Tilde Action**
**:Navigate:**
[Viewpoint](../3dview/navigate/viewpoint.md#^rst-1c6b23f8cfa42e96) pie menu, useful on systems without a numeric keypad.
**:Gizmos:**
Transform gizmos pie menu, useful for quickly switching between transform gizmos.
Note that this doesn't apply to tools that force a certain gizmo (Move, Rotate, Scale
and Transform); if you have such a tool selected, the gizmo will stay the same
no matter what you choose in the pie menu.

**Middle Mouse Action**
The action when **MMB** dragging in the viewport. This also applies to trackpads.

**:Orbit:**
[Orbits](../3dview/navigate/navigation.md#^rst-e744b14b00be9caa) the view around a central point.
**Shift-MMB** is used for panning.
**:Pan:**
[Pans](../3dview/navigate/navigation.md#^rst-1e9ae0592fa66e96) the view. **Shift-MMB** is used for orbiting.

**Alt Middle Mouse Drag Action**
How to determine the new [viewpoint](../3dview/navigate/viewpoint.md#^rst-1c6b23f8cfa42e96) when dragging **Alt-MMB** in the viewport.

**:Relative:**
The new viewpoint depends on both the mouse movement direction and the current viewpoint. For example, dragging
the mouse horizontally rotates the viewpoint 90° around the view's current vertical axis.
**:Absolute:**
The new viewpoint only depends on the mouse movement direction. For example, dragging the mouse to the right
always puts the viewpoint on the positive side of the global X axis.

Reference anchor: `keymap-pref-py_menu_on_drag`. ^rst-13e91f7568df4d5d

**Tab for Pie Menu**
By default, **Tab** toggles Edit Mode and **Ctrl-Tab** opens a pie menu for selecting from all
[modes](../3dview/modes.md). This option flips these two shortcuts around.

**Pie Menu on Drag**
When enabled, certain keys get different behavior when tapped and show a pie menu when holding them and dragging
the mouse.

****Tab****
- :Tap: Toggle Edit Mode.
- :Drag: Show [Object Mode](../3dview/modes.md) pie menu.
****Z****
- :Tap: Toggle wireframe view.
- :Drag: Show [Viewport Shading](../3dview/display/shading.md) pie menu.
****AccentGrave****
- :Tap: Start first person [Fly/Walk Navigation](../3dview/navigate/walk_fly.md#^rst-dfb50a324a3d29c3).
- :Drag: Show viewpoint pie menu.

**Extra Shading Pie Menu Items**
Show additional items in the shading menu (**Z** key).

**Transform Navigation with Alt**
Requires additionally holding **Alt** to navigate the view while transforming something.
In return, you don't need to hold **Alt** to perform certain other operations.

As an example: if this option is disabled, dragging **MMB** always orbits the view, and when you're
moving an object, you can drag with **Alt-MMB** to lock the movement to an axis. If this option is enabled,
these shortcuts get inverted while moving: **MMB** does the axis lock, and you need to use **Alt-MMB**
to orbit, **Shift-Alt-MMB** to pan, and **Alt-Wheel** to zoom.

This also applies to [Proportional Editing](../3dview/controls/proportional_editing.md)
(where **Wheel** controls the size of the influence area) and [bpy.types.Pose.use_auto_ik](../../animation/armatures/posing/tool_settings.md#^rst-4cf6852b0c37fce3)
(where **Wheel** controls the length of the temporary IK chain). If the option is disabled,
**Wheel** will zoom the view instead, and you need to use **Alt-Wheel** to change these properties.

**See also**
[Transform Modal Map](../../modeling/transform/modal_map.md)
### File Browser

Section anchor. ^rst-ce9652c1bce9ce7b

**Open Folders on Single Click**
Navigate into folders by clicking on them once instead of twice.

Reference anchor: `bpy.ops.preferences.keyitem`. ^rst-31bf0b3e97547f2c

Reference anchor: `bpy.types.KeyMapItem`. ^rst-8481f9864e0a233f

## Editor

Section anchor. ^rst-517fee8a5a5eed7d

The Keymap editor lets you change the default hotkeys for each of Blender's editors.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_keymap_keymap-editor.png).
Keymap editor.

### Usage
1. Find the operation whose shortcut you want to change. Filtering can help with this.
1. Select whether the operation should be triggered by a keyboard key, a mouse button, or something else.
1. Click the button on the right and press the shortcut you want to assign.

Reference anchor: `bpy.types.KeyMapItem.active`. ^rst-a23c3d2800827ade

**Active**
Uncheck the checkbox to disable this keymap item.

Reference anchor: `bpy.types.KeyMapItem.map_type`. ^rst-674d18d4fb630b4d

**Map Type**
- :Keyboard: Single hotkey or key combination.
- :Mouse: Actions from mouse buttons, tablet or touchpad input.
- :NDOF: Movement or button from a 3D mouse ([NDOF](../../glossary/index.md#^rst-c36257868c00be0c)) device.
- :Tweak: Mouse click and drag *(optionally map drag direction to different actions)*.
- :Text Input: Use this function by entering a text.
- :Timer: For Blender internal use.

Reference anchor: `bpy.types.KeyMapItem.idname`. ^rst-ffa6939df76d4f6a

**Operator ID Name**
The identifier for the operator to call.

**Hint**
See `blender_api:bpy.ops` for a list of operators (remove the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/keymap.rst) prefix for the identifier).

**Event**
Reference anchor: `bpy.types.KeyMapItem.type`. ^rst-f02ea20d4edad96e

**Type**
The key or button that activates this keymap item (depending on the map type).

Reference anchor: `bpy.types.KeyMapItem.value`. ^rst-5036dcec004100fe

**Value**
The action (such as press, release, click, drag, etc.), (depending on the map type).

Reference anchor: `bpy.types.KeyMapItem.key_modifier`. ^rst-2cac4f29d558b8d7

**Modifier**
Additional keys to hold (such as **Ctrl**, **Shift**, **Alt**).

**Operator Properties**
Initial values for the operator-specific properties.

**See also**
[keymap-customize](../../advanced/keymap_editing.md#^rst-c5d34ef151e89310) for more information on keymap editing.
### Restoring

Section anchor. ^rst-e1d50bd0536a3c6a

If you want to restore the default settings for a keymap,
just click on the *Restore* button at the top right of this keymap.

**Tip**
Instead of changing the default keymap, you can also add a new one.

## Known Limitations

Section anchor. ^rst-60dc88f49416e356

### Blender Versions

Section anchor. ^rst-cb6c3abbfa6d2ab8

A problem with modifying your own keymap is that newer Blender versions may change the way tools are accessed,
breaking your customized keymap.

While the keymap can be manually updated, the more customizations you make, the higher the chance of conflicts
in newer Blender versions is.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/keymap.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/keymap.html)
