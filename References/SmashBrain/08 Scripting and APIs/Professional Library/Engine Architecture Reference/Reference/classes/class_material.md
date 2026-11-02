---
title: "Godot 4.7 - Material"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_material.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_material.rst) · [Unmodified local source](../../Source%20Files/classes/class_material.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Material


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [BaseMaterial3D](class_basematerial3d.md), [BlitMaterial](https://docs.godotengine.org/en/4.7/classes/class_blitmaterial.html), [CanvasItemMaterial](class_canvasitemmaterial.md), [FogMaterial](class_fogmaterial.md), [PanoramaSkyMaterial](https://docs.godotengine.org/en/4.7/classes/class_panoramaskymaterial.html), [ParticleProcessMaterial](class_particleprocessmaterial.md), [PhysicalSkyMaterial](class_physicalskymaterial.md), [PlaceholderMaterial](https://docs.godotengine.org/en/4.7/classes/class_placeholdermaterial.html), [ProceduralSkyMaterial](class_proceduralskymaterial.md), [ShaderMaterial](class_shadermaterial.md)

Virtual base class for applying visual properties to an object, such as color and roughness.



## Description


**Material** is a base resource used for coloring and shading geometry. All materials inherit from it and almost all [VisualInstance3D](class_visualinstance3d.md) derived nodes carry a **Material**. A few flags and parameters are shared between all material types and are configured here.

Importantly, you can inherit from **Material** to create your own custom material type in script or in GDExtension.



## Tutorials


- [3D Material Testers Demo](https://godotengine.org/asset-library/asset/2742)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+---------------------------------+-----------------------------------------------------------------+
| :ref:`Material<class_Material>` | :ref:`next_pass<class_Material_property_next_pass>`             |
+---------------------------------+-----------------------------------------------------------------+
| :ref:`int<class_int>`           | :ref:`render_priority<class_Material_property_render_priority>` |
+---------------------------------+-----------------------------------------------------------------+
```




## Methods




```text
+---------------------------------+-----------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`         | :ref:`_can_do_next_pass<class_Material_private_method__can_do_next_pass>`\ (\ ) |virtual| |const|               |
+---------------------------------+-----------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`         | :ref:`_can_use_render_priority<class_Material_private_method__can_use_render_priority>`\ (\ ) |virtual| |const| |
+---------------------------------+-----------------------------------------------------------------------------------------------------------------+
| :ref:`Mode<enum_Shader_Mode>`   | :ref:`_get_shader_mode<class_Material_private_method__get_shader_mode>`\ (\ ) |virtual| |required| |const|      |
+---------------------------------+-----------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`           | :ref:`_get_shader_rid<class_Material_private_method__get_shader_rid>`\ (\ ) |virtual| |required| |const|        |
+---------------------------------+-----------------------------------------------------------------------------------------------------------------+
| :ref:`Resource<class_Resource>` | :ref:`create_placeholder<class_Material_method_create_placeholder>`\ (\ ) |const|                               |
+---------------------------------+-----------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`inspect_native_shader_code<class_Material_method_inspect_native_shader_code>`\ (\ )                       |
+---------------------------------+-----------------------------------------------------------------------------------------------------------------+
```



----



## Constants




**RENDER_PRIORITY_MAX** = `127` `🔗`

Maximum value for the `render_priority` parameter.



**RENDER_PRIORITY_MIN** = `-128` `🔗`

Minimum value for the `render_priority` parameter.


----



## Property Descriptions






- |void| **set_next_pass**\ (\ value\: `Material`\ )
- `Material` **get_next_pass**\ (\ )

Sets the **Material** to be used for the next pass. This renders the object again using a different material.

**Note:** `next_pass` materials are not necessarily drawn immediately after the source **Material**. Draw order is determined by material properties, `render_priority`, and distance to camera.

**Note:** This only applies to [StandardMaterial3D](https://docs.godotengine.org/en/4.7/classes/class_standardmaterial3d.html)\ s and [ShaderMaterial](class_shadermaterial.md)\ s with type "Spatial".


----





- |void| **set_render_priority**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_render_priority**\ (\ )

Sets the render priority for objects in 3D scenes. Higher priority objects will be sorted in front of lower priority objects. In other words, all objects with `render_priority` `1` will render on top of all objects with `render_priority` `0`.

**Note:** This only applies to [StandardMaterial3D](https://docs.godotengine.org/en/4.7/classes/class_standardmaterial3d.html)\ s and [ShaderMaterial](class_shadermaterial.md)\ s with type "Spatial".

**Note:** This will not impact how transparent objects are sorted relative to opaque objects or how dynamic meshes will be sorted relative to other opaque meshes. This is because all transparent objects are drawn after all opaque objects and all dynamic opaque meshes are drawn before other opaque meshes.


----



## Method Descriptions





Only exposed for the purpose of overriding. You cannot call this function directly. Used internally to determine if `next_pass` should be shown in the editor or not.


----




Only exposed for the purpose of overriding. You cannot call this function directly. Used internally to determine if `render_priority` should be shown in the editor or not.


----




Only exposed for the purpose of overriding. You cannot call this function directly. Used internally by various editor tools.


----




Only exposed for the purpose of overriding. You cannot call this function directly. Used internally by various editor tools. Used to access the RID of the **Material**'s [Shader](class_shader.md).


----




Creates a placeholder version of this resource ([PlaceholderMaterial](https://docs.godotengine.org/en/4.7/classes/class_placeholdermaterial.html)).


----



|void| **inspect_native_shader_code**\ (\ ) `🔗`

Only available when running in the editor. Opens a popup that visualizes the generated shader code, including all variants and internal shader code. See also [Shader.inspect_native_shader_code()](class_shader.md).

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [BaseMaterial3D](class_basematerial3d.md) · [CanvasItemMaterial](class_canvasitemmaterial.md) · [FogMaterial](class_fogmaterial.md) · [ParticleProcessMaterial](class_particleprocessmaterial.md) · [PhysicalSkyMaterial](class_physicalskymaterial.md) · [ProceduralSkyMaterial](class_proceduralskymaterial.md) · [ShaderMaterial](class_shadermaterial.md) · [VisualInstance3D](class_visualinstance3d.md) · [int](class_int.md) · [bool](class_bool.md) · [Shader](class_shader.md) · [RID](class_rid.md)
