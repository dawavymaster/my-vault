---
title: "Godot 4.7 - FastNoiseLite"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_fastnoiselite.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_fastnoiselite.rst) · [Unmodified local source](../../Source%20Files/classes/class_fastnoiselite.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# FastNoiseLite


**Inherits:** [Noise](class_noise.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Generates noise using the FastNoiseLite library.



## Description


This class generates noise using the FastNoiseLite library, which is a collection of several noise algorithms including Cellular, Perlin, Value, and more.

Most generated noise values are in the range of `[-1, 1]`, but not always. Some of the cellular noise algorithms return results above `1`.



## Properties




```text
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`CellularDistanceFunction<enum_FastNoiseLite_CellularDistanceFunction>` | :ref:`cellular_distance_function<class_FastNoiseLite_property_cellular_distance_function>`         | ``0``                |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                    | :ref:`cellular_jitter<class_FastNoiseLite_property_cellular_jitter>`                               | ``1.0``              |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`CellularReturnType<enum_FastNoiseLite_CellularReturnType>`             | :ref:`cellular_return_type<class_FastNoiseLite_property_cellular_return_type>`                     | ``1``                |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                    | :ref:`domain_warp_amplitude<class_FastNoiseLite_property_domain_warp_amplitude>`                   | ``30.0``             |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`bool<class_bool>`                                                      | :ref:`domain_warp_enabled<class_FastNoiseLite_property_domain_warp_enabled>`                       | ``false``            |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                    | :ref:`domain_warp_fractal_gain<class_FastNoiseLite_property_domain_warp_fractal_gain>`             | ``0.5``              |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                    | :ref:`domain_warp_fractal_lacunarity<class_FastNoiseLite_property_domain_warp_fractal_lacunarity>` | ``6.0``              |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                                                        | :ref:`domain_warp_fractal_octaves<class_FastNoiseLite_property_domain_warp_fractal_octaves>`       | ``5``                |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`DomainWarpFractalType<enum_FastNoiseLite_DomainWarpFractalType>`       | :ref:`domain_warp_fractal_type<class_FastNoiseLite_property_domain_warp_fractal_type>`             | ``1``                |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                    | :ref:`domain_warp_frequency<class_FastNoiseLite_property_domain_warp_frequency>`                   | ``0.05``             |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`DomainWarpType<enum_FastNoiseLite_DomainWarpType>`                     | :ref:`domain_warp_type<class_FastNoiseLite_property_domain_warp_type>`                             | ``0``                |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                    | :ref:`fractal_gain<class_FastNoiseLite_property_fractal_gain>`                                     | ``0.5``              |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                    | :ref:`fractal_lacunarity<class_FastNoiseLite_property_fractal_lacunarity>`                         | ``2.0``              |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                                                        | :ref:`fractal_octaves<class_FastNoiseLite_property_fractal_octaves>`                               | ``5``                |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                    | :ref:`fractal_ping_pong_strength<class_FastNoiseLite_property_fractal_ping_pong_strength>`         | ``2.0``              |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`FractalType<enum_FastNoiseLite_FractalType>`                           | :ref:`fractal_type<class_FastNoiseLite_property_fractal_type>`                                     | ``1``                |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                    | :ref:`fractal_weighted_strength<class_FastNoiseLite_property_fractal_weighted_strength>`           | ``0.0``              |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`float<class_float>`                                                    | :ref:`frequency<class_FastNoiseLite_property_frequency>`                                           | ``0.01``             |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`NoiseType<enum_FastNoiseLite_NoiseType>`                               | :ref:`noise_type<class_FastNoiseLite_property_noise_type>`                                         | ``1``                |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>`                                                | :ref:`offset<class_FastNoiseLite_property_offset>`                                                 | ``Vector3(0, 0, 0)`` |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
| :ref:`int<class_int>`                                                        | :ref:`seed<class_FastNoiseLite_property_seed>`                                                     | ``0``                |
+------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------+----------------------+
```



----



## Enumerations




enum **NoiseType**: `🔗`




A lattice of points are assigned random values then interpolated based on neighboring values.




Similar to value noise (`TYPE_VALUE`), but slower. Has more variance in peaks and valleys.

Cubic noise can be used to avoid certain artifacts when using value noise to create a bumpmap. In general, you should always use this mode if the value noise is being used for a heightmap or bumpmap.




A lattice of random gradients. Their dot products are interpolated to obtain values in between the lattices.




Cellular includes both Worley noise and Voronoi diagrams which creates various regions of the same value.




As opposed to `TYPE_PERLIN`, gradients exist in a simplex lattice rather than a grid lattice, avoiding directional artifacts. Internally uses FastNoiseLite's OpenSimplex2 noise type.




Modified, higher quality version of `TYPE_SIMPLEX`, but slower. Internally uses FastNoiseLite's OpenSimplex2S noise type.


----



enum **FractalType**: `🔗`




No fractal noise.




Method using Fractional Brownian Motion to combine octaves into a fractal.




Method of combining octaves into a fractal resulting in a "ridged" look.




Method of combining octaves into a fractal with a ping pong effect.


----



enum **CellularDistanceFunction**: `🔗`




Euclidean distance to the nearest point.




Squared Euclidean distance to the nearest point.




Manhattan distance (taxicab metric) to the nearest point.




Blend of `DISTANCE_EUCLIDEAN` and `DISTANCE_MANHATTAN` to give curved cell boundaries.


----



enum **CellularReturnType**: `🔗`




The cellular distance function will return the same value for all points within a cell.




The cellular distance function will return a value determined by the distance to the nearest point.




The cellular distance function returns the distance to the second-nearest point.




The distance to the nearest point is added to the distance to the second-nearest point.




The distance to the nearest point is subtracted from the distance to the second-nearest point.




The distance to the nearest point is multiplied with the distance to the second-nearest point.




The distance to the nearest point is divided by the distance to the second-nearest point.


----



enum **DomainWarpType**: `🔗`




The domain is warped using the simplex noise algorithm.




The domain is warped using a simplified version of the simplex noise algorithm.




The domain is warped using a simple noise grid (not as smooth as the other methods, but more performant).


----



enum **DomainWarpFractalType**: `🔗`




No fractal noise for warping the space.




Warping the space progressively, octave for octave, resulting in a more "liquified" distortion.




Warping the space independently for each octave, resulting in a more chaotic distortion.


----



## Property Descriptions






- |void| **set_cellular_distance_function**\ (\ value\: `CellularDistanceFunction`\ )
- `CellularDistanceFunction` **get_cellular_distance_function**\ (\ )

Determines how the distance to the nearest/second-nearest point is computed.


----





- |void| **set_cellular_jitter**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_cellular_jitter**\ (\ )

Maximum distance a point can move off of its grid position. Set to `0` for an even grid.


----





- |void| **set_cellular_return_type**\ (\ value\: `CellularReturnType`\ )
- `CellularReturnType` **get_cellular_return_type**\ (\ )

Return type from cellular noise calculations.


----





- |void| **set_domain_warp_amplitude**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_domain_warp_amplitude**\ (\ )

Sets the maximum warp distance from the origin.


----





- |void| **set_domain_warp_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_domain_warp_enabled**\ (\ )

If enabled, another FastNoiseLite instance is used to warp the space, resulting in a distortion of the noise.


----





- |void| **set_domain_warp_fractal_gain**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_domain_warp_fractal_gain**\ (\ )

Determines the strength of each subsequent layer of the noise which is used to warp the space.

A low value places more emphasis on the lower frequency base layers, while a high value puts more emphasis on the higher frequency layers.


----





- |void| **set_domain_warp_fractal_lacunarity**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_domain_warp_fractal_lacunarity**\ (\ )

The change in frequency between octaves, also known as "lacunarity", of the fractal noise which warps the space. Increasing this value results in higher octaves, producing noise with finer details and a rougher appearance.


----





- |void| **set_domain_warp_fractal_octaves**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_domain_warp_fractal_octaves**\ (\ )

The number of noise layers that are sampled to get the final value for the fractal noise which warps the space.


----





- |void| **set_domain_warp_fractal_type**\ (\ value\: `DomainWarpFractalType`\ )
- `DomainWarpFractalType` **get_domain_warp_fractal_type**\ (\ )

The method for combining octaves into a fractal which is used to warp the space.


----





- |void| **set_domain_warp_frequency**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_domain_warp_frequency**\ (\ )

Frequency of the noise which warps the space. Low frequency results in smooth noise while high frequency results in rougher, more granular noise.


----





- |void| **set_domain_warp_type**\ (\ value\: `DomainWarpType`\ )
- `DomainWarpType` **get_domain_warp_type**\ (\ )

The warp algorithm.


----





- |void| **set_fractal_gain**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_fractal_gain**\ (\ )

Determines the strength of each subsequent layer of noise in fractal noise.

A low value places more emphasis on the lower frequency base layers, while a high value puts more emphasis on the higher frequency layers.


----





- |void| **set_fractal_lacunarity**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_fractal_lacunarity**\ (\ )

Frequency multiplier between subsequent octaves. Increasing this value results in higher octaves producing noise with finer details and a rougher appearance.


----





- |void| **set_fractal_octaves**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_fractal_octaves**\ (\ )

The number of noise layers that are sampled to get the final value for fractal noise types.


----





- |void| **set_fractal_ping_pong_strength**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_fractal_ping_pong_strength**\ (\ )

Sets the strength of the fractal ping pong type.


----





- |void| **set_fractal_type**\ (\ value\: `FractalType`\ )
- `FractalType` **get_fractal_type**\ (\ )

The method for combining octaves into a fractal.


----





- |void| **set_fractal_weighted_strength**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_fractal_weighted_strength**\ (\ )

Higher weighting means higher octaves have less impact if lower octaves have a large impact.


----





- |void| **set_frequency**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_frequency**\ (\ )

The frequency for all noise types. Low frequency results in smooth noise while high frequency results in rougher, more granular noise.


----





- |void| **set_noise_type**\ (\ value\: `NoiseType`\ )
- `NoiseType` **get_noise_type**\ (\ )

The noise algorithm used.


----





- |void| **set_offset**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_offset**\ (\ )

Translate the noise input coordinates by the given [Vector3](class_vector3.md).


----





- |void| **set_seed**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_seed**\ (\ )

The random number seed for all noise types.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Noise](class_noise.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [float](class_float.md) · [bool](class_bool.md) · [int](class_int.md) · [Vector3](class_vector3.md)
