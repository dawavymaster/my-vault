---
title: "Interface"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/interface.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/interface.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/interface.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.PreferencesView`. ^rst-4d105e6f4ac0ba79

# Interface

Section anchor. ^rst-b0efc1d2db5d54b5

Interface configuration lets you change how UI elements are displayed and how they react.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_interface.webp).
## Display

Section anchor. ^rst-bb2431db5dd8269b

Reference anchor: `bpy.types.PreferencesView.ui_scale`. ^rst-89dd66e51a41e417

**Resolution Scale**
Adjusts the size of fonts and buttons relative to the automatically detected DPI.
During typical usage, you may prefer to use zoom which is available in many parts of Blender interface.

Reference anchor: `bpy.types.PreferencesView.ui_line_width`. ^rst-c267af8e39915d7e

**Line Width**
Scale of lines and points in the interface e.g. button outlines, edges and vertex points in the 3D Viewport.

Thin, Default, Thick

Reference anchor: `bpy.types.PreferencesView.show_splash`. ^rst-eef5c7584be95abb

**Splash Screen**
Display the [splash](../../interface/window_system/splash.md#^rst-31d58043e5d08e03) when starting Blender.

Reference anchor: `bpy.types.PreferencesView.show_developer_ui`. ^rst-2b58ff2e7ebff4e9

**Developer Extras**
Show settings and menu items which are intended to help developers, this includes:

  - [Operator Search](../../interface/operators.md#^rst-f6bd213212351fe0)
  - [Sequencer Cache Settings](../video_sequencer/sequencer/sidebar/cache.md)
  - [Preferences Developer Tools Tab](developer_tools.md)
  - Shows the name of icons in the tooltip when hovering over icon buttons.
  - Adds several option to the **RMB** button context menu:

  - *Online Python Reference* -- To open the Python reference manual.
  - *Copy Python Command* -- To copy the expression used when pressing the button.
  - *Edit Source* -- To edit Python source code that defines the button.
  - *Edit Translation* -- The option to edit UI translations
(only available when the *Manage UI translations* add-on is also enabled).

Reference anchor: `bpy.types.PreferencesView.show_tooltips`. ^rst-8e1704b2d34ce82f

**Tooltips**
**User Tooltips**
When enabled, a tooltip will appear when your mouse pointer is over a control.
This tip explains the function of what is under the pointer,
shows the associated hotkey (if any).
When disabled, you can still force the tooltip display by holding **Alt** then hovering the control.

Reference anchor: `bpy.types.PreferencesView.show_tooltips_python`. ^rst-bab15f23fd0b0537

**Python Tooltips**
Displays a property's Python information below the tooltip.

Reference anchor: `bpy.types.Preferences.use_recent_searches`. ^rst-fa667ae9ccd9d065

**Search -- Sort by Most Recent**
Show most recently selected items at the top of search results,
otherwise search results are sorted alphabetically.

Reference anchor: `bpy.types.Preferences.show_hidden_ids`. ^rst-ee656256738b8f14

**Search -- Show Hidden**
Display data-blocks with dot-prefixed names in search menus.
This affects search pop-ups and data-block selectors that use filtering.

By default, dot-prefixed names are hidden to prevent accidental use
of internal or helper data-blocks. See [data-system-datablock-name-hidden](../../files/data_blocks.md#^rst-7ad532813bca1a87)
for more information about this naming convention.

## Editors

Section anchor. ^rst-f5ead06f25e841d4

Reference anchor: `bpy.types.PreferencesSystem.use_region_overlap`. ^rst-d6924ecb9ec74e26

**Region Overlap**
This makes regions overlap the viewport. It means that the *Toolbar* and *Sidebar* regions,
will be displayed overlapping the main area.

Reference anchor: `bpy.types.PreferencesView.show_area_handle`. ^rst-5681bdefb7d060a4

**Show -- Corner Handles:**
Displays small handles in the corners of each [Areas](../../interface/window_system/areas.md).
These can be used to split or join areas with a click-and-drag action.

This option is especially useful on touch-enabled devices,
where precise right-click or edge selection is more difficult.

Reference anchor: `bpy.types.PreferencesView.show_number_arrows`. ^rst-13473f15855e34ce

**Show -- Numeric Input Arrows**
  - When enabled always display arrows in numeric input fields for increasing or decreasing values.
  - When disabled, arrows are shown when hovering over the property.

Reference anchor: `bpy.types.PreferencesView.show_navigate_ui`. ^rst-4d8ef9c584412f24

**Show -- Navigation Controls**
Show navigation controls at top right of the area.
This impacts the 3D Viewport as well as image spaces.

**Note**
If you are familiar with navigation key shortcuts, this can be disabled.

Reference anchor: `bpy.types.PreferencesView.border_width`. ^rst-62bf920ee9d3d238

**Border Width**
Sets the padding around each editor area.
A larger value increases the hit zone for [area controls](../../interface/window_system/areas.md),
which can improve usability on pen tablets, touch screens,
or for users with visual or physical accessibility issues.

Reference anchor: `bpy.types.PreferencesView.color_picker_type`. ^rst-19c7f13da2372cda

**Color Picker Type**
Choose which type of [Color Space](../../glossary/index.md#^rst-cfa5ec2cb224adbe) you prefer for the
[Color picker](../../interface/controls/templates/color_picker.md).
It will show when clicking **LMB** on any color field.

**Table: Color Picker types. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-picker_circle-hsv.png).
Circle HSV.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-picker_circle-hsl.png).
Circle HSL.

**Column 3:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/interface.rst#L140).

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-picker_square-sv-h.png).
Square (SV + H).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-picker_square-hs-v.png).
Square (HS + V).

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_color-picker_square-hv-s.png).
Square (HV + S).

Reference anchor: `bpy.types.PreferencesView.header_align`. ^rst-9c17be9468de03a9

**Header Position**
The default header position when opening a new editor.

**:Keep Existing:**
Uses top for most editor types and the positions saved in the start-up file.
**:Top/Bottom:**
Always positions the header at the top or the bottom of the editor.

Reference anchor: `bpy.types.PreferencesView.factor_display_type`. ^rst-0d20c2b5f92f339b

**Factor Display Type**
How factor value types are displayed in the user interface.

- :Factor: Values are displayed as float numbers between 0.0 and 1.0.
- :Percentage: Values are expressed as a percentage between 0 and 100.

### Temporary Editors

Section anchor. ^rst-dd55c023358bd1cc

When performing certain operations, Blender will open a new window.
The behavior of these operations can be configured here.

Reference anchor: `bpy.types.PreferencesView.render_display_type`. ^rst-cb8e64fa8be5b4da

**Render In**
When rendering, the user interface can do any of:

- :Keep User Interface: The user interface does not change and the render is computed in the background.
- :Maximize Area: A new Image editor is opened as a temporary window in full screen mode.
- :Image Editor: The area that is the largest on screen is replaced by a temporary Image editor.
- :New Window: A new Image editor is opened as a regularly sized temporary window.

Reference anchor: `bpy.types.PreferencesView.filebrowser_display_type`. ^rst-e2cc24c4b7a59d5e

**File Browser**
When opening files from the computer, the user interface can do any of:

- :Maximize Area: A new File Browser editor is opened as a temporary window in full screen mode.
- :New Window: A new File Browser editor is opened as a regularly sized temporary window.

Reference anchor: `bpy.types.PreferencesView.preferences_display_type`. ^rst-9a2be19a0cb0ff7f

**Preferences**
Controls how the [User Preferences](introduction.md#^rst-11f7aab206036f61) editor is displayed when opened.

- :Maximize Area: Opens the Preferences as a temporary full-screen editor within the current window.
- :New Window: Opens the Preferences in a new, separate window of regular size.

Reference anchor: `prefs-interface-status_bar`. ^rst-3b5c1d1bd107e565

### Status Bar

Section anchor. ^rst-546fc8843352204f

Preferences that affect the [Status Bar](../../interface/window_system/status_bar.md).

Reference anchor: `bpy.types.PreferencesView.show_statusbar`. ^rst-8c32a09b0e39733b

### Show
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
[Timecode Style](animation.md#^rst-3cdc713fa814541f).

**System Memory**
Shows an estimate of Blender's RAM consumption. On a single-instance single-machine scenario,
this estimate provides a measurement against the hardware limit of the machine.

**Extensions Updates**
Shows the number of [extensions](../../advanced/extensions/index.md) with available updates.

**Blender Version**
Shows the version number of Blender that is currently running.

Reference anchor: `prefs-interface-translation`. ^rst-4d1649c2336ccd73

## Language

Section anchor. ^rst-ca899bfa1fecf9ee

Reference anchor: `bpy.types.PreferencesView.language`. ^rst-a570ea8bdb2e3d63

**Language**
The language used for translating the user interface (UI).
The list is broken up into categories determining how complete the translations are.

Reference anchor: `bpy.types.PreferencesView.use_translate`. ^rst-7fe9c2e34a1cc710

**Translate**
**Tooltips**
Translates the descriptions when hovering over UI elements.
**Interface**
Translates all labels in menus, buttons, and panels.
**New Data**
Translates the names of new data-blocks.

Reference anchor: `bpy.types.PreferencesView.date_format`. ^rst-fd3fb7635b9f79ad

**Date Format**
Format used to display dates.

- :Default: Uses the default date format for the selected language.
- :dd/mm/yyyy: Displays dates as day/month/year, for example [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/interface.rst).
- :dd.mm.yyyy: Displays dates as day.month.year, for example `27.02.2019`.
- :dd-mm-yyyy: Displays dates as day-month-year, for example `27-02-2019`.
- :mm/dd/yyyy: Displays dates as month/day/year, for example [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/interface.rst).
- :yyyy/mm/dd: Displays dates as year/month/day, for example [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/interface.rst).
- :yyyy.mm.dd: Displays dates as year.month.day, for example `2019.02.27`.
- :yyyy-mm-dd: Displays dates as year-month-day, for example `2019-02-27`.

Reference anchor: `bpy.types.PreferencesView.time_format`. ^rst-d20ce592bf463e35

**Time Format**
Format used to display times.

:24-Hour (23:59): Displays times using a 24-hour clock, for example `23:59`.
:12-Hour (11:59 PM): Displays times using a 12-hour clock, for example `11:59 PM`.

## Accessibility

Section anchor. ^rst-f05bd4bdf55099ce

Reference anchor: `bpy.types.PreferencesView.use_reduce_motion`. ^rst-c90679df4048702d

**Reduce Motion**
Avoids interface animations and motion effects.
This option helps reduce visual distractions and can improve comfort for
users sensitive to motion or those who prefer a more static interface.

## Text Rendering

Section anchor. ^rst-394e91116acc467d

Reference anchor: `bpy.types.PreferencesView.use_text_antialiasing`. ^rst-0954601b9e72d245

**Anti-Aliasing**
Enable interface text [Anti-Aliasing](../../glossary/index.md#^rst-405bd1c1aae40c90).
When disabled, texts are rendered using straight text rendering (filling only absolute pixels).

Reference anchor: `bpy.types.PreferencesView.use_text_render_subpixelaa`. ^rst-fd6336b4ab52b4e5

**Subpixel Anti-Aliasing**
Render text for optimal horizontal placement.

Reference anchor: `bpy.types.PreferencesView.text_hinting`. ^rst-0f59d85381f2fddc

**Hinting**
Adjust [font hinting ](https://en.wikipedia.org/wiki/Font_hinting),
controls the spacing and crispness of text display.

Reference anchor: `bpy.types.PreferencesView.font_path_ui`. ^rst-f53beb1c085938d6

**Interface Font**
Replacement for the default user interface font.

Reference anchor: `bpy.types.PreferencesView.font_path_ui_mono`. ^rst-f522927a3a78fef9

**Mono-space Font**
Replacement for the default mono-space interface font
*(used in the Text editor and Python Console)*.

## Menus

Section anchor. ^rst-dedf15cfe61de6b2

Reference anchor: `bpy.types.PreferencesView.menu_close_leave`. ^rst-df49d43270929c18

**Close Menu on Leave**
Close menus when the mouse is moved out of the region.

Reference anchor: `bpy.types.PreferencesView.use_mouse_over_open`. ^rst-15a11661b999c440

### Open on Mouse Over

Section anchor. ^rst-591b364a7c5b9d27

Select this to have the menu open by placing the mouse pointer over the entry instead of clicking on it.

Reference anchor: `bpy.types.PreferencesView.open_toplevel_delay`. ^rst-ce142e16224b1009

**Top Level**
Time delay in 1/10 second before a menu opens (*Open on Mouse Over* needs to be enabled).

Reference anchor: `bpy.types.PreferencesView.open_sublevel_delay`. ^rst-401940117698b71f

**Sub Level**
Same as above for sub menus (for example: **File → Open Recent**).

Reference anchor: `prefs-pie-menu`. ^rst-a37ea14217050c17

### Pie Menus

Section anchor. ^rst-225c92f44f2b7c96

Reference anchor: `bpy.types.PreferencesView.pie_animation_timeout`. ^rst-c6a98c10ebf03a40

**Animation Timeout**
Length of animation when opening Pie Menus.

Reference anchor: `bpy.types.PreferencesView.pie_tap_timeout`. ^rst-d30109844f254f20

**Tap Key Timeout**
Keystrokes held longer than this will dismiss the menu on release (in 1/100ths of a second).

Reference anchor: `bpy.types.PreferencesView.pie_initial_timeout`. ^rst-c4e8c78d55e4c305

**Recenter Timeout**
The window system tries to keep the pie menu within the window borders.
Pie menus will use the initial mouse position as center for this amount of time, measured in 1/100ths of a second.
This allows for fast dragged selections.

Reference anchor: `bpy.types.PreferencesView.pie_menu_radius`. ^rst-8a1701484def09d8

**Radius**
The size of the Pie Menu set with the distance (in pixels) of the menu items from the center of the pie menu.

Reference anchor: `bpy.types.PreferencesView.pie_menu_threshold`. ^rst-a8b30aaec0872dd9

**Threshold**
Distance from center before a selection can be made.

Reference anchor: `bpy.types.PreferencesView.pie_menu_confirm`. ^rst-2f87e2f0d8fd4baf

**Confirm Threshold**
Distance threshold after which selection is made (zero disables).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/interface.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/interface.html)
