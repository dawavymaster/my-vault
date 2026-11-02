---
title: "Godot 4.7 - CPUParticles3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_cpuparticles3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_cpuparticles3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_cpuparticles3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CPUParticles3D


**Inherits:** [GeometryInstance3D](class_geometryinstance3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A CPU-based 3D particle emitter.



## Description


CPU-based 3D particle node used to create a variety of particle systems and effects.

See also [GPUParticles3D](class_gpuparticles3d.md), which provides the same functionality with hardware acceleration, but may not run on older devices.



## Tutorials


- [Particle systems (3D)](https://docs.godotengine.org/en/4.7/tutorials/3d/particles/index.html)



## Properties




```text
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`int<class_int>`                                   | :ref:`amount<class_CPUParticles3D_property_amount>`                                         | ``8``                      |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`angle_curve<class_CPUParticles3D_property_angle_curve>`                               |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`angle_max<class_CPUParticles3D_property_angle_max>`                                   | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`angle_min<class_CPUParticles3D_property_angle_min>`                                   | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`angular_velocity_curve<class_CPUParticles3D_property_angular_velocity_curve>`         |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`angular_velocity_max<class_CPUParticles3D_property_angular_velocity_max>`             | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`angular_velocity_min<class_CPUParticles3D_property_angular_velocity_min>`             | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`anim_offset_curve<class_CPUParticles3D_property_anim_offset_curve>`                   |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`anim_offset_max<class_CPUParticles3D_property_anim_offset_max>`                       | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`anim_offset_min<class_CPUParticles3D_property_anim_offset_min>`                       | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`anim_speed_curve<class_CPUParticles3D_property_anim_speed_curve>`                     |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`anim_speed_max<class_CPUParticles3D_property_anim_speed_max>`                         | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`anim_speed_min<class_CPUParticles3D_property_anim_speed_min>`                         | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Color<class_Color>`                               | :ref:`color<class_CPUParticles3D_property_color>`                                           | ``Color(1, 1, 1, 1)``      |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Gradient<class_Gradient>`                         | :ref:`color_initial_ramp<class_CPUParticles3D_property_color_initial_ramp>`                 |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Gradient<class_Gradient>`                         | :ref:`color_ramp<class_CPUParticles3D_property_color_ramp>`                                 |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`damping_curve<class_CPUParticles3D_property_damping_curve>`                           |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`damping_max<class_CPUParticles3D_property_damping_max>`                               | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`damping_min<class_CPUParticles3D_property_damping_min>`                               | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Vector3<class_Vector3>`                           | :ref:`direction<class_CPUParticles3D_property_direction>`                                   | ``Vector3(1, 0, 0)``       |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`DrawOrder<enum_CPUParticles3D_DrawOrder>`         | :ref:`draw_order<class_CPUParticles3D_property_draw_order>`                                 | ``0``                      |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Vector3<class_Vector3>`                           | :ref:`emission_box_extents<class_CPUParticles3D_property_emission_box_extents>`             |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`PackedColorArray<class_PackedColorArray>`         | :ref:`emission_colors<class_CPUParticles3D_property_emission_colors>`                       | ``PackedColorArray()``     |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`PackedVector3Array<class_PackedVector3Array>`     | :ref:`emission_normals<class_CPUParticles3D_property_emission_normals>`                     |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`PackedVector3Array<class_PackedVector3Array>`     | :ref:`emission_points<class_CPUParticles3D_property_emission_points>`                       |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Vector3<class_Vector3>`                           | :ref:`emission_ring_axis<class_CPUParticles3D_property_emission_ring_axis>`                 |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`emission_ring_cone_angle<class_CPUParticles3D_property_emission_ring_cone_angle>`     |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`emission_ring_height<class_CPUParticles3D_property_emission_ring_height>`             |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`emission_ring_inner_radius<class_CPUParticles3D_property_emission_ring_inner_radius>` |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`emission_ring_radius<class_CPUParticles3D_property_emission_ring_radius>`             |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`EmissionShape<enum_CPUParticles3D_EmissionShape>` | :ref:`emission_shape<class_CPUParticles3D_property_emission_shape>`                         | ``0``                      |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`emission_sphere_radius<class_CPUParticles3D_property_emission_sphere_radius>`         |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`emitting<class_CPUParticles3D_property_emitting>`                                     | ``true``                   |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`explosiveness<class_CPUParticles3D_property_explosiveness>`                           | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`int<class_int>`                                   | :ref:`fixed_fps<class_CPUParticles3D_property_fixed_fps>`                                   | ``0``                      |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`flatness<class_CPUParticles3D_property_flatness>`                                     | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`fract_delta<class_CPUParticles3D_property_fract_delta>`                               | ``true``                   |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Vector3<class_Vector3>`                           | :ref:`gravity<class_CPUParticles3D_property_gravity>`                                       | ``Vector3(0, -9.8, 0)``    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`hue_variation_curve<class_CPUParticles3D_property_hue_variation_curve>`               |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`hue_variation_max<class_CPUParticles3D_property_hue_variation_max>`                   | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`hue_variation_min<class_CPUParticles3D_property_hue_variation_min>`                   | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`initial_velocity_max<class_CPUParticles3D_property_initial_velocity_max>`             | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`initial_velocity_min<class_CPUParticles3D_property_initial_velocity_min>`             | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`lifetime<class_CPUParticles3D_property_lifetime>`                                     | ``1.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`lifetime_randomness<class_CPUParticles3D_property_lifetime_randomness>`               | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`linear_accel_curve<class_CPUParticles3D_property_linear_accel_curve>`                 |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`linear_accel_max<class_CPUParticles3D_property_linear_accel_max>`                     | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`linear_accel_min<class_CPUParticles3D_property_linear_accel_min>`                     | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`local_coords<class_CPUParticles3D_property_local_coords>`                             | ``false``                  |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Mesh<class_Mesh>`                                 | :ref:`mesh<class_CPUParticles3D_property_mesh>`                                             |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`one_shot<class_CPUParticles3D_property_one_shot>`                                     | ``false``                  |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`orbit_velocity_curve<class_CPUParticles3D_property_orbit_velocity_curve>`             |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`orbit_velocity_max<class_CPUParticles3D_property_orbit_velocity_max>`                 |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`orbit_velocity_min<class_CPUParticles3D_property_orbit_velocity_min>`                 |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`particle_flag_align_y<class_CPUParticles3D_property_particle_flag_align_y>`           | ``false``                  |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`particle_flag_disable_z<class_CPUParticles3D_property_particle_flag_disable_z>`       | ``false``                  |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`particle_flag_rotate_y<class_CPUParticles3D_property_particle_flag_rotate_y>`         | ``false``                  |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`preprocess<class_CPUParticles3D_property_preprocess>`                                 | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`radial_accel_curve<class_CPUParticles3D_property_radial_accel_curve>`                 |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`radial_accel_max<class_CPUParticles3D_property_radial_accel_max>`                     | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`radial_accel_min<class_CPUParticles3D_property_radial_accel_min>`                     | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`randomness<class_CPUParticles3D_property_randomness>`                                 | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`scale_amount_curve<class_CPUParticles3D_property_scale_amount_curve>`                 |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`scale_amount_max<class_CPUParticles3D_property_scale_amount_max>`                     | ``1.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`scale_amount_min<class_CPUParticles3D_property_scale_amount_min>`                     | ``1.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`scale_curve_x<class_CPUParticles3D_property_scale_curve_x>`                           |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`scale_curve_y<class_CPUParticles3D_property_scale_curve_y>`                           |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`scale_curve_z<class_CPUParticles3D_property_scale_curve_z>`                           |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`int<class_int>`                                   | :ref:`seed<class_CPUParticles3D_property_seed>`                                             | ``0``                      |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`speed_scale<class_CPUParticles3D_property_speed_scale>`                               | ``1.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`split_scale<class_CPUParticles3D_property_split_scale>`                               | ``false``                  |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`spread<class_CPUParticles3D_property_spread>`                                         | ``45.0``                   |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Curve<class_Curve>`                               | :ref:`tangential_accel_curve<class_CPUParticles3D_property_tangential_accel_curve>`         |                            |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`tangential_accel_max<class_CPUParticles3D_property_tangential_accel_max>`             | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                               | :ref:`tangential_accel_min<class_CPUParticles3D_property_tangential_accel_min>`             | ``0.0``                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`use_fixed_seed<class_CPUParticles3D_property_use_fixed_seed>`                         | ``false``                  |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
| :ref:`AABB<class_AABB>`                                 | :ref:`visibility_aabb<class_CPUParticles3D_property_visibility_aabb>`                       | ``AABB(0, 0, 0, 0, 0, 0)`` |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------+----------------------------+
```




## Methods




```text
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AABB<class_AABB>`   | :ref:`capture_aabb<class_CPUParticles3D_method_capture_aabb>`\ (\ ) |const|                                                                                                                      |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`convert_from_particles<class_CPUParticles3D_method_convert_from_particles>`\ (\ particles\: :ref:`Node<class_Node>`\ )                                                                     |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Curve<class_Curve>` | :ref:`get_param_curve<class_CPUParticles3D_method_get_param_curve>`\ (\ param\: :ref:`Parameter<enum_CPUParticles3D_Parameter>`\ ) |const|                                                       |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_param_max<class_CPUParticles3D_method_get_param_max>`\ (\ param\: :ref:`Parameter<enum_CPUParticles3D_Parameter>`\ ) |const|                                                           |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_param_min<class_CPUParticles3D_method_get_param_min>`\ (\ param\: :ref:`Parameter<enum_CPUParticles3D_Parameter>`\ ) |const|                                                           |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`get_particle_flag<class_CPUParticles3D_method_get_particle_flag>`\ (\ particle_flag\: :ref:`ParticleFlags<enum_CPUParticles3D_ParticleFlags>`\ ) |const|                                   |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`request_particles_process<class_CPUParticles3D_method_request_particles_process>`\ (\ process_time\: :ref:`float<class_float>`, process_time_residual\: :ref:`float<class_float>` = 0.0\ ) |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`restart<class_CPUParticles3D_method_restart>`\ (\ keep_seed\: :ref:`bool<class_bool>` = false\ )                                                                                           |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_param_curve<class_CPUParticles3D_method_set_param_curve>`\ (\ param\: :ref:`Parameter<enum_CPUParticles3D_Parameter>`, curve\: :ref:`Curve<class_Curve>`\ )                            |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_param_max<class_CPUParticles3D_method_set_param_max>`\ (\ param\: :ref:`Parameter<enum_CPUParticles3D_Parameter>`, value\: :ref:`float<class_float>`\ )                                |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_param_min<class_CPUParticles3D_method_set_param_min>`\ (\ param\: :ref:`Parameter<enum_CPUParticles3D_Parameter>`, value\: :ref:`float<class_float>`\ )                                |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_particle_flag<class_CPUParticles3D_method_set_particle_flag>`\ (\ particle_flag\: :ref:`ParticleFlags<enum_CPUParticles3D_ParticleFlags>`, enable\: :ref:`bool<class_bool>`\ )         |
+---------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**finished**\ (\ ) `🔗`

Emitted when all active particles have finished processing. When `one_shot` is disabled, particles will process continuously, so this is never emitted.


----



## Enumerations




enum **DrawOrder**: `🔗`




Particles are drawn in the order emitted.




Particles are drawn in order of remaining lifetime. In other words, the particle with the highest lifetime is drawn at the front.




Particles are drawn in order of depth.


----



enum **Parameter**: `🔗`




Use with `set_param_min()`, `set_param_max()`, and `set_param_curve()` to set initial velocity properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_curve()` to set angular velocity properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_curve()` to set orbital velocity properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_curve()` to set linear acceleration properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_curve()` to set radial acceleration properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_curve()` to set tangential acceleration properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_curve()` to set damping properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_curve()` to set angle properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_curve()` to set scale properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_curve()` to set hue variation properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_curve()` to set animation speed properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_curve()` to set animation offset properties.




Represents the size of the `Parameter` enum.


----



enum **ParticleFlags**: `🔗`




Use with `set_particle_flag()` to set `particle_flag_align_y`.




Use with `set_particle_flag()` to set `particle_flag_rotate_y`.




Use with `set_particle_flag()` to set `particle_flag_disable_z`.




Represents the size of the `ParticleFlags` enum.


----



enum **EmissionShape**: `🔗`




All particles will be emitted from a single point.




Particles will be emitted in the volume of a sphere.




Particles will be emitted on the surface of a sphere.




Particles will be emitted in the volume of a box.




Particles will be emitted at a position chosen randomly among `emission_points`. Particle color will be modulated by `emission_colors`.




Particles will be emitted at a position chosen randomly among `emission_points`. Particle velocity and rotation will be set based on `emission_normals`. Particle color will be modulated by `emission_colors`.




Particles will be emitted in a ring or cylinder.




Represents the size of the `EmissionShape` enum.


----



## Property Descriptions






- |void| **set_amount**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_amount**\ (\ )

Number of particles emitted in one emission cycle.


----





- |void| **set_param_curve**\ (\ param\: `Parameter`, curve\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_param_curve**\ (\ param\: `Parameter`\ ) |const|

Each particle's rotation will be animated along this [Curve](class_curve.md). Should be a unit [Curve](class_curve.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum angle.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum angle.


----





- |void| **set_param_curve**\ (\ param\: `Parameter`, curve\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_param_curve**\ (\ param\: `Parameter`\ ) |const|

Each particle's angular velocity (rotation speed) will vary along this [Curve](class_curve.md) over its lifetime. Should be a unit [Curve](class_curve.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum initial angular velocity (rotation speed) applied to each particle in *degrees* per second.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum initial angular velocity (rotation speed) applied to each particle in *degrees* per second.


----





- |void| **set_param_curve**\ (\ param\: `Parameter`, curve\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_param_curve**\ (\ param\: `Parameter`\ ) |const|

Each particle's animation offset will vary along this [Curve](class_curve.md). Should be a unit [Curve](class_curve.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum animation offset.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum animation offset.


----





- |void| **set_param_curve**\ (\ param\: `Parameter`, curve\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_param_curve**\ (\ param\: `Parameter`\ ) |const|

Each particle's animation speed will vary along this [Curve](class_curve.md). Should be a unit [Curve](class_curve.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum particle animation speed.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum particle animation speed.


----





- |void| **set_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_color**\ (\ )

Each particle's initial color.

**Note:** `color` multiplies the particle mesh's vertex colors. To have a visible effect on a [BaseMaterial3D](class_basematerial3d.md), [BaseMaterial3D.vertex_color_use_as_albedo](class_basematerial3d.md) *must* be `true`. For a [ShaderMaterial](class_shadermaterial.md), `ALBEDO *= COLOR.rgb;` must be inserted in the shader's `fragment()` function. Otherwise, `color` will have no visible effect.


----





- |void| **set_color_initial_ramp**\ (\ value\: [Gradient](class_gradient.md)\ )
- [Gradient](class_gradient.md) **get_color_initial_ramp**\ (\ )

Each particle's initial color will vary along this [Gradient](class_gradient.md) (multiplied with `color`).

**Note:** `color_initial_ramp` multiplies the particle mesh's vertex colors. To have a visible effect on a [BaseMaterial3D](class_basematerial3d.md), [BaseMaterial3D.vertex_color_use_as_albedo](class_basematerial3d.md) *must* be `true`. For a [ShaderMaterial](class_shadermaterial.md), `ALBEDO *= COLOR.rgb;` must be inserted in the shader's `fragment()` function. Otherwise, `color_initial_ramp` will have no visible effect.


----





- |void| **set_color_ramp**\ (\ value\: [Gradient](class_gradient.md)\ )
- [Gradient](class_gradient.md) **get_color_ramp**\ (\ )

Each particle's color will vary along this [Gradient](class_gradient.md) over its lifetime (multiplied with `color`).

**Note:** `color_ramp` multiplies the particle mesh's vertex colors. To have a visible effect on a [BaseMaterial3D](class_basematerial3d.md), [BaseMaterial3D.vertex_color_use_as_albedo](class_basematerial3d.md) *must* be `true`. For a [ShaderMaterial](class_shadermaterial.md), `ALBEDO *= COLOR.rgb;` must be inserted in the shader's `fragment()` function. Otherwise, `color_ramp` will have no visible effect.


----





- |void| **set_param_curve**\ (\ param\: `Parameter`, curve\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_param_curve**\ (\ param\: `Parameter`\ ) |const|

Damping will vary along this [Curve](class_curve.md). Should be a unit [Curve](class_curve.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum damping.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum damping.


----





- |void| **set_direction**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_direction**\ (\ )

Unit vector specifying the particles' emission direction.


----





- |void| **set_draw_order**\ (\ value\: `DrawOrder`\ )
- `DrawOrder` **get_draw_order**\ (\ )

Particle draw order.


----





- |void| **set_emission_box_extents**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_emission_box_extents**\ (\ )

The rectangle's extents if `emission_shape` is set to `EMISSION_SHAPE_BOX`.


----





- |void| **set_emission_colors**\ (\ value\: [PackedColorArray](class_packedcolorarray.md)\ )
- [PackedColorArray](class_packedcolorarray.md) **get_emission_colors**\ (\ )

Sets the [Color](class_color.md)\ s to modulate particles by when using `EMISSION_SHAPE_POINTS` or `EMISSION_SHAPE_DIRECTED_POINTS`.

**Note:** `emission_colors` multiplies the particle mesh's vertex colors. To have a visible effect on a [BaseMaterial3D](class_basematerial3d.md), [BaseMaterial3D.vertex_color_use_as_albedo](class_basematerial3d.md) *must* be `true`. For a [ShaderMaterial](class_shadermaterial.md), `ALBEDO *= COLOR.rgb;` must be inserted in the shader's `fragment()` function. Otherwise, `emission_colors` will have no visible effect.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedColorArray](class_packedcolorarray.md) for more details.


----





- |void| **set_emission_normals**\ (\ value\: [PackedVector3Array](class_packedvector3array.md)\ )
- [PackedVector3Array](class_packedvector3array.md) **get_emission_normals**\ (\ )

Sets the direction the particles will be emitted in when using `EMISSION_SHAPE_DIRECTED_POINTS`.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector3Array](class_packedvector3array.md) for more details.


----





- |void| **set_emission_points**\ (\ value\: [PackedVector3Array](class_packedvector3array.md)\ )
- [PackedVector3Array](class_packedvector3array.md) **get_emission_points**\ (\ )

Sets the initial positions to spawn particles when using `EMISSION_SHAPE_POINTS` or `EMISSION_SHAPE_DIRECTED_POINTS`.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector3Array](class_packedvector3array.md) for more details.


----





- |void| **set_emission_ring_axis**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_emission_ring_axis**\ (\ )

The axis of the ring when using the emitter `EMISSION_SHAPE_RING`.


----





- |void| **set_emission_ring_cone_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_emission_ring_cone_angle**\ (\ )

The angle of the cone when using the emitter `EMISSION_SHAPE_RING`. The default angle of 90 degrees results in a ring, while an angle of 0 degrees results in a cone. Intermediate values will result in a ring where one end is larger than the other.

**Note:** Depending on `emission_ring_height`, the angle may be clamped if the ring's end is reached to form a perfect cone.


----





- |void| **set_emission_ring_height**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_emission_ring_height**\ (\ )

The height of the ring when using the emitter `EMISSION_SHAPE_RING`.


----





- |void| **set_emission_ring_inner_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_emission_ring_inner_radius**\ (\ )

The inner radius of the ring when using the emitter `EMISSION_SHAPE_RING`.


----





- |void| **set_emission_ring_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_emission_ring_radius**\ (\ )

The radius of the ring when using the emitter `EMISSION_SHAPE_RING`.


----





- |void| **set_emission_shape**\ (\ value\: `EmissionShape`\ )
- `EmissionShape` **get_emission_shape**\ (\ )

Particles will be emitted inside this region.


----





- |void| **set_emission_sphere_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_emission_sphere_radius**\ (\ )

The sphere's radius if `EmissionShape` is set to `EMISSION_SHAPE_SPHERE`.


----





- |void| **set_emitting**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_emitting**\ (\ )

If `true`, particles are being emitted. `emitting` can be used to start and stop particles from emitting. However, if `one_shot` is `true` setting `emitting` to `true` will not restart the emission cycle until after all active particles finish processing. You can use the `finished` signal to be notified once all active particles finish processing.


----





- |void| **set_explosiveness_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_explosiveness_ratio**\ (\ )

How rapidly particles in an emission cycle are emitted. If greater than `0`, there will be a gap in emissions before the next cycle begins.


----





- |void| **set_fixed_fps**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_fixed_fps**\ (\ )

The particle system's frame rate is fixed to a value. For example, changing the value to 2 will make the particles render at 2 frames per second. Note this does not slow down the particle system itself.


----





- |void| **set_flatness**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_flatness**\ (\ )

Amount of `spread` in Y/Z plane. A value of `1` restricts particles to X/Z plane.


----





- |void| **set_fractional_delta**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_fractional_delta**\ (\ )

If `true`, results in fractional delta calculation which has a smoother particles display effect.


----





- |void| **set_gravity**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_gravity**\ (\ )

Gravity applied to every particle.


----





- |void| **set_param_curve**\ (\ param\: `Parameter`, curve\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_param_curve**\ (\ param\: `Parameter`\ ) |const|

Each particle's hue will vary along this [Curve](class_curve.md). Should be a unit [Curve](class_curve.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum hue variation.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum hue variation.


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum value of the initial velocity.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum value of the initial velocity.


----





- |void| **set_lifetime**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_lifetime**\ (\ )

Amount of time each particle will exist.


----





- |void| **set_lifetime_randomness**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_lifetime_randomness**\ (\ )

Particle lifetime randomness ratio.


----





- |void| **set_param_curve**\ (\ param\: `Parameter`, curve\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_param_curve**\ (\ param\: `Parameter`\ ) |const|

Each particle's linear acceleration will vary along this [Curve](class_curve.md). Should be a unit [Curve](class_curve.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum linear acceleration.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum linear acceleration.


----





- |void| **set_use_local_coordinates**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_local_coordinates**\ (\ )

If `true`, particles use the parent node's coordinate space (known as local coordinates). This will cause particles to move and rotate along the **CPUParticles3D** node (and its parents) when it is moved or rotated. If `false`, particles use global coordinates; they will not move or rotate along the **CPUParticles3D** node (and its parents) when it is moved or rotated.


----





- |void| **set_mesh**\ (\ value\: [Mesh](class_mesh.md)\ )
- [Mesh](class_mesh.md) **get_mesh**\ (\ )

The [Mesh](class_mesh.md) used for each particle. If `null`, particles will be spheres.


----





- |void| **set_one_shot**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_one_shot**\ (\ )

If `true`, only one emission cycle occurs. If set `true` during a cycle, emission will stop at the cycle's end.


----





- |void| **set_param_curve**\ (\ param\: `Parameter`, curve\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_param_curve**\ (\ param\: `Parameter`\ ) |const|

Each particle's orbital velocity will vary along this [Curve](class_curve.md). Should be a unit [Curve](class_curve.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum orbit velocity.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum orbit velocity.


----





- |void| **set_particle_flag**\ (\ particle_flag\: `ParticleFlags`, enable\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_particle_flag**\ (\ particle_flag\: `ParticleFlags`\ ) |const|

Align Y axis of particle with the direction of its velocity.


----





- |void| **set_particle_flag**\ (\ particle_flag\: `ParticleFlags`, enable\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_particle_flag**\ (\ particle_flag\: `ParticleFlags`\ ) |const|

If `true`, particles will not move on the Z axis.


----





- |void| **set_particle_flag**\ (\ particle_flag\: `ParticleFlags`, enable\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_particle_flag**\ (\ particle_flag\: `ParticleFlags`\ ) |const|

If `true`, particles rotate around Y axis by `angle_min`.


----





- |void| **set_pre_process_time**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_pre_process_time**\ (\ )

Particle system starts as if it had already run for this many seconds.


----





- |void| **set_param_curve**\ (\ param\: `Parameter`, curve\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_param_curve**\ (\ param\: `Parameter`\ ) |const|

Each particle's radial acceleration will vary along this [Curve](class_curve.md). Should be a unit [Curve](class_curve.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum radial acceleration.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum radial acceleration.


----





- |void| **set_randomness_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_randomness_ratio**\ (\ )

Emission lifetime randomness ratio.


----





- |void| **set_param_curve**\ (\ param\: `Parameter`, curve\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_param_curve**\ (\ param\: `Parameter`\ ) |const|

Each particle's scale will vary along this [Curve](class_curve.md). Should be a unit [Curve](class_curve.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum scale.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum scale.


----





- |void| **set_scale_curve_x**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_scale_curve_x**\ (\ )

Curve for the scale over life, along the x axis.


----





- |void| **set_scale_curve_y**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_scale_curve_y**\ (\ )

Curve for the scale over life, along the y axis.


----





- |void| **set_scale_curve_z**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_scale_curve_z**\ (\ )

Curve for the scale over life, along the z axis.


----





- |void| **set_seed**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_seed**\ (\ )

Sets the random seed used by the particle system. Only effective if `use_fixed_seed` is `true`.


----





- |void| **set_speed_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_speed_scale**\ (\ )

Particle system's running speed scaling ratio. A value of `0` can be used to pause the particles.


----





- |void| **set_split_scale**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_split_scale**\ (\ )

If set to `true`, three different scale curves can be specified, one per scale axis.


----





- |void| **set_spread**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_spread**\ (\ )

Each particle's initial direction range from `+spread` to `-spread` degrees. Applied to X/Z plane and Y/Z planes.


----





- |void| **set_param_curve**\ (\ param\: `Parameter`, curve\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_param_curve**\ (\ param\: `Parameter`\ ) |const|

Each particle's tangential acceleration will vary along this [Curve](class_curve.md). Should be a unit [Curve](class_curve.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum tangent acceleration.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum tangent acceleration.


----





- |void| **set_use_fixed_seed**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_fixed_seed**\ (\ )

If `true`, particles will use the same seed for every simulation using the seed defined in `seed`. This is useful for situations where the visual outcome should be consistent across replays, for example when using Movie Maker mode.


----





- |void| **set_visibility_aabb**\ (\ value\: [AABB](class_aabb.md)\ )
- [AABB](class_aabb.md) **get_visibility_aabb**\ (\ )

The [AABB](class_aabb.md) that determines the node's region which needs to be visible on screen for the particle system to be active.

Grow the box if particles suddenly appear/disappear when the node enters/exits the screen. The [AABB](class_aabb.md) can be grown via code or with the **Particles → Generate AABB** editor tool.


----



## Method Descriptions





Returns the axis-aligned bounding box that contains all the particles that are active in the current frame.


----



|void| **convert_from_particles**\ (\ particles\: [Node](class_node.md)\ ) `🔗`

Sets this node's properties to match a given [GPUParticles3D](class_gpuparticles3d.md) node with an assigned [ParticleProcessMaterial](class_particleprocessmaterial.md).


----




Returns the [Curve](class_curve.md) of the parameter specified by `Parameter`.


----




Returns the maximum value range for the given parameter.


----




Returns the minimum value range for the given parameter.


----




Returns the enabled state of the given particle flag.


----



|void| **request_particles_process**\ (\ process_time\: [float](class_float.md), process_time_residual\: [float](class_float.md) = 0.0\ ) `🔗`

Requests the particles to process for extra process time during a single frame.

\ `process_time` defines the time that the particles will process while emitting is on. `process_time_residual` defines the time that particles will process with emitting turned off for the simulation. When combined with `speed_scale` set to `0.0`, this is useful to be able to seek a particle system timeline.


----



|void| **restart**\ (\ keep_seed\: [bool](class_bool.md) = false\ ) `🔗`

Restarts the particle emitter.

If `keep_seed` is `true`, the current random seed will be preserved. Useful for seeking and playback.


----



|void| **set_param_curve**\ (\ param\: `Parameter`, curve\: [Curve](class_curve.md)\ ) `🔗`

Sets the [Curve](class_curve.md) of the parameter specified by `Parameter`. Should be a unit [Curve](class_curve.md).


----



|void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ ) `🔗`

Sets the maximum value for the given parameter.


----



|void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ ) `🔗`

Sets the minimum value for the given parameter.


----



|void| **set_particle_flag**\ (\ particle_flag\: `ParticleFlags`, enable\: [bool](class_bool.md)\ ) `🔗`

Enables or disables the given particle flag.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [GPUParticles3D](class_gpuparticles3d.md) · [int](class_int.md) · [Curve](class_curve.md) · [float](class_float.md) · [Color](class_color.md) · [Gradient](class_gradient.md) · [Vector3](class_vector3.md) · [PackedColorArray](class_packedcolorarray.md) · [PackedVector3Array](class_packedvector3array.md) · [bool](class_bool.md) · [Mesh](class_mesh.md) · [AABB](class_aabb.md) · [BaseMaterial3D](class_basematerial3d.md) · [ShaderMaterial](class_shadermaterial.md) · [ParticleProcessMaterial](class_particleprocessmaterial.md)
