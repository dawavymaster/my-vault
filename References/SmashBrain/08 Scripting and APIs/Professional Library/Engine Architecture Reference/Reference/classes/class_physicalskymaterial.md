---
title: "Godot 4.7 - PhysicalSkyMaterial"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_physicalskymaterial.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_physicalskymaterial.rst) · [Unmodified local source](../../Source%20Files/classes/class_physicalskymaterial.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PhysicalSkyMaterial


**Inherits:** [Material](class_material.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A material that defines a sky for a [Sky](class_sky.md) resource by a set of physical properties.



## Description


The **PhysicalSkyMaterial** uses the Preetham analytic daylight model to draw a sky based on physical properties. This results in a substantially more realistic sky than the [ProceduralSkyMaterial](class_proceduralskymaterial.md), but it is slightly slower and less flexible.

The **PhysicalSkyMaterial** only supports one sun. The color, energy, and direction of the sun are taken from the first [DirectionalLight3D](class_directionallight3d.md) in the scene tree.



## Properties




```text
+-----------------------------------+--------------------------------------------------------------------------------------+----------------------------------+
| :ref:`float<class_float>`         | :ref:`energy_multiplier<class_PhysicalSkyMaterial_property_energy_multiplier>`       | ``1.0``                          |
+-----------------------------------+--------------------------------------------------------------------------------------+----------------------------------+
| :ref:`Color<class_Color>`         | :ref:`ground_color<class_PhysicalSkyMaterial_property_ground_color>`                 | ``Color(0.1, 0.07, 0.034, 1)``   |
+-----------------------------------+--------------------------------------------------------------------------------------+----------------------------------+
| :ref:`float<class_float>`         | :ref:`mie_coefficient<class_PhysicalSkyMaterial_property_mie_coefficient>`           | ``0.005``                        |
+-----------------------------------+--------------------------------------------------------------------------------------+----------------------------------+
| :ref:`Color<class_Color>`         | :ref:`mie_color<class_PhysicalSkyMaterial_property_mie_color>`                       | ``Color(0.69, 0.729, 0.812, 1)`` |
+-----------------------------------+--------------------------------------------------------------------------------------+----------------------------------+
| :ref:`float<class_float>`         | :ref:`mie_eccentricity<class_PhysicalSkyMaterial_property_mie_eccentricity>`         | ``0.8``                          |
+-----------------------------------+--------------------------------------------------------------------------------------+----------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`night_sky<class_PhysicalSkyMaterial_property_night_sky>`                       |                                  |
+-----------------------------------+--------------------------------------------------------------------------------------+----------------------------------+
| :ref:`float<class_float>`         | :ref:`rayleigh_coefficient<class_PhysicalSkyMaterial_property_rayleigh_coefficient>` | ``2.0``                          |
+-----------------------------------+--------------------------------------------------------------------------------------+----------------------------------+
| :ref:`Color<class_Color>`         | :ref:`rayleigh_color<class_PhysicalSkyMaterial_property_rayleigh_color>`             | ``Color(0.3, 0.405, 0.6, 1)``    |
+-----------------------------------+--------------------------------------------------------------------------------------+----------------------------------+
| :ref:`float<class_float>`         | :ref:`sun_disk_scale<class_PhysicalSkyMaterial_property_sun_disk_scale>`             | ``1.0``                          |
+-----------------------------------+--------------------------------------------------------------------------------------+----------------------------------+
| :ref:`float<class_float>`         | :ref:`turbidity<class_PhysicalSkyMaterial_property_turbidity>`                       | ``10.0``                         |
+-----------------------------------+--------------------------------------------------------------------------------------+----------------------------------+
| :ref:`bool<class_bool>`           | :ref:`use_debanding<class_PhysicalSkyMaterial_property_use_debanding>`               | ``true``                         |
+-----------------------------------+--------------------------------------------------------------------------------------+----------------------------------+
```



----



## Property Descriptions






- |void| **set_energy_multiplier**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_energy_multiplier**\ (\ )

The sky's overall brightness multiplier. Higher values result in a brighter sky.


----





- |void| **set_ground_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_ground_color**\ (\ )

Modulates the [Color](class_color.md) on the bottom half of the sky to represent the ground.


----





- |void| **set_mie_coefficient**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_mie_coefficient**\ (\ )

Controls the strength of [Mie scattering](https://en.wikipedia.org/wiki/Mie_scattering) for the sky. Mie scattering results from light colliding with larger particles (like water). On earth, Mie scattering results in a whitish color around the sun and horizon.


----





- |void| **set_mie_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_mie_color**\ (\ )

Controls the [Color](class_color.md) of the [Mie scattering](https://en.wikipedia.org/wiki/Mie_scattering) effect. While not physically accurate, this allows for the creation of alien-looking planets.


----





- |void| **set_mie_eccentricity**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_mie_eccentricity**\ (\ )

Controls the direction of the [Mie scattering](https://en.wikipedia.org/wiki/Mie_scattering). A value of `1` means that when light hits a particle it's passing through straight forward. A value of `-1` means that all light is scatter backwards.


----





- |void| **set_night_sky**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_night_sky**\ (\ )



----





- |void| **set_rayleigh_coefficient**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_rayleigh_coefficient**\ (\ )

Controls the strength of the [Rayleigh scattering](https://en.wikipedia.org/wiki/Rayleigh_scattering). Rayleigh scattering results from light colliding with small particles. It is responsible for the blue color of the sky.


----





- |void| **set_rayleigh_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_rayleigh_color**\ (\ )

Controls the [Color](class_color.md) of the [Rayleigh scattering](https://en.wikipedia.org/wiki/Rayleigh_scattering). While not physically accurate, this allows for the creation of alien-looking planets. For example, setting this to a red [Color](class_color.md) results in a Mars-looking atmosphere with a corresponding blue sunset.


----





- |void| **set_sun_disk_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_sun_disk_scale**\ (\ )

Sets the size of the sun disk. Default value is based on Sol's perceived size from Earth.


----





- |void| **set_turbidity**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_turbidity**\ (\ )

Sets the thickness of the atmosphere. High turbidity creates a foggy-looking atmosphere, while a low turbidity results in a clearer atmosphere.


----





- |void| **set_use_debanding**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_debanding**\ (\ )

If `true`, enables debanding. Debanding adds a small amount of noise which helps reduce banding that appears from the smooth changes in color in the sky.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Material](class_material.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Sky](class_sky.md) · [ProceduralSkyMaterial](class_proceduralskymaterial.md) · [DirectionalLight3D](class_directionallight3d.md) · [float](class_float.md) · [Color](class_color.md) · [Texture2D](class_texture2d.md) · [bool](class_bool.md)
