---
title: "Godot 4.7 - GLTFAnimation"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gltfanimation.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gltfanimation.rst) · [Unmodified local source](../../Source%20Files/classes/class_gltfanimation.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GLTFAnimation


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)


	There is currently no description for this class. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!



## Tutorials


- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)



## Properties




```text
+-----------------------------+------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`loop<class_GLTFAnimation_property_loop>`                   | ``false`` |
+-----------------------------+------------------------------------------------------------------+-----------+
| :ref:`String<class_String>` | :ref:`original_name<class_GLTFAnimation_property_original_name>` | ``""``    |
+-----------------------------+------------------------------------------------------------------+-----------+
```




## Methods




```text
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>` | :ref:`get_additional_data<class_GLTFAnimation_method_get_additional_data>`\ (\ extension_name\: :ref:`StringName<class_StringName>`\ )                                                  |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_additional_data<class_GLTFAnimation_method_set_additional_data>`\ (\ extension_name\: :ref:`StringName<class_StringName>`, additional_data\: :ref:`Variant<class_Variant>`\ ) |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_loop**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_loop**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_original_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_original_name**\ (\ )

The original name of the animation.


----



## Method Descriptions





Gets additional arbitrary data in this **GLTFAnimation** instance. This can be used to keep per-node state data in [GLTFDocumentExtension](class_gltfdocumentextension.md) classes, which is important because they are stateless.

The argument should be the [GLTFDocumentExtension](class_gltfdocumentextension.md) name (does not have to match the extension name in the glTF file), and the return value can be anything you set. If nothing was set, the return value is `null`.


----



|void| **set_additional_data**\ (\ extension_name\: [StringName](class_stringname.md), additional_data\: [Variant](class_variant.md)\ ) `🔗`

Sets additional arbitrary data in this **GLTFAnimation** instance. This can be used to keep per-node state data in [GLTFDocumentExtension](class_gltfdocumentextension.md) classes, which is important because they are stateless.

The first argument should be the [GLTFDocumentExtension](class_gltfdocumentextension.md) name (does not have to match the extension name in the glTF file), and the second argument can be anything you want.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [bool](class_bool.md) · [String](class_string.md) · [Variant](class_variant.md) · [StringName](class_stringname.md) · [GLTFDocumentExtension](class_gltfdocumentextension.md) · [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)
