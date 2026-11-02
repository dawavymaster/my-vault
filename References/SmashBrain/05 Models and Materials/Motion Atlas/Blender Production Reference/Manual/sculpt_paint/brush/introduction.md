---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/brush/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.Brush`. ^rst-5123e3e18d80dc9b

Reference anchor: `bpy.ops.brush`. ^rst-0a2c856fa8b0071d

Reference anchor: `bpy.types.UnifiedPaintSettings`. ^rst-f6f116863d5d1a3a

# Introduction

Section anchor. ^rst-1a318134187f983a

Brushes are the main way of interacting with any painting and sculpting mode. By click & dragging in the 3D Viewport
(or the Image Editor when using [Texture Paint](../texture_paint/index.md)), the active brush creates a
[stroke](stroke.md) with a certain effect, depending on the used brush settings. Brushes are
used as brush assets and stored in asset libraries, which makes it easy to reuse and share them. Typically they have a
preview image and a name that indicate the effect they create.

**Tip**
It is highly recommended to use a [Graphics Tablet](../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7)
for a better brush feel and additional features.

Reference anchor: `brush-introduction-accessing-brushes`. ^rst-5051cdc6da960fd4

## Accessing Brushes

Section anchor. ^rst-9d68516912a2fa20

In modes that use painting or sculpting functionality, the [Asset Shelf](../../interface/window_system/regions.md#^rst-4ae633f2a64f9d9e) of the 3D
Viewport and Image Editor displays brush assets that can be used in that mode. Clicking a brush asset will activate
the Brush Tool if necessary, with the clicked brush set.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_introduction_brush-asset-shelf.png).
> Figure option: :align: center
The Asset Shelf of the 3D Viewport, providing access to brush assets.

This asset shelf is also available as popup in the [Tool Settings](../../interface/window_system/regions.md#^rst-e8358fd47faa5503), the
[Sidebar](../../interface/window_system/regions.md#^rst-c22970fcbe61abc1), [Properties](../../editors/properties_editor.md) and using a shortcut.

**UI reference**
:Mode:      All Paint Modes
:Header:    **Tool Settings**
:Panel:     **Sidebar → Tool → Brush Asset**,
**Properties → Tool → Brush Asset**
- :Shortcut:  **Shift-Spacebar**

## Brush Control

Section anchor. ^rst-dcb53811eee39f44

These are the most common hotkeys for controlling the brush.

- Set brush size **F**
- Set brush strength **Shift-F**
- Rotate brush texture / Set brush weight **Ctrl-F**

After pressing these hotkeys, you can then either adjust the value interactively or by typing in numbers.
Move the mouse right or left to increase/reduce the value
(additionally with precision (**Shift**) and/or snapping (**Ctrl**) activated).
Finally confirm (**LMB**, **Return**) or cancel (**RMB**, **Esc**).

You can also invert the brush direction/effect by holding **Ctrl**.

## Custom Brush Shortcuts

Section anchor. ^rst-f7c6c9c14af8538a

To give a brush a shortcut, simply right click it in the asset shelf or brush selector popup, and
select *Assign Shortcut*. To modify or remove an existing shortcut, select *Change Shortcut* or
*Remove Shortcut* accordingly.

## Brush Assets

Section anchor. ^rst-504a9dc39fd80d9c

Brushes are used as assets, and stored in [asset libraries](../../files/asset_libraries/introduction.md). This makes the
brushes shared across project files. All available brush assets can be displayed in the
[Asset Browser](../../editors/asset_browser.md), which also provides ways to organize them.

Blender comes bundled with a number of brushes in the `Essentials` asset library. These can be customized into all
kinds of custom brushes by duplicating them (see [Brush Editing](brush_management.md)).

While it's possible to have brush data-blocks that are local to the file and not marked as assets, such brushes cannot
be activated for actual painting or sculpting. Use the `Mark as Asset` operator to make them brush assets that can be
activated.

## Brush Tool

Section anchor. ^rst-00dcffacc83b8f61

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_introduction_brush-tool.png).
> Figure option: :align: right
The *Brush* tool.

Painting or sculpting with brushes requires the brush tool to be active. Activating a brush from an
asset shelf or brush selector also activates the brush tool for convenience.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/brush/introduction.html)
