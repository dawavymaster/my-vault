---
title: "Godot 4.7 - CameraAttributes"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_cameraattributes.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_cameraattributes.rst) · [Unmodified local source](../../Source%20Files/classes/class_cameraattributes.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CameraAttributes


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [CameraAttributesPhysical](class_cameraattributesphysical.md), [CameraAttributesPractical](class_cameraattributespractical.md)

Parent class for camera settings.



## Description


Controls camera-specific attributes such as depth of field and exposure override.

When used in a [WorldEnvironment](class_worldenvironment.md) it provides default settings for exposure, auto-exposure, and depth of field that will be used by all cameras without their own **CameraAttributes**, including the editor camera. When used in a [Camera3D](class_camera3d.md) it will override any **CameraAttributes** set in the [WorldEnvironment](class_worldenvironment.md). When used in [VoxelGI](class_voxelgi.md) or [LightmapGI](class_lightmapgi.md), only the exposure settings will be used.

See also [Environment](class_environment.md) for general 3D environment settings.

This is a pure virtual class that is inherited by [CameraAttributesPhysical](class_cameraattributesphysical.md) and [CameraAttributesPractical](class_cameraattributespractical.md).



## Properties




```text
+---------------------------+-------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`auto_exposure_enabled<class_CameraAttributes_property_auto_exposure_enabled>` | ``false`` |
+---------------------------+-------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`auto_exposure_scale<class_CameraAttributes_property_auto_exposure_scale>`     | ``0.4``   |
+---------------------------+-------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`auto_exposure_speed<class_CameraAttributes_property_auto_exposure_speed>`     | ``0.5``   |
+---------------------------+-------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`exposure_multiplier<class_CameraAttributes_property_exposure_multiplier>`     | ``1.0``   |
+---------------------------+-------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`exposure_sensitivity<class_CameraAttributes_property_exposure_sensitivity>`   | ``100.0`` |
+---------------------------+-------------------------------------------------------------------------------------+-----------+
```



----



## Property Descriptions






- |void| **set_auto_exposure_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_auto_exposure_enabled**\ (\ )

If `true`, enables the tonemapping auto exposure mode of the scene renderer. If `true`, the renderer will automatically determine the exposure setting to adapt to the scene's illumination and the observed light.

**Note:** Auto-exposure is only supported in the Forward+ rendering method, not Mobile or Compatibility.


----





- |void| **set_auto_exposure_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_auto_exposure_scale**\ (\ )

The scale of the auto exposure effect. Affects the intensity of auto exposure.


----





- |void| **set_auto_exposure_speed**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_auto_exposure_speed**\ (\ )

The speed of the auto exposure effect. Affects the time needed for the camera to perform auto exposure.


----





- |void| **set_exposure_multiplier**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_exposure_multiplier**\ (\ )

Multiplier for the exposure amount. A higher value results in a brighter image.


----





- |void| **set_exposure_sensitivity**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_exposure_sensitivity**\ (\ )

Sensitivity of camera sensors, measured in ISO. A higher sensitivity results in a brighter image.

If `auto_exposure_enabled` is `true`, this can be used as a method of exposure compensation, doubling the value will increase the exposure value (measured in EV100) by 1 stop.

**Note:** Only available when [ProjectSettings.rendering/lights_and_shadows/use_physical_light_units](class_projectsettings.md) is enabled.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [CameraAttributesPhysical](class_cameraattributesphysical.md) · [CameraAttributesPractical](class_cameraattributespractical.md) · [WorldEnvironment](class_worldenvironment.md) · [Camera3D](class_camera3d.md) · [VoxelGI](class_voxelgi.md) · [LightmapGI](class_lightmapgi.md) · [Environment](class_environment.md) · [bool](class_bool.md) · [float](class_float.md) · [ProjectSettings](class_projectsettings.md)
