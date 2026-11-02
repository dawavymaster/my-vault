---
title: "Godot 4.7 - FogVolume"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_fogvolume.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_fogvolume.rst) · [Unmodified local source](../../Source%20Files/classes/class_fogvolume.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# FogVolume


**Inherits:** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A region that contributes to the default volumetric fog from the world environment.



## Description


**FogVolume**\ s are used to add localized fog into the global volumetric fog effect. **FogVolume**\ s can also remove volumetric fog from specific areas if using a [FogMaterial](class_fogmaterial.md) with a negative [FogMaterial.density](class_fogmaterial.md).

Performance of **FogVolume**\ s is directly related to their relative size on the screen and the complexity of their attached [FogMaterial](class_fogmaterial.md). It is best to keep **FogVolume**\ s relatively small and simple where possible.

**Note:** **FogVolume**\ s only have a visible effect if [Environment.volumetric_fog_enabled](class_environment.md) is `true`. If you don't want fog to be globally visible (but only within **FogVolume** nodes), set [Environment.volumetric_fog_density](class_environment.md) to `0.0`.



## Tutorials


- [Volumetric fog and fog volumes](../tutorials/3d/volumetric_fog.md)



## Properties




```text
+------------------------------------------------------------+----------------------------------------------------+----------------------+
| :ref:`Material<class_Material>`                            | :ref:`material<class_FogVolume_property_material>` |                      |
+------------------------------------------------------------+----------------------------------------------------+----------------------+
| :ref:`FogVolumeShape<enum_RenderingServer_FogVolumeShape>` | :ref:`shape<class_FogVolume_property_shape>`       | ``3``                |
+------------------------------------------------------------+----------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`                              | :ref:`size<class_FogVolume_property_size>`         | ``Vector3(2, 2, 2)`` |
+------------------------------------------------------------+----------------------------------------------------+----------------------+
```



----



## Property Descriptions






- |void| **set_material**\ (\ value\: [Material](class_material.md)\ )
- [Material](class_material.md) **get_material**\ (\ )

The [Material](class_material.md) used by the **FogVolume**. Can be either a built-in [FogMaterial](class_fogmaterial.md) or a custom [ShaderMaterial](class_shadermaterial.md).


----





- |void| **set_shape**\ (\ value\: [FogVolumeShape](class_renderingserver.md)\ )
- [FogVolumeShape](class_renderingserver.md) **get_shape**\ (\ )

The shape of the **FogVolume**. This can be set to either [RenderingServer.FOG_VOLUME_SHAPE_ELLIPSOID](class_renderingserver.md), [RenderingServer.FOG_VOLUME_SHAPE_CONE](class_renderingserver.md), [RenderingServer.FOG_VOLUME_SHAPE_CYLINDER](class_renderingserver.md), [RenderingServer.FOG_VOLUME_SHAPE_BOX](class_renderingserver.md) or [RenderingServer.FOG_VOLUME_SHAPE_WORLD](class_renderingserver.md).


----





- |void| **set_size**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_size**\ (\ )

The size of the **FogVolume** when `shape` is [RenderingServer.FOG_VOLUME_SHAPE_ELLIPSOID](class_renderingserver.md), [RenderingServer.FOG_VOLUME_SHAPE_CONE](class_renderingserver.md), [RenderingServer.FOG_VOLUME_SHAPE_CYLINDER](class_renderingserver.md) or [RenderingServer.FOG_VOLUME_SHAPE_BOX](class_renderingserver.md).

**Note:** Thin fog volumes may appear to flicker when the camera moves or rotates. This can be alleviated by increasing [ProjectSettings.rendering/environment/volumetric_fog/volume_depth](class_projectsettings.md) (at a performance cost) or by decreasing [Environment.volumetric_fog_length](class_environment.md) (at no performance cost, but at the cost of lower fog range). Alternatively, the **FogVolume** can be made thicker and use a lower density in the `material`.

**Note:** If `shape` is [RenderingServer.FOG_VOLUME_SHAPE_CONE](class_renderingserver.md) or [RenderingServer.FOG_VOLUME_SHAPE_CYLINDER](class_renderingserver.md), the cone/cylinder will be adjusted to fit within the size. Non-uniform scaling of cone/cylinder shapes via the `size` property is not supported, but you can scale the **FogVolume** node instead.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [FogMaterial](class_fogmaterial.md) · [Environment](class_environment.md) · [Material](class_material.md) · [RenderingServer](class_renderingserver.md) · [Vector3](class_vector3.md) · [ShaderMaterial](class_shadermaterial.md) · [ProjectSettings](class_projectsettings.md) · [Volumetric fog and fog volumes](../tutorials/3d/volumetric_fog.md)
