---
title: "Godot 4.7 - FogMaterial"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_fogmaterial.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_fogmaterial.rst) · [Unmodified local source](../../Source%20Files/classes/class_fogmaterial.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# FogMaterial


**Inherits:** [Material](class_material.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A material that controls how volumetric fog is rendered, to be assigned to a [FogVolume](class_fogvolume.md).



## Description


A [Material](class_material.md) resource that can be used by [FogVolume](class_fogvolume.md)\ s to draw volumetric effects.

If you need more advanced effects, use a custom [fog shader](../tutorials/shaders/shader_reference/fog_shader.md).



## Properties




```text
+-----------------------------------+--------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`         | :ref:`albedo<class_FogMaterial_property_albedo>`                   | ``Color(1, 1, 1, 1)`` |
+-----------------------------------+--------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`         | :ref:`density<class_FogMaterial_property_density>`                 | ``1.0``               |
+-----------------------------------+--------------------------------------------------------------------+-----------------------+
| :ref:`Texture3D<class_Texture3D>` | :ref:`density_texture<class_FogMaterial_property_density_texture>` |                       |
+-----------------------------------+--------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`         | :ref:`edge_fade<class_FogMaterial_property_edge_fade>`             | ``0.1``               |
+-----------------------------------+--------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`         | :ref:`emission<class_FogMaterial_property_emission>`               | ``Color(0, 0, 0, 1)`` |
+-----------------------------------+--------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`         | :ref:`height_falloff<class_FogMaterial_property_height_falloff>`   | ``0.0``               |
+-----------------------------------+--------------------------------------------------------------------+-----------------------+
```



----



## Property Descriptions






- |void| **set_albedo**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_albedo**\ (\ )

The single-scattering [Color](class_color.md) of the [FogVolume](class_fogvolume.md). Internally, `albedo` is converted into single-scattering, which is additively blended with other [FogVolume](class_fogvolume.md)\ s and the [Environment.volumetric_fog_albedo](class_environment.md).


----





- |void| **set_density**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_density**\ (\ )

The density of the [FogVolume](class_fogvolume.md). Denser objects are more opaque, but may suffer from under-sampling artifacts that look like stripes. Negative values can be used to subtract fog from other [FogVolume](class_fogvolume.md)\ s or global volumetric fog.

**Note:** Due to limited precision, `density` values between `-0.001` and `0.001` (exclusive) act like `0.0`. This does not apply to [Environment.volumetric_fog_density](class_environment.md).


----





- |void| **set_density_texture**\ (\ value\: [Texture3D](class_texture3d.md)\ )
- [Texture3D](class_texture3d.md) **get_density_texture**\ (\ )

The 3D texture that is used to scale the `density` of the [FogVolume](class_fogvolume.md). This can be used to vary fog density within the [FogVolume](class_fogvolume.md) with any kind of static pattern. For animated effects, consider using a custom [fog shader](../tutorials/shaders/shader_reference/fog_shader.md).


----





- |void| **set_edge_fade**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_edge_fade**\ (\ )

The hardness of the edges of the [FogVolume](class_fogvolume.md). A higher value will result in softer edges, while a lower value will result in harder edges.


----





- |void| **set_emission**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_emission**\ (\ )

The [Color](class_color.md) of the light emitted by the [FogVolume](class_fogvolume.md). Emitted light will not cast light or shadows on other objects, but can be useful for modulating the [Color](class_color.md) of the [FogVolume](class_fogvolume.md) independently from light sources.


----





- |void| **set_height_falloff**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_height_falloff**\ (\ )

The rate by which the height-based fog decreases in density as height increases in world space. A high falloff will result in a sharp transition, while a low falloff will result in a smoother transition. A value of `0.0` results in uniform-density fog. The height threshold is determined by the height of the associated [FogVolume](class_fogvolume.md).

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Material](class_material.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [FogVolume](class_fogvolume.md) · [Color](class_color.md) · [float](class_float.md) · [Texture3D](class_texture3d.md) · [Environment](class_environment.md) · [Fog shaders](../tutorials/shaders/shader_reference/fog_shader.md)
