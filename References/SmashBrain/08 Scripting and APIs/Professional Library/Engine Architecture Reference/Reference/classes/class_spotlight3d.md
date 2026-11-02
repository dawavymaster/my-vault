---
title: "Godot 4.7 - SpotLight3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_spotlight3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_spotlight3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_spotlight3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SpotLight3D


**Inherits:** [Light3D](class_light3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A spotlight, such as a reflector spotlight or a lantern.



## Description


A Spotlight is a type of [Light3D](class_light3d.md) node that emits lights in a specific direction, in the shape of a cone. The light is attenuated through the distance. This attenuation can be configured by changing the energy, radius and attenuation parameters of [Light3D](class_light3d.md).

Light is emitted in the -Z direction of the node's global basis. For an unrotated light, this means that the light is emitted forwards, illuminating the front side of a 3D model (see [Vector3.FORWARD](class_vector3.md) and [Vector3.MODEL_FRONT](class_vector3.md)).

**Note:** When using the Mobile rendering method, only 8 spot lights can be displayed on each mesh resource. Attempting to display more than 8 spot lights on a single mesh resource will result in spot lights flickering in and out as the camera moves. When using the Compatibility rendering method, only 8 spot lights can be displayed on each mesh resource by default, but this can be increased by adjusting [ProjectSettings.rendering/limits/opengl/max_lights_per_object](class_projectsettings.md).

**Note:** When using the Mobile or Compatibility rendering methods, spot lights will only correctly affect meshes whose visibility AABB intersects with the light's AABB. If using a shader to deform the mesh in a way that makes it go outside its AABB, [GeometryInstance3D.extra_cull_margin](class_geometryinstance3d.md) must be increased on the mesh. Otherwise, the light may not be visible on the mesh.



## Tutorials


- `3D lights and shadows <../tutorials/3d/lights_and_shadows.html#spot-light>`__

- [Faking global illumination](../tutorials/3d/global_illumination/faking_global_illumination.md)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+---------------------------+----------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`float<class_float>` | light_specular                                                                   | ``0.5`` (overrides :ref:`Light3D<class_Light3D_property_light_specular>`)     |
+---------------------------+----------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`float<class_float>` | shadow_bias                                                                      | ``0.03`` (overrides :ref:`Light3D<class_Light3D_property_shadow_bias>`)       |
+---------------------------+----------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`float<class_float>` | shadow_normal_bias                                                               | ``1.0`` (overrides :ref:`Light3D<class_Light3D_property_shadow_normal_bias>`) |
+---------------------------+----------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`spot_angle<class_SpotLight3D_property_spot_angle>`                         | ``45.0``                                                                      |
+---------------------------+----------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`spot_angle_attenuation<class_SpotLight3D_property_spot_angle_attenuation>` | ``1.0``                                                                       |
+---------------------------+----------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`spot_attenuation<class_SpotLight3D_property_spot_attenuation>`             | ``1.0``                                                                       |
+---------------------------+----------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`spot_range<class_SpotLight3D_property_spot_range>`                         | ``5.0``                                                                       |
+---------------------------+----------------------------------------------------------------------------------+-------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_param**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ )

The spotlight's angle in degrees. This is the angular radius, meaning the angle from the -Z axis, the cone's center, to the edge of the cone. The default angular radius of 45 degrees corresponds to a cone with an angular diameter of 90 degrees.

**Note:** `spot_angle` is not affected by [Node3D.scale](class_node3d.md) (the light's scale or its parent's scale).


----





- |void| **set_param**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ )

The spotlight's *angular* attenuation curve. See also `spot_attenuation`.


----





- |void| **set_param**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ )

Controls the distance attenuation function for spotlights.

A value of `0.0` will maintain a constant brightness through most of the range, but smoothly attenuate the light at the edge of the range. Use a value of `2.0` for physically accurate lights as it results in the proper inverse square attenutation.

**Note:** Setting attenuation to `2.0` or higher may result in distant objects receiving minimal light, even within range. For example, with a range of `4096`, an object at `100` units is attenuated by a factor of `0.0001`. With a default brightness of `1`, the light would not be visible at that distance.

**Note:** Using negative or values higher than `10.0` may lead to unexpected results.


----





- |void| **set_param**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ )

The maximal range that can be reached by the spotlight. Note that the effectively lit area may appear to be smaller depending on the `spot_attenuation` in use. No matter the `spot_attenuation` in use, the light will never reach anything outside this range.

**Note:** `spot_range` is not affected by [Node3D.scale](class_node3d.md) (the light's scale or its parent's scale).

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Light3D](class_light3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [Vector3](class_vector3.md) · [ProjectSettings](class_projectsettings.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [float](class_float.md) · [Faking global illumination](../tutorials/3d/global_illumination/faking_global_illumination.md)
