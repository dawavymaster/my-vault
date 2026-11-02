---
title: "Regions"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/window_system/regions.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/regions.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/regions.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.Region`. ^rst-ddb442b3a3cb5f3d

Reference anchor: `ui-region`. ^rst-f62a37d970959f65

# Regions

Section anchor. ^rst-b2e6c00a796d6266

Every Editor in Blender is divided into Regions.
Regions can have smaller structuring elements like
[tabs and panels](tabs_panels.md)
with buttons, controls and widgets placed within them.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_regions_3d-view.png).
The regions of the 3D Viewport showing the Sidebar and
the Adjust Last Operation panel after adding a Cube.

Header (green), Main region (yellow), Toolbar (blue),
Sidebar (red) and Adjust Last Operation panel (pink).

Reference anchor: `ui-region-window`. ^rst-dc54aaffcfb93cd1

## Main Region

Section anchor. ^rst-f612847c146c28dd

At least one region is always visible.
It is called the Main region and is the most prominent part of the editor.

Each editor has a specific purpose, so the main region and
the availability of additional regions are different between editors.
See specific documentation about each editor in the [Editors](../../editors/index.md) chapter.

Reference anchor: `bpy.types.Header`. ^rst-f23430289d4143ba

Reference anchor: `ui-region-header`. ^rst-38a552312b7ec333

## Header

Section anchor. ^rst-5f6297ff61243958

A header is a small horizontal strip, which sits either at the top or bottom of an area.
All editors have a header acting as a container for menus and commonly used tools.
[Menus](../controls/buttons/menus.md#^rst-1bd820c7e6a36e7a) and buttons will change with the editor type and
the selected object and mode.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_introduction_3d-view-header-object-mode.png).
The Header of the 3D Viewport.

Reference anchor: `bpy.ops.screen.header`. ^rst-db404ec694091897

### Context Menu

Section anchor. ^rst-fcb174212aab5dbb

**RMB** on a header reveals a context menu with a couple options:

**Show Header**
Toggles the visibility of the header.
If a header is hidden, it can be made visible again by clicking or dragging
the small arrow that appears at the top/bottom right of the editor.
**Show Tool Settings**
Toggles the visibility of the [Tool Settings](regions.md#^rst-7541feb865afe905).
**Show Menus**
Toggles whether the [Menus](../controls/buttons/menus.md#^rst-1bd820c7e6a36e7a) are collapsed or not.

Reference anchor: `bpy.ops.screen.region_flip`. ^rst-871e556d78d1816a

**Flip to Bottom/Top**
Toggles whether the header or Tool Settings appear on the top or bottom of the editor.
**Vertical/Horizontal Split**
Shows an indicator line that lets you select the area and position where to split.
**Tab** switches between vertical/horizontal.
**Maximize Area / Focus Mode**
See [bpy.ops.screen.screen_full_area](areas.md#^rst-41e713ec19c1e5e6).
**Duplicate Area into New Window**
See [bpy.ops.screen.area_dupli](areas.md#^rst-937e71fae21cee4c).
**Close Area**
Closes the area and replaces it with the expansion of a neighboring area.

## Toolbar

Section anchor. ^rst-ecf6488d39694caf

The [Toolbar](../tool_system.md#^rst-355662d27dcee9e0) (on the left side of the editor area)
contains a set of interactive tools. **T** toggles the visibility of the Toolbar.

Reference anchor: `ui-region-tool-settings`. ^rst-e8358fd47faa5503

## Tool Settings

Section anchor. ^rst-7541feb865afe905

A horizontal strip at the top or bottom of the editor (similar to the header)
containing settings for the currently selected tool. Just like the header,
it can be hidden and moved through its context menu.

## Adjust Last Operation

Section anchor. ^rst-7bb4ead1f1ee377f

[Adjust Last Operation](../undo_redo.md#^rst-aef268894086f8e8) is a region that allows
tweaking an operator after running it. For example, if you just added a cube,
you can use this region to tweak its size.

Reference anchor: `ui-region-sidebar`. ^rst-c22970fcbe61abc1

## Sidebar

Section anchor. ^rst-84672ac759d5bb47

The *Sidebar* (on the right side of the editor area)
contains [Panels](tabs_panels.md#^rst-96225cc933645c0d)
with settings of objects within the editor and the editor itself.
**N** toggles the visibility of the Sidebar.

Reference anchor: `ui-region-footer`. ^rst-a477a200c45be782

## Footer

Section anchor. ^rst-fe7c7ddadde50298

Some editors show a bar (on top/bottom of the editor area)
that displays information about for example the active tool or operator.

In animation editors, the footer contains controls and options related to playback, keying, auto keyframing, and
transport.

These settings allow you to:

- Control how animations are previewed and synchronized with audio.
- Insert and manage keyframes through keying sets and auto keying.
- Navigate the timeline using playback and transport controls.
- Adjust frame ranges and preview specific segments of the animation.

**See also**
For a detailed description of all properties and controls commonly found in the footer,
see the [Playback Controls](../../animation/animation_editors.md#^rst-e6b11d54c7141719) documentation.

## Arranging

Section anchor. ^rst-ab2e4194b327250f

### Scrolling

Section anchor. ^rst-d8c976062376c41b

A region can be scrolled vertically and/or horizontally by dragging it with the **MMB**.
If the region has no zoom level, it can also be scrolled by using the **Wheel**
while the mouse hovers over it.

Reference anchor: `interface_window-system_regions_scroll_range`. ^rst-70a83de28a13b5e1

Some regions, in particular animation timelines, have scrollbars with added control points
to adjust the vertical or horizontal range of the region.
These special scrollbars will have added widgets at the ends, as shown in the following image:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_regions_scrollbar_widget.png).
> Figure option: :align: center
Scrollbars with zoom widgets.

This can be used to stretch or compress the range to show more or less detail within the available screen space.
Simply drag one of the dots to either increase or decrease the displayed range.
You can also quickly adjust both the horizontal and vertical range by dragging in the editor with **Ctrl-MMB**.

Reference anchor: `bpy.ops.screen.region_blend`. ^rst-317952fe2384a911

### Changing the Size and Hiding Regions

Section anchor. ^rst-232aec1279678862

Resizing regions works by dragging their border, the same way as
[Areas](areas.md).

To hide a region, resize it down to nothing.
A hidden region leaves a little arrow sign.
**LMB** on this icon to make the region reappear.

**Table: Hiding and showing the Sidebar. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_regions_sidebar-hide.png).
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_regions_sidebar-show.png).
Reference anchor: `bpy.ops.screen.region_scale`. ^rst-dc813d908f7bfe4f

### Scaling

Section anchor. ^rst-471376882c66e99f

The scale of certain regions (such as the Toolbar) can be changed by dragging inside them
with **Ctrl-MMB**, or using **NumpadPlus** and **NumpadMinus** while hovering the
mouse cursor over them. Press **Home** to reset the scale to the default.

Reference anchor: `ui-region-asset_shelf`. ^rst-4ae633f2a64f9d9e

## Asset Shelf

Section anchor. ^rst-e8dee8607b64ef3d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_regions_asset-shelf.png).
> Figure option: :align: center
The Asset Shelf of the 3D View, showing material assets.

### Search

Section anchor. ^rst-fd4c3c2ae4441fbe

To search for assets, hover your mouse over the Asset Shelf, then press Ctrl-F and type a search query.
This will filter the poses to match what you typed.

### Tabs

Section anchor. ^rst-fadca8485f388d25

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/asset_shelf-tabs.png).
The usage of catalogs as tabs.

Catalogs can be shown as individual tabs. Each tab will only show its content, and the content of its children.
That makes it easy to filter down to a certain set of assets.

### Display Options

Section anchor. ^rst-6caa4bec6f394203

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/asset_shelf-options.png).
Display options available for the asset shelf.

It is possible to change the size of items on the shelf by using the size property.

By toggling on the "Names" checkbox, the asset names will be shown in the shelf. Alternatively it is also
possible to hover over an item to show its name.

By default the shelf only has a height for one item row. To allow for more rows, drag it on the upper edge to increase
its size.

### Filter

Section anchor. ^rst-631b5a044ec305b8

Reference anchor: `bpy.types.PreferencesView.use_filter_brushes_by_tool`. ^rst-f2dd023df47cfc11

**By Active Tool**
Only show brushes applicable for the currently active tool in the asset shelf.

**Note**
The value of this property is stored in the [Preferences](../../editors/preferences/index.md),
which may have to be saved manually if *Auto-Save Preferences* is disabled.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/regions.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/window_system/regions.html)
