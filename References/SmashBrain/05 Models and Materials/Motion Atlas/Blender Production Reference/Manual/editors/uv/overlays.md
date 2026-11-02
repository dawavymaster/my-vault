---
title: "UV Overlays"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/uv/overlays.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/overlays.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/overlays.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# UV Overlays

Section anchor. ^rst-6b1dbf18593df943

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_uv_overlays.png).
> Figure option: :align: right
The Overlays pop-over.

In the header, there is a button to turn off all overlays for the UV Editor.
This option also toggles the visibility of [UDIM](../../modeling/meshes/uv/workflows/udims.md)
tile information.

The drop-down button opens a pop-over with more detailed settings.
The following categories are available:

## Guides

Section anchor. ^rst-401caa130a9e8eb3

Reference anchor: `bpy.types.SpaceImageOverlay.show_grid_background`. ^rst-b6edaca623dc9f78

**Grid**
Show the grid.

Reference anchor: `bpy.types.SpaceUVEditor.show_grid_over_image`. ^rst-c0954145f1bcd7aa

**Over Image**
Show the grid on top of the image rather than behind it.

Reference anchor: `bpy.types.SpaceUVEditor.grid_shape_source`. ^rst-16ca96bec0c6ac7a

**Grid Shape Source**
How the row and column counts are determined.

- :Dynamic: The grid starts at 8×8 cells that are automatically subdivided further as you zoom in.
- :Fixed: The row and column counts are fixed and can be configured manually.
- :Pixel: Each grid cell matches one image pixel.

Reference anchor: `bpy.types.SpaceUVEditor.custom_grid_subdivisions`. ^rst-88611ab7431e8bca

**Fixed Subdivisions X, Y**
Number of columns/rows in the grid.

Reference anchor: `bpy.types.SpaceUVEditor.tile_grid_shape`. ^rst-83080474b215a0c0

**Tiles X, Y**
The number of [UDIM](../../modeling/meshes/uv/workflows/udims.md)
tile grids to display in each cardinal direction.

## UV Stretch

Section anchor. ^rst-68e53ab405cb6193

Reference anchor: `bpy.types.SpaceUVEditor.show_stretch`. ^rst-626eb4fc31c56cac

**Display Stretch**
Visualize UV distortion by comparing the UV mapping to the original 3D mesh.

Blue indicates little distortion, while red indicates high distortion.

Reference anchor: `bpy.types.SpaceUVEditor.display_stretch_type`. ^rst-d11f07d6bb2bf058

**Display Stretch Type**
Method used to measure distortion.

**:Angle:**
Compare the angles of mesh faces with their corresponding UV faces.
This highlights angular distortion introduced by the UV mapping.
**:Area:**
Compare the area of mesh faces with their corresponding UV faces.
This highlights differences in scale between the 3D mesh and the UV layout.

Reference anchor: `bpy.types.SpaceUVEditor.stretch_opacity`. ^rst-4703421ab7380bf7

**Opacity**
Adjust the opacity of the stretch visualization overlay.

## Geometry

Section anchor. ^rst-c0fd96b25deb613d

Reference anchor: `bpy.types.SpaceUVEditor.show_uv`. ^rst-7ff13fe3db406a5c

**Display UVs **Object Mode****
Show the active UV map as an overlay in the UV Editor.

Reference anchor: `bpy.types.SpaceUVEditor.uv_face_opacity`. ^rst-1b1209a457a1cf59

**Faces**
Adjust the opacity of face fill colors in UV overlays.

Reference anchor: `bpy.types.SpaceUVEditor.uv_edge_opacity`. ^rst-7434f36996f732cd

**Edges**
Adjust the opacity of edge colors in UV overlays.

Reference anchor: `bpy.types.SpaceUVEditor.uv_opacity`. ^rst-6484c95c64732d97

**UV Opacity **Edit Mode****
Opacity of edges and faces.

Reference anchor: `bpy.types.SpaceUVEditor.edge_display_type`. ^rst-f8efbc6e5804c23c

**Display As **Edit Mode****
Control how edges are shown.

- :Outline: Display edges in gray with a black outline.
- :Dash: Display edges as dashed black-gray lines.
- :Black: Display edges in black.
- :White: Display edges in white.

Reference anchor: `bpy.types.SpaceUVEditor.show_modified_edges`. ^rst-babc30522976bbae

**Modified Edges **Edit Mode****
Additionally show the edges as they look after applying modifiers (in gray).

Reference anchor: `bpy.types.SpaceUVEditor.show_faces`. ^rst-87a71273fb34f60a

**Faces **Edit Mode****
Display faces over the image.

## Image

Section anchor. ^rst-8d741291cc3b3f1a

Reference anchor: `bpy.types.SpaceUVEditor.show_metadata`. ^rst-fb91ccf6ce7b62e4

**Show Metadata**
Display metadata about the selected Render Result. See the Output tab's
[Metadata](../../render/output/properties/metadata.md) panel to change what metadata to include.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/overlays.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/uv/overlays.html)
