---
title: "Godot 4.7 - ResourceImporterTextureAtlas"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_resourceimportertextureatlas.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_resourceimportertextureatlas.rst) · [Unmodified local source](../../Source%20Files/classes/class_resourceimportertextureatlas.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ResourceImporterTextureAtlas


**Inherits:** [ResourceImporter](class_resourceimporter.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Imports a collection of textures from a PNG image into an optimized [AtlasTexture](class_atlastexture.md) for 2D rendering.



## Description


This imports a collection of textures from a PNG image into an [AtlasTexture](class_atlastexture.md) or 2D [ArrayMesh](class_arraymesh.md). This can be used to save memory when importing 2D animations from spritesheets. Texture atlases are only supported in 2D rendering, not 3D. See also [ResourceImporterTexture](class_resourceimportertexture.md) and [ResourceImporterLayeredTexture](class_resourceimporterlayeredtexture.md).

**Note:** **ResourceImporterTextureAtlas** does not handle importing [TileSetAtlasSource](class_tilesetatlassource.md), which is created using the [TileSet](class_tileset.md) editor instead.



## Properties




```text
+-----------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`String<class_String>` | :ref:`atlas_file<class_ResourceImporterTextureAtlas_property_atlas_file>`                                       | ``""``    |
+-----------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`crop_to_region<class_ResourceImporterTextureAtlas_property_crop_to_region>`                               | ``false`` |
+-----------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`       | :ref:`import_mode<class_ResourceImporterTextureAtlas_property_import_mode>`                                     | ``0``     |
+-----------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`trim_alpha_border_from_region<class_ResourceImporterTextureAtlas_property_trim_alpha_border_from_region>` | ``true``  |
+-----------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
```



----



## Property Descriptions





Path to the atlas spritesheet. This *must* be set to valid path to a PNG image. Otherwise, the atlas will fail to import.


----




If `true`, discards empty areas from the atlas. This only affects final sprite positioning, not storage. See also `trim_alpha_border_from_region`.

**Note:** Only effective if `import_mode` is **Region**.


----




**Region:** Imports the atlas in an [AtlasTexture](class_atlastexture.md) resource, which is rendered as a rectangle. This is fast to render, but transparent areas still have to be rendered if they can't be trimmed effectively by `trim_alpha_border_from_region`. This can reduce performance when rendering large sprites on screen.

**Mesh:** Imports the atlas as an [ArrayMesh](class_arraymesh.md) resource, keeping the original bitmap visible (but rendered as a polygon). This can be used to reduce fill rate when rendering large transparent sprites, at the cost of slower rendering if there are little to no transparent areas in the sprite.


----




If `true`, trims the region to exclude fully transparent pixels using a clipping rectangle (which is never rotated). This can be used to save memory. See also `crop_to_region`.

**Note:** Only effective if `import_mode` is **Region**.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [ResourceImporter](class_resourceimporter.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AtlasTexture](class_atlastexture.md) · [ArrayMesh](class_arraymesh.md) · [ResourceImporterTexture](class_resourceimportertexture.md) · [ResourceImporterLayeredTexture](class_resourceimporterlayeredtexture.md) · [TileSetAtlasSource](class_tilesetatlassource.md) · [TileSet](class_tileset.md) · [String](class_string.md) · [bool](class_bool.md) · [int](class_int.md)
