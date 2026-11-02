---
title: "Status Bar"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/window_system/status_bar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/status_bar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/status_bar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Status Bar

Section anchor. ^rst-ba1c6497b6c71896

The Status Bar is located at the bottom of the Blender window and displays contextual information such as
keyboard shortcuts, messages, and statistical information.
The Status Bar can be hidden by disabling *Show Status Bar* in Window menu or by dragging from the top edge down.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_status-bar_ui.png).
Status Bar.

## Keymap Information

Section anchor. ^rst-72dafaaa12b2175d

The left side of the Status Bar displays mouse button shortcuts and the keymap of the active tool.
In editors with a Toolbar, tapping **Alt** (or `Option` on macOS)
shows the hotkeys to change to a desired tool.

**Tip**
This functionality can be disabled with the *Alt Click Tool Prompt*
preference in the [Keymap Preferences](../../editors/preferences/keymap.md)).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_status-bar_ui-left.png).
> Figure option: :align: center
## Status Messages

Section anchor. ^rst-f2c4c6c70c949a9c

The middle of the Status Bar displays information about in-progress operations.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_status-bar_ui-center.png).
> Figure option: :align: center
**Running Task**
Shows the progress of the currently running task (such as rendering or baking).
Hovering the mouse pointer over the progress bar will display a time estimate.
The task can be aborted by clicking the cancel button ([icon omitted: cancel]).
**Report Message**
Informational messages or warnings, such as after saving a file.
They disappear after a short time.
Click them to show the full message in the [Info Editor](../../editors/info_editor.md).

## Resource Information

Section anchor. ^rst-f82cbe68fd6e866a

The right side of the Status Bar displays information about the Blender instance.
Which information is shown can be chosen by **RMB** on the Status Bar
or in the [Preferences](../../editors/preferences/interface.md#^rst-3b5c1d1bd107e565).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_status-bar_ui-right.png).
> Figure option: :align: center
**Scene Statistics**
Shows information about the data in the active scene.

  - **Collection**: The name of the active [Collection](../../scene_layout/collections/index.md).
  - **Active Object**: The name of the active selected object.
  - **Geometry**: Information about the current scene depending on the mode and object type.
This can be the number of vertices, faces, triangles, or bones.
  - **Objects**: The number of selected objects and the total count of objects.

**Scene Duration**
Shows the total amount of time of the playback along with the current frame number and total frame count.
The format of the duration text is determined by the
[Timecode Style](../../editors/preferences/animation.md#^rst-3cdc713fa814541f).

**System Memory**
Shows an estimate of Blender's RAM consumption. On a single-instance single-machine scenario,
this estimate provides a measurement against the hardware limit of the machine.

**Extensions Updates**
Shows the number of [extensions](../../advanced/extensions/index.md) with available updates.

**Blender Version**
Shows the version number of Blender that is currently running.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/status_bar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/window_system/status_bar.html)
