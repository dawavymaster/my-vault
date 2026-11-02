---
title: "Godot 4.7 - ResourceImporter"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_resourceimporter.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_resourceimporter.rst) · [Unmodified local source](../../Source%20Files/classes/class_resourceimporter.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ResourceImporter


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [EditorImportPlugin](class_editorimportplugin.md), [ResourceImporterBitMap](https://docs.godotengine.org/en/4.7/classes/class_resourceimporterbitmap.html), [ResourceImporterBMFont](https://docs.godotengine.org/en/4.7/classes/class_resourceimporterbmfont.html), [ResourceImporterCSVTranslation](class_resourceimportercsvtranslation.md), [ResourceImporterDynamicFont](class_resourceimporterdynamicfont.md), [ResourceImporterImage](https://docs.godotengine.org/en/4.7/classes/class_resourceimporterimage.html), [ResourceImporterImageFont](class_resourceimporterimagefont.md), [ResourceImporterLayeredTexture](class_resourceimporterlayeredtexture.md), [ResourceImporterMP3](class_resourceimportermp3.md), [ResourceImporterOBJ](class_resourceimporterobj.md), [ResourceImporterOggVorbis](class_resourceimporteroggvorbis.md), [ResourceImporterScene](class_resourceimporterscene.md), [ResourceImporterShaderFile](https://docs.godotengine.org/en/4.7/classes/class_resourceimportershaderfile.html), [ResourceImporterSVG](class_resourceimportersvg.md), [ResourceImporterTexture](class_resourceimportertexture.md), [ResourceImporterTextureAtlas](class_resourceimportertextureatlas.md), [ResourceImporterWAV](class_resourceimporterwav.md)

Base class for resource importers.



## Description


This is the base class for Godot's resource importers. To implement your own resource importers using editor plugins, see [EditorImportPlugin](class_editorimportplugin.md).



## Tutorials


- [Import plugins](../tutorials/plugins/editor/import_plugins.md)



## Methods




```text
+---------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`_get_build_dependencies<class_ResourceImporter_private_method__get_build_dependencies>`\ (\ path\: :ref:`String<class_String>`\ ) |virtual| |const| |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **ImportOrder**: `🔗`




The default import order.




The import order for scenes, which ensures scenes are imported *after* all other core resources such as textures. Custom importers should generally have an import order lower than `100` to avoid issues when importing scenes that rely on custom resources.


----



## Method Descriptions





Called when the engine compilation profile editor wants to check what build options an imported resource needs. For example, [ResourceImporterDynamicFont](class_resourceimporterdynamicfont.md) has a property called [ResourceImporterDynamicFont.multichannel_signed_distance_field](class_resourceimporterdynamicfont.md), that depends on the engine to be build with the "msdfgen" module. If that resource happened to be a custom one, it would be handled like this:


```text
func _get_build_dependencies(path):
    var resource = load(path)
    var dependencies = PackedStringArray()

    if resource.multichannel_signed_distance_field:
        dependencies.push_back("module_msdfgen_enabled")

    return dependencies
```

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [EditorImportPlugin](class_editorimportplugin.md) · [ResourceImporterCSVTranslation](class_resourceimportercsvtranslation.md) · [ResourceImporterDynamicFont](class_resourceimporterdynamicfont.md) · [ResourceImporterImageFont](class_resourceimporterimagefont.md) · [ResourceImporterLayeredTexture](class_resourceimporterlayeredtexture.md) · [ResourceImporterMP3](class_resourceimportermp3.md) · [ResourceImporterOBJ](class_resourceimporterobj.md) · [ResourceImporterOggVorbis](class_resourceimporteroggvorbis.md) · [ResourceImporterScene](class_resourceimporterscene.md) · [ResourceImporterSVG](class_resourceimportersvg.md) · [ResourceImporterTexture](class_resourceimportertexture.md) · [ResourceImporterTextureAtlas](class_resourceimportertextureatlas.md) · [ResourceImporterWAV](class_resourceimporterwav.md) · [PackedStringArray](class_packedstringarray.md) · [String](class_string.md) · [Import plugins](../tutorials/plugins/editor/import_plugins.md)
