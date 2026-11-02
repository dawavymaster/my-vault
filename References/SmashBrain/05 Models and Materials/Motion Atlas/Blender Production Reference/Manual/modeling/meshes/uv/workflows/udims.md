---
title: "UDIMs"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/uv/workflows/udims.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/workflows/udims.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/workflows/udims.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# UDIMs

Section anchor. ^rst-08b3704e19df1276

Using UV maps can have one disadvantage, they consist of one texture for the entire mesh.
Most of the time this is sufficient but the disadvantage is that the texture is one resolution for the entire mesh.
This causes issues if you have a very large mesh with geometry of different importance.
When using a singular texture, the resolution might be too low to cover larger UV islands
while being inefficient for smaller, less important islands.

UDIM offers a solution to this by being able to spread UV islands across several different textures.
UDIM which stands for U DIMension is based on a tile system
where each tile is a different texture in the overall UDIM texture array.
Basically each tile consists of its own UV space (0-1, 1-2, 2-3) and has its own image assigned to that tile.
Tiles are managed in the [UDIM Tiles](udims.md#^rst-9c821744ca0408e6) panel where they can have a generated image assigned to them.
Generally, you create several textures of different resolutions;
for example, you may have a 4k resolution texture for the major details,
and 2k and/or 1k textures for less important details.

The UDIM array consists of one main tile, this tile is given the index number of `1001`.
The next tile that gets added will be `1002` and will be placed to the right of the main tile.
The overall UDIM array is ten tiles wide, so tiles `1001` through `1010` are created on the first row.
After ten tiles a new row of tiles is started above the main tile; so `1011` will be placed directly above `1001`.

## Workflow

Section anchor. ^rst-e9ce40f0ae027ddd

To start using a UDIM workflow, you should unwrap a mesh as you would for any other UV map.
After that you should decide how many textures you want to split your UV map into.
This will be different for every mesh and workflow but a good minimum is 3: one 4k, one 2k, and one 1k image.
Then create the desired textures to match how many textures you want.

After this it is the same process of moving UVs to the appropriate tile
and scaling and managing them like any other UV map.
See [Layout Workflow](layout.md) for information on laying out UVs.

When the UVs are correctly set up across the multiple UV islands it is time to add proper textures to the UDIM array.
Currently, existing textures cannot be added to a tile,
to fill a tile with an existing texture you first must:

1. Create the desired tiles.
1. Save the image.
1. Replace the saved image file with the desired texture by deleting the file
    and replacing it with a new image file, keeping the old file name.
    Or by opening the image in another application and modifying the contents of the image.

Other than using a third-party application to edit the UDIM texture it is possible to paint on UDIM textures.
This works for either 2D Painting or [3D Painting](../../../../sculpt_paint/texture_paint/index.md).

## File Substitution Tokens

Section anchor. ^rst-f9787e52a5595485

Substitution tokens are special sequences of characters in a filename
that can be replaced with more meaningful and context aware information.
In this case, tokens are identified by being text wrapped in angle bracket characters.

This substitution is used while loading or saving an image
to automatically identify the tile associated with a particular texture in the UDIM array.

The following tokens are supported:

- `<UDIM>`: A 4-digit notation calculated as [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/workflows/udims.rst).
- `<UVTILE>`: A notation defined as [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/workflows/udims.rst).

Examples:

- `monster-basecolor.<UDIM>.png` will load/save files like `monster-basecolor.1021.png` etc.
- `monster-basecolor.<UVTILE>.png` will load/save files like `monster-basecolor.u1_v3.png` etc.

Reference anchor: `bpy.ops.image.tile`. ^rst-db443b52f26513e3

Reference anchor: `bpy.types.UDIMTiles`. ^rst-8e1f413f47d140c0

## UDIM Tiles

Section anchor. ^rst-9c821744ca0408e6

**UI reference**
:Editor:    Image Editor, UV Editor
:Mode:      All Modes
:Panel:     **Sidebar → Image → UDIM Tiles**
In this panel UDIM tiles are managed;
new tiles can be added, tiles can be removed, or tiles can be filled with a generated texture.

**UDIM Tile List**
List all UDIM tiles associated with the main index (`1000` tile).
Double clicking on the tile name allows you to alter the tiles *Label*.

**[icon omitted: add] Add Tile**
Adds new UDIM tiles to the group.

**Number**
The starting tile index number.
UDIMs must start with the `1001` tile and typically increase in incremental order.
**Count**
The number of tiles to add.
**Label**
An optional label can be used instead of the index number.
These labels are shown in the 2D Viewport.
**Fill**
Occupy the UDIM tile with a generated image; see *Fill Tile* below.

**[icon omitted: remove] Remove Tile**
Deletes the selected UDIM tile from the group.
If this tile is not saved and contains data, that data will be lost.

**Fill Tile**
Occupy the UDIM tile with a [Generated Image](../../../../editors/image/image_settings.md#^rst-b34210d491582ac2).

**Warning**
If a tile is not filled, it will not be saved with the image.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/workflows/udims.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/uv/workflows/udims.html)
