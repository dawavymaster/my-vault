---
title: "Godot 4.7 - Sky"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_sky.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_sky.rst) · [Unmodified local source](../../Source%20Files/classes/class_sky.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Sky


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Defines a 3D environment's background by using a [Material](class_material.md).



## Description


The **Sky** class uses a [Material](class_material.md) to render a 3D environment's background and the light it emits by updating the reflection/radiance cubemaps.



## Properties




```text
+--------------------------------------------+--------------------------------------------------------+-------+
| :ref:`ProcessMode<enum_Sky_ProcessMode>`   | :ref:`process_mode<class_Sky_property_process_mode>`   | ``0`` |
+--------------------------------------------+--------------------------------------------------------+-------+
| :ref:`RadianceSize<enum_Sky_RadianceSize>` | :ref:`radiance_size<class_Sky_property_radiance_size>` | ``3`` |
+--------------------------------------------+--------------------------------------------------------+-------+
| :ref:`Material<class_Material>`            | :ref:`sky_material<class_Sky_property_sky_material>`   |       |
+--------------------------------------------+--------------------------------------------------------+-------+
```



----



## Enumerations




enum **RadianceSize**: `🔗`




Radiance texture size is 32×32 pixels.




Radiance texture size is 64×64 pixels.




Radiance texture size is 128×128 pixels.




Radiance texture size is 256×256 pixels.




Radiance texture size is 512×512 pixels.




Radiance texture size is 1024×1024 pixels.




Radiance texture size is 2048×2048 pixels.




Represents the size of the `RadianceSize` enum.


----



enum **ProcessMode**: `🔗`




Automatically selects the appropriate process mode based on your sky shader. If your shader uses `TIME` or `POSITION`, this will use `PROCESS_MODE_REALTIME`. If your shader uses any of the `LIGHT_*` variables or any custom uniforms, this uses `PROCESS_MODE_INCREMENTAL`. Otherwise, this defaults to `PROCESS_MODE_QUALITY`.




Uses high quality importance sampling to process the radiance map. In general, this results in much higher quality than `PROCESS_MODE_REALTIME` but takes much longer to generate. This should not be used if you plan on changing the sky at runtime. If you are finding that the reflection is not blurry enough and is showing sparkles or fireflies, try increasing [ProjectSettings.rendering/reflections/sky_reflections/ggx_samples](class_projectsettings.md).




Uses the same high quality importance sampling to process the radiance map as `PROCESS_MODE_QUALITY`, but updates over several frames. The number of frames is determined by [ProjectSettings.rendering/reflections/sky_reflections/roughness_layers](class_projectsettings.md). Use this when you need highest quality radiance maps, but have a sky that updates slowly.




Uses the fast filtering algorithm to process the radiance map. In general this results in lower quality, but substantially faster run times. If you need better quality, but still need to update the sky every frame, consider turning on [ProjectSettings.rendering/reflections/sky_reflections/fast_filter_high_quality](class_projectsettings.md).

**Note:** The fast filtering algorithm is limited to 256×256 cubemaps, so `radiance_size` must be set to `RADIANCE_SIZE_256`. Otherwise, a warning is printed and the overridden radiance size is ignored.


----



## Property Descriptions






- |void| **set_process_mode**\ (\ value\: `ProcessMode`\ )
- `ProcessMode` **get_process_mode**\ (\ )

The method for generating the radiance map from the sky. The radiance map is a cubemap with increasingly blurry versions of the sky corresponding to different levels of roughness. Radiance maps can be expensive to calculate.


----





- |void| **set_radiance_size**\ (\ value\: `RadianceSize`\ )
- `RadianceSize` **get_radiance_size**\ (\ )

The **Sky**'s radiance map size. The higher the radiance map size, the more detailed the lighting from the **Sky** will be.

**Note:** Some hardware will have trouble with higher radiance sizes, especially `RADIANCE_SIZE_512` and above. Only use such high values on high-end hardware.


----





- |void| **set_material**\ (\ value\: [Material](class_material.md)\ )
- [Material](class_material.md) **get_material**\ (\ )

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Material](class_material.md) · [ProjectSettings](class_projectsettings.md) · [ProceduralSkyMaterial](class_proceduralskymaterial.md) · [PhysicalSkyMaterial](class_physicalskymaterial.md) · [ShaderMaterial](class_shadermaterial.md)
