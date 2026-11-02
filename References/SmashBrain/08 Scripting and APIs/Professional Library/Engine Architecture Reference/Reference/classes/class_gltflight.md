---
title: "Godot 4.7 - GLTFLight"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gltflight.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gltflight.rst) · [Unmodified local source](../../Source%20Files/classes/class_gltflight.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GLTFLight


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Represents a glTF light.



## Description


Represents a light as defined by the `KHR_lights_punctual` glTF extension.



## Tutorials


- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)

- [KHR_lights_punctual glTF extension spec](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_lights_punctual)



## Properties




```text
+-----------------------------+--------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`   | :ref:`color<class_GLTFLight_property_color>`                       | ``Color(1, 1, 1, 1)`` |
+-----------------------------+--------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`   | :ref:`inner_cone_angle<class_GLTFLight_property_inner_cone_angle>` | ``0.0``               |
+-----------------------------+--------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`   | :ref:`intensity<class_GLTFLight_property_intensity>`               | ``1.0``               |
+-----------------------------+--------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>` | :ref:`light_type<class_GLTFLight_property_light_type>`             | ``""``                |
+-----------------------------+--------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`   | :ref:`outer_cone_angle<class_GLTFLight_property_outer_cone_angle>` | ``0.7853982``         |
+-----------------------------+--------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`   | :ref:`range<class_GLTFLight_property_range>`                       | ``inf``               |
+-----------------------------+--------------------------------------------------------------------+-----------------------+
```




## Methods




```text
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GLTFLight<class_GLTFLight>`   | :ref:`from_dictionary<class_GLTFLight_method_from_dictionary>`\ (\ dictionary\: :ref:`Dictionary<class_Dictionary>`\ ) |static|                                                     |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GLTFLight<class_GLTFLight>`   | :ref:`from_node<class_GLTFLight_method_from_node>`\ (\ light_node\: :ref:`Light3D<class_Light3D>`\ ) |static|                                                                       |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`       | :ref:`get_additional_data<class_GLTFLight_method_get_additional_data>`\ (\ extension_name\: :ref:`StringName<class_StringName>`\ )                                                  |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`set_additional_data<class_GLTFLight_method_set_additional_data>`\ (\ extension_name\: :ref:`StringName<class_StringName>`, additional_data\: :ref:`Variant<class_Variant>`\ ) |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`to_dictionary<class_GLTFLight_method_to_dictionary>`\ (\ ) |const|                                                                                                            |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Light3D<class_Light3D>`       | :ref:`to_node<class_GLTFLight_method_to_node>`\ (\ ) |const|                                                                                                                        |
+-------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_color**\ (\ )

The [Color](class_color.md) of the light in linear space. Defaults to white. A black color causes the light to have no effect.

This value is linear to match glTF, but will be converted to nonlinear sRGB when creating a Godot [Light3D](class_light3d.md) node upon import, or converted to linear when exporting a Godot [Light3D](class_light3d.md) to glTF.


----





- |void| **set_inner_cone_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_inner_cone_angle**\ (\ )

The inner angle of the cone in a spotlight. Must be less than or equal to the outer cone angle.

Within this angle, the light is at full brightness. Between the inner and outer cone angles, there is a transition from full brightness to zero brightness. When creating a Godot [SpotLight3D](class_spotlight3d.md), the ratio between the inner and outer cone angles is used to calculate the attenuation of the light.


----





- |void| **set_intensity**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_intensity**\ (\ )

The intensity of the light. This is expressed in candelas (lumens per steradian) for point and spot lights, and lux (lumens per m²) for directional lights. When creating a Godot light, this value is converted to a unitless multiplier.


----





- |void| **set_light_type**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_light_type**\ (\ )

The type of the light. The values accepted by Godot are "point", "spot", and "directional", which correspond to Godot's [OmniLight3D](class_omnilight3d.md), [SpotLight3D](class_spotlight3d.md), and [DirectionalLight3D](class_directionallight3d.md) respectively.


----





- |void| **set_outer_cone_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_outer_cone_angle**\ (\ )

The outer angle of the cone in a spotlight. Must be greater than or equal to the inner angle.

At this angle, the light drops off to zero brightness. Between the inner and outer cone angles, there is a transition from full brightness to zero brightness. If this angle is a half turn, then the spotlight emits in all directions. When creating a Godot [SpotLight3D](class_spotlight3d.md), the outer cone angle is used as the angle of the spotlight.


----





- |void| **set_range**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_range**\ (\ )

The range of the light, beyond which the light has no effect. glTF lights with no range defined behave like physical lights (which have infinite range). When creating a Godot light, the range is clamped to `4096.0`.


----



## Method Descriptions





Creates a new GLTFLight instance by parsing the given [Dictionary](class_dictionary.md).


----




Create a new GLTFLight instance from the given Godot [Light3D](class_light3d.md) node.


----





	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **set_additional_data**\ (\ extension_name\: [StringName](class_stringname.md), additional_data\: [Variant](class_variant.md)\ ) `🔗`


	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----




Serializes this GLTFLight instance into a [Dictionary](class_dictionary.md).


----




Converts this GLTFLight instance into a Godot [Light3D](class_light3d.md) node.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Color](class_color.md) · [float](class_float.md) · [String](class_string.md) · [Dictionary](class_dictionary.md) · [Light3D](class_light3d.md) · [Variant](class_variant.md) · [StringName](class_stringname.md) · [SpotLight3D](class_spotlight3d.md) · [OmniLight3D](class_omnilight3d.md) · [DirectionalLight3D](class_directionallight3d.md) · [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)
