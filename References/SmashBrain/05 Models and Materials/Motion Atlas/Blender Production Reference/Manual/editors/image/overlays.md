---
title: "Image Overlays"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/image/overlays.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/overlays.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/overlays.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.SpaceImageOverlay`. ^rst-b4337dedffa07b10

# Image Overlays

Section anchor. ^rst-414f73bdcf79d6c2

The Overlays pop-over configures the overlays that are displayed on top of images.
In the header, there is a button to turn off all overlays for the Image Editor.
This option also toggles the visibility of [UDIM](../../modeling/meshes/uv/workflows/udims.md)
tile information.

The options that are visible in the pop-over depend on the Image Editor mode.
The following overlay categories are available:

## Guides

Section anchor. ^rst-8a2d7b0c5b21adaa

**Grid**
Show the grid.

**Over Image**
Show the grid on top of the image rather than behind it.

**Grid Shape Source**
How the row and column counts are determined.

- :Dynamic: The grid starts at 8×8 cells that are automatically subdivided further as you zoom in.
- :Fixed: The row and column counts are fixed and can be configured manually.
- :Pixel: Each grid cell matches one image pixel.

**Fixed Subdivisions X, Y**
Number of columns/rows in the grid.

**Tiles X, Y**
The number of [UDIM](../../modeling/meshes/uv/workflows/udims.md)
tile grids to display in each cardinal direction.

## Image

Section anchor. ^rst-1462fcc1d5950583

**Show Metadata**
Displays metadata about the selected Render Result. See the Output tab's
[Metadata](../../render/output/properties/metadata.md) panel to change what metadata to include.

Reference anchor: `editors-image-overlays-guides`. ^rst-e84a937f23ac0cf2

## Guides

Section anchor. ^rst-ce7b400bfde85506

The following properties are only available when displaying the *Viewer Node* image
in the *Image Editor* set to *View* or *Mask* mode.

Reference anchor: `bpy.types.SpaceImageOverlay.show_text_info`. ^rst-bd87b8a188197687

**Text Info**
Displays overlay text showing information about the active Viewer node:

  - **Render Size**: The resolution of the final render output.
This is defined in the [Output Properties](../../render/output/properties/format.md#^rst-9c357f9e1e67a23d).
  - **Image Size**: The resolution of the image currently displayed in the Viewer node.

Reference anchor: `bpy.types.SpaceImageOverlay.show_render_size`. ^rst-2a1452e7b4e341f6

**Render Region**
Displays a border showing the final render region defined in the scene.
Space outside the render region appear shaded for reference.

Reference anchor: `bpy.types.SpaceImageOverlay.passepartout_alpha`. ^rst-67e6dc4ca0b38b0c

**Passepartout Alpha**
Controls the opacity of the shaded area outside the render region.
Higher values darken the outside area more, making the render region stand out.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/overlays.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/image/overlays.html)
