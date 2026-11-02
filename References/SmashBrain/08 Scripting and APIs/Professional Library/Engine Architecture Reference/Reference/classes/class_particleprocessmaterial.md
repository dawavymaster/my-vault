---
title: "Godot 4.7 - ParticleProcessMaterial"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_particleprocessmaterial.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_particleprocessmaterial.rst) · [Unmodified local source](../../Source%20Files/classes/class_particleprocessmaterial.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ParticleProcessMaterial


**Inherits:** [Material](class_material.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Holds a particle configuration for [GPUParticles2D](class_gpuparticles2d.md) or [GPUParticles3D](class_gpuparticles3d.md) nodes.



## Description


**ParticleProcessMaterial** defines particle properties and behavior. It is used in the `process_material` of the [GPUParticles2D](class_gpuparticles2d.md) and [GPUParticles3D](class_gpuparticles3d.md) nodes. Some of this material's properties are applied to each particle when emitted, while others can have a [CurveTexture](class_curvetexture.md) or a [GradientTexture1D](https://docs.godotengine.org/en/4.7/classes/class_gradienttexture1d.html) applied to vary numerical or color values over the lifetime of the particle.



## Properties




```text
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`alpha_curve<class_ParticleProcessMaterial_property_alpha_curve>`                                                 |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`angle_curve<class_ParticleProcessMaterial_property_angle_curve>`                                                 |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`angle_max<class_ParticleProcessMaterial_property_angle_max>`                                                     | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`angle_min<class_ParticleProcessMaterial_property_angle_min>`                                                     | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`angular_velocity_curve<class_ParticleProcessMaterial_property_angular_velocity_curve>`                           |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`angular_velocity_max<class_ParticleProcessMaterial_property_angular_velocity_max>`                               | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`angular_velocity_min<class_ParticleProcessMaterial_property_angular_velocity_min>`                               | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`anim_offset_curve<class_ParticleProcessMaterial_property_anim_offset_curve>`                                     |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`anim_offset_max<class_ParticleProcessMaterial_property_anim_offset_max>`                                         | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`anim_offset_min<class_ParticleProcessMaterial_property_anim_offset_min>`                                         | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`anim_speed_curve<class_ParticleProcessMaterial_property_anim_speed_curve>`                                       |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`anim_speed_max<class_ParticleProcessMaterial_property_anim_speed_max>`                                           | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`anim_speed_min<class_ParticleProcessMaterial_property_anim_speed_min>`                                           | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                            | :ref:`attractor_interaction_enabled<class_ParticleProcessMaterial_property_attractor_interaction_enabled>`             | ``true``                |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`collision_bounce<class_ParticleProcessMaterial_property_collision_bounce>`                                       |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`collision_friction<class_ParticleProcessMaterial_property_collision_friction>`                                   |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`CollisionMode<enum_ParticleProcessMaterial_CollisionMode>`   | :ref:`collision_mode<class_ParticleProcessMaterial_property_collision_mode>`                                           | ``0``                   |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                            | :ref:`collision_use_scale<class_ParticleProcessMaterial_property_collision_use_scale>`                                 | ``false``               |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Color<class_Color>`                                          | :ref:`color<class_ParticleProcessMaterial_property_color>`                                                             | ``Color(1, 1, 1, 1)``   |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`color_initial_ramp<class_ParticleProcessMaterial_property_color_initial_ramp>`                                   |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`color_ramp<class_ParticleProcessMaterial_property_color_ramp>`                                                   |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`damping_curve<class_ParticleProcessMaterial_property_damping_curve>`                                             |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`damping_max<class_ParticleProcessMaterial_property_damping_max>`                                                 | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`damping_min<class_ParticleProcessMaterial_property_damping_min>`                                                 | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`direction<class_ParticleProcessMaterial_property_direction>`                                                     | ``Vector3(1, 0, 0)``    |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`directional_velocity_curve<class_ParticleProcessMaterial_property_directional_velocity_curve>`                   |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`directional_velocity_max<class_ParticleProcessMaterial_property_directional_velocity_max>`                       |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`directional_velocity_min<class_ParticleProcessMaterial_property_directional_velocity_min>`                       |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`emission_box_extents<class_ParticleProcessMaterial_property_emission_box_extents>`                               |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`emission_color_texture<class_ParticleProcessMaterial_property_emission_color_texture>`                           |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`emission_curve<class_ParticleProcessMaterial_property_emission_curve>`                                           |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`emission_normal_texture<class_ParticleProcessMaterial_property_emission_normal_texture>`                         |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                              | :ref:`emission_point_count<class_ParticleProcessMaterial_property_emission_point_count>`                               |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`emission_point_texture<class_ParticleProcessMaterial_property_emission_point_texture>`                           |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`emission_ring_axis<class_ParticleProcessMaterial_property_emission_ring_axis>`                                   |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`emission_ring_cone_angle<class_ParticleProcessMaterial_property_emission_ring_cone_angle>`                       |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`emission_ring_height<class_ParticleProcessMaterial_property_emission_ring_height>`                               |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`emission_ring_inner_radius<class_ParticleProcessMaterial_property_emission_ring_inner_radius>`                   |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`emission_ring_radius<class_ParticleProcessMaterial_property_emission_ring_radius>`                               |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`EmissionShape<enum_ParticleProcessMaterial_EmissionShape>`   | :ref:`emission_shape<class_ParticleProcessMaterial_property_emission_shape>`                                           | ``0``                   |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`emission_shape_offset<class_ParticleProcessMaterial_property_emission_shape_offset>`                             | ``Vector3(0, 0, 0)``    |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`emission_shape_scale<class_ParticleProcessMaterial_property_emission_shape_scale>`                               | ``Vector3(1, 1, 1)``    |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`emission_sphere_radius<class_ParticleProcessMaterial_property_emission_sphere_radius>`                           |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`flatness<class_ParticleProcessMaterial_property_flatness>`                                                       | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`gravity<class_ParticleProcessMaterial_property_gravity>`                                                         | ``Vector3(0, -9.8, 0)`` |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`hue_variation_curve<class_ParticleProcessMaterial_property_hue_variation_curve>`                                 |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`hue_variation_max<class_ParticleProcessMaterial_property_hue_variation_max>`                                     | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`hue_variation_min<class_ParticleProcessMaterial_property_hue_variation_min>`                                     | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`inherit_velocity_ratio<class_ParticleProcessMaterial_property_inherit_velocity_ratio>`                           | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`initial_velocity_max<class_ParticleProcessMaterial_property_initial_velocity_max>`                               | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`initial_velocity_min<class_ParticleProcessMaterial_property_initial_velocity_min>`                               | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`lifetime_randomness<class_ParticleProcessMaterial_property_lifetime_randomness>`                                 | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`linear_accel_curve<class_ParticleProcessMaterial_property_linear_accel_curve>`                                   |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`linear_accel_max<class_ParticleProcessMaterial_property_linear_accel_max>`                                       | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`linear_accel_min<class_ParticleProcessMaterial_property_linear_accel_min>`                                       | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`orbit_velocity_curve<class_ParticleProcessMaterial_property_orbit_velocity_curve>`                               |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`orbit_velocity_max<class_ParticleProcessMaterial_property_orbit_velocity_max>`                                   | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`orbit_velocity_min<class_ParticleProcessMaterial_property_orbit_velocity_min>`                                   | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                            | :ref:`particle_flag_align_y<class_ParticleProcessMaterial_property_particle_flag_align_y>`                             | ``false``               |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                            | :ref:`particle_flag_damping_as_friction<class_ParticleProcessMaterial_property_particle_flag_damping_as_friction>`     | ``false``               |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                            | :ref:`particle_flag_disable_z<class_ParticleProcessMaterial_property_particle_flag_disable_z>`                         | ``false``               |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                            | :ref:`particle_flag_inherit_emitter_scale<class_ParticleProcessMaterial_property_particle_flag_inherit_emitter_scale>` | ``false``               |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                            | :ref:`particle_flag_rotate_y<class_ParticleProcessMaterial_property_particle_flag_rotate_y>`                           | ``false``               |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`radial_accel_curve<class_ParticleProcessMaterial_property_radial_accel_curve>`                                   |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`radial_accel_max<class_ParticleProcessMaterial_property_radial_accel_max>`                                       | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`radial_accel_min<class_ParticleProcessMaterial_property_radial_accel_min>`                                       | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`radial_velocity_curve<class_ParticleProcessMaterial_property_radial_velocity_curve>`                             |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`radial_velocity_max<class_ParticleProcessMaterial_property_radial_velocity_max>`                                 | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`radial_velocity_min<class_ParticleProcessMaterial_property_radial_velocity_min>`                                 | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`rotation_3d_max<class_ParticleProcessMaterial_property_rotation_3d_max>`                                         |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`rotation_3d_min<class_ParticleProcessMaterial_property_rotation_3d_min>`                                         |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`rotation_velocity_3d_curve<class_ParticleProcessMaterial_property_rotation_velocity_3d_curve>`                   |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`rotation_velocity_3d_max<class_ParticleProcessMaterial_property_rotation_velocity_3d_max>`                       |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`rotation_velocity_3d_min<class_ParticleProcessMaterial_property_rotation_velocity_3d_min>`                       |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`scale_3d_max<class_ParticleProcessMaterial_property_scale_3d_max>`                                               |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`scale_3d_min<class_ParticleProcessMaterial_property_scale_3d_min>`                                               |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`scale_curve<class_ParticleProcessMaterial_property_scale_curve>`                                                 |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`scale_max<class_ParticleProcessMaterial_property_scale_max>`                                                     | ``1.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`scale_min<class_ParticleProcessMaterial_property_scale_min>`                                                     | ``1.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`scale_over_velocity_curve<class_ParticleProcessMaterial_property_scale_over_velocity_curve>`                     |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`scale_over_velocity_max<class_ParticleProcessMaterial_property_scale_over_velocity_max>`                         | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`scale_over_velocity_min<class_ParticleProcessMaterial_property_scale_over_velocity_min>`                         | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`spread<class_ParticleProcessMaterial_property_spread>`                                                           | ``45.0``                |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                              | :ref:`sub_emitter_amount_at_collision<class_ParticleProcessMaterial_property_sub_emitter_amount_at_collision>`         |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                              | :ref:`sub_emitter_amount_at_end<class_ParticleProcessMaterial_property_sub_emitter_amount_at_end>`                     |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                              | :ref:`sub_emitter_amount_at_start<class_ParticleProcessMaterial_property_sub_emitter_amount_at_start>`                 |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`sub_emitter_frequency<class_ParticleProcessMaterial_property_sub_emitter_frequency>`                             |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                            | :ref:`sub_emitter_keep_velocity<class_ParticleProcessMaterial_property_sub_emitter_keep_velocity>`                     | ``false``               |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`SubEmitterMode<enum_ParticleProcessMaterial_SubEmitterMode>` | :ref:`sub_emitter_mode<class_ParticleProcessMaterial_property_sub_emitter_mode>`                                       | ``0``                   |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`tangential_accel_curve<class_ParticleProcessMaterial_property_tangential_accel_curve>`                           |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`tangential_accel_max<class_ParticleProcessMaterial_property_tangential_accel_max>`                               | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`tangential_accel_min<class_ParticleProcessMaterial_property_tangential_accel_min>`                               | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                            | :ref:`turbulence_enabled<class_ParticleProcessMaterial_property_turbulence_enabled>`                                   | ``false``               |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`turbulence_influence_max<class_ParticleProcessMaterial_property_turbulence_influence_max>`                       | ``0.1``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`turbulence_influence_min<class_ParticleProcessMaterial_property_turbulence_influence_min>`                       | ``0.1``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`turbulence_influence_over_life<class_ParticleProcessMaterial_property_turbulence_influence_over_life>`           |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`turbulence_initial_displacement_max<class_ParticleProcessMaterial_property_turbulence_initial_displacement_max>` | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`turbulence_initial_displacement_min<class_ParticleProcessMaterial_property_turbulence_initial_displacement_min>` | ``0.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`turbulence_noise_scale<class_ParticleProcessMaterial_property_turbulence_noise_scale>`                           | ``9.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`turbulence_noise_speed<class_ParticleProcessMaterial_property_turbulence_noise_speed>`                           | ``Vector3(0, 0, 0)``    |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`turbulence_noise_speed_random<class_ParticleProcessMaterial_property_turbulence_noise_speed_random>`             | ``0.2``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                                          | :ref:`turbulence_noise_strength<class_ParticleProcessMaterial_property_turbulence_noise_strength>`                     | ``1.0``                 |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                            | :ref:`use_rotation_3d<class_ParticleProcessMaterial_property_use_rotation_3d>`                                         | ``false``               |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                            | :ref:`use_rotation_velocity_3d<class_ParticleProcessMaterial_property_use_rotation_velocity_3d>`                       | ``false``               |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                            | :ref:`use_scale_3d<class_ParticleProcessMaterial_property_use_scale_3d>`                                               | ``false``               |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>`                                  | :ref:`velocity_limit_curve<class_ParticleProcessMaterial_property_velocity_limit_curve>`                               |                         |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                                      | :ref:`velocity_pivot<class_ParticleProcessMaterial_property_velocity_pivot>`                                           | ``Vector3(0, 0, 0)``    |
+--------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+-------------------------+
```




## Methods




```text
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`     | :ref:`get_param<class_ParticleProcessMaterial_method_get_param>`\ (\ param\: :ref:`Parameter<enum_ParticleProcessMaterial_Parameter>`\ ) |const|                                                           |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`         | :ref:`get_param_max<class_ParticleProcessMaterial_method_get_param_max>`\ (\ param\: :ref:`Parameter<enum_ParticleProcessMaterial_Parameter>`\ ) |const|                                                   |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`         | :ref:`get_param_min<class_ParticleProcessMaterial_method_get_param_min>`\ (\ param\: :ref:`Parameter<enum_ParticleProcessMaterial_Parameter>`\ ) |const|                                                   |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`get_param_texture<class_ParticleProcessMaterial_method_get_param_texture>`\ (\ param\: :ref:`Parameter<enum_ParticleProcessMaterial_Parameter>`\ ) |const|                                           |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`get_particle_flag<class_ParticleProcessMaterial_method_get_particle_flag>`\ (\ particle_flag\: :ref:`ParticleFlags<enum_ParticleProcessMaterial_ParticleFlags>`\ ) |const|                           |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_param<class_ParticleProcessMaterial_method_set_param>`\ (\ param\: :ref:`Parameter<enum_ParticleProcessMaterial_Parameter>`, value\: :ref:`Vector2<class_Vector2>`\ )                            |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_param_max<class_ParticleProcessMaterial_method_set_param_max>`\ (\ param\: :ref:`Parameter<enum_ParticleProcessMaterial_Parameter>`, value\: :ref:`float<class_float>`\ )                        |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_param_min<class_ParticleProcessMaterial_method_set_param_min>`\ (\ param\: :ref:`Parameter<enum_ParticleProcessMaterial_Parameter>`, value\: :ref:`float<class_float>`\ )                        |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_param_texture<class_ParticleProcessMaterial_method_set_param_texture>`\ (\ param\: :ref:`Parameter<enum_ParticleProcessMaterial_Parameter>`, texture\: :ref:`Texture2D<class_Texture2D>`\ )      |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_particle_flag<class_ParticleProcessMaterial_method_set_particle_flag>`\ (\ particle_flag\: :ref:`ParticleFlags<enum_ParticleProcessMaterial_ParticleFlags>`, enable\: :ref:`bool<class_bool>`\ ) |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**emission_shape_changed**\ (\ ) `🔗`

Emitted when this material's emission shape is changed in any way. This includes changes to `emission_shape`, `emission_shape_scale`, or `emission_sphere_radius`, and any other property that affects the emission shape's offset, size, scale, or orientation.

**Note:** This signal is only emitted inside the editor for performance reasons.


----



## Enumerations




enum **Parameter**: `🔗`




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set initial velocity properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set angular velocity properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set orbital velocity properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set linear acceleration properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set radial acceleration properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set tangential acceleration properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set damping properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set angle properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set scale properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set hue variation properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set animation speed properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set animation offset properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set radial velocity properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set directional velocity properties.




Use with `set_param_min()`, `set_param_max()`, and `set_param_texture()` to set scale over velocity properties.




Represents the size of the `Parameter` enum.




Use with `set_param_min()` and `set_param_max()` to set the turbulence minimum und maximum influence on each particles velocity.




Use with `set_param_min()` and `set_param_max()` to set the turbulence minimum and maximum displacement of the particles spawn position.




Use with `set_param_texture()` to set the turbulence influence over the particles life time.


----



enum **ParticleFlags**: `🔗`




Use with `set_particle_flag()` to set `particle_flag_align_y`.




Use with `set_particle_flag()` to set `particle_flag_rotate_y`.




Use with `set_particle_flag()` to set `particle_flag_disable_z`.





	There is currently no description for this enum. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!







	There is currently no description for this enum. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!






Represents the size of the `ParticleFlags` enum.


----



enum **EmissionShape**: `🔗`




All particles will be emitted from a single point.




Particles will be emitted in the volume of a sphere.




Particles will be emitted on the surface of a sphere.




Particles will be emitted in the volume of a box.




Particles will be emitted at a position determined by sampling a random point on the `emission_point_texture`. Particle color will be modulated by `emission_color_texture`.




Particles will be emitted at a position determined by sampling a random point on the `emission_point_texture`. Particle velocity and rotation will be set based on `emission_normal_texture`. Particle color will be modulated by `emission_color_texture`.




Particles will be emitted in a ring or cylinder.




Represents the size of the `EmissionShape` enum.


----



enum **SubEmitterMode**: `🔗`




The subemitter is disabled.




The submitter is emitted on the constant interval defined by `sub_emitter_frequency`.




The subemitter is emitted at the end of the particle's lifetime.




The subemitter is emitted when the particle collides.




The subemitter is emitted when the particle spawns.




Represents the size of the `SubEmitterMode` enum.


----



enum **CollisionMode**: `🔗`




No collision for particles. Particles will go through [GPUParticlesCollision3D](class_gpuparticlescollision3d.md) nodes.








Hide particles instantly when colliding with a [GPUParticlesCollision3D](class_gpuparticlescollision3d.md) node. This can be combined with a subemitter that uses the `COLLISION_RIGID` collision mode to "replace" the parent particle with the subemitter on impact.




Represents the size of the `CollisionMode` enum.


----



## Property Descriptions






- |void| **set_alpha_curve**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_alpha_curve**\ (\ )

The alpha value of each particle's color will be multiplied by this [CurveTexture](class_curvetexture.md) over its lifetime.

**Note:** `alpha_curve` multiplies the particle mesh's vertex colors. To have a visible effect on a [BaseMaterial3D](class_basematerial3d.md), [BaseMaterial3D.vertex_color_use_as_albedo](class_basematerial3d.md) *must* be `true`. For a [ShaderMaterial](class_shadermaterial.md), `ALPHA *= COLOR.a;` must be inserted in the shader's `fragment()` function. Otherwise, `alpha_curve` will have no visible effect.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

Each particle's rotation will be animated along this [CurveTexture](class_curvetexture.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum initial rotation applied to each particle, in degrees.

Only applied when `particle_flag_disable_z` or `particle_flag_rotate_y` are `true` or the [BaseMaterial3D](class_basematerial3d.md) being used to draw the particle is using [BaseMaterial3D.BILLBOARD_PARTICLES](class_basematerial3d.md).


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum equivalent of `angle_max`.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

Each particle's angular velocity (rotation speed) will vary along this [CurveTexture](class_curvetexture.md) over its lifetime.


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum initial angular velocity (rotation speed) applied to each particle in *degrees* per second.

Only applied when `particle_flag_disable_z` or `particle_flag_rotate_y` are `true` or the [BaseMaterial3D](class_basematerial3d.md) being used to draw the particle is using [BaseMaterial3D.BILLBOARD_PARTICLES](class_basematerial3d.md).


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum equivalent of `angular_velocity_max`.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

Each particle's animation offset will vary along this [CurveTexture](class_curvetexture.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum animation offset that corresponds to frame index in the texture. `0` is the first frame, `1` is the last one. See [CanvasItemMaterial.particles_animation](class_canvasitemmaterial.md).


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum equivalent of `anim_offset_max`.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

Each particle's animation speed will vary along this [CurveTexture](class_curvetexture.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum particle animation speed. Animation speed of `1` means that the particles will make full `0` to `1` offset cycle during lifetime, `2` means `2` cycles etc.

With animation speed greater than `1`, remember to enable [CanvasItemMaterial.particles_anim_loop](class_canvasitemmaterial.md) property if you want the animation to repeat.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum equivalent of `anim_speed_max`.


----





- |void| **set_attractor_interaction_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_attractor_interaction_enabled**\ (\ )

If `true`, interaction with particle attractors is enabled. In 3D, attraction only occurs within the area defined by the [GPUParticles3D](class_gpuparticles3d.md) node's [GPUParticles3D.visibility_aabb](class_gpuparticles3d.md).


----





- |void| **set_collision_bounce**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_collision_bounce**\ (\ )

The particles' bounciness. Values range from `0` (no bounce) to `1` (full bounciness). Only effective if `collision_mode` is `COLLISION_RIGID`.


----





- |void| **set_collision_friction**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_collision_friction**\ (\ )

The particles' friction. Values range from `0` (frictionless) to `1` (maximum friction). Only effective if `collision_mode` is `COLLISION_RIGID`.


----





- |void| **set_collision_mode**\ (\ value\: `CollisionMode`\ )
- `CollisionMode` **get_collision_mode**\ (\ )

The particles' collision mode.

**Note:** 3D Particles can only collide with [GPUParticlesCollision3D](class_gpuparticlescollision3d.md) nodes, not [PhysicsBody3D](class_physicsbody3d.md) nodes. To make particles collide with various objects, you can add [GPUParticlesCollision3D](class_gpuparticlescollision3d.md) nodes as children of [PhysicsBody3D](class_physicsbody3d.md) nodes. In 3D, collisions only occur within the area defined by the [GPUParticles3D](class_gpuparticles3d.md) node's [GPUParticles3D.visibility_aabb](class_gpuparticles3d.md).

**Note:** 2D Particles can only collide with [LightOccluder2D](https://docs.godotengine.org/en/4.7/classes/class_lightoccluder2d.html) nodes, not [PhysicsBody2D](class_physicsbody2d.md) nodes.


----





- |void| **set_collision_use_scale**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_collision_using_scale**\ (\ )

If `true`, [GPUParticles3D.collision_base_size](class_gpuparticles3d.md) is multiplied by the particle's effective scale (see `scale_min`, `scale_max`, `scale_curve`, and `scale_over_velocity_curve`).


----





- |void| **set_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_color**\ (\ )

Each particle's initial color. If the [GPUParticles2D](class_gpuparticles2d.md)'s `texture` is defined, it will be multiplied by this color.

**Note:** `color` multiplies the particle mesh's vertex colors. To have a visible effect on a [BaseMaterial3D](class_basematerial3d.md), [BaseMaterial3D.vertex_color_use_as_albedo](class_basematerial3d.md) *must* be `true`. For a [ShaderMaterial](class_shadermaterial.md), `ALBEDO *= COLOR.rgb;` must be inserted in the shader's `fragment()` function. Otherwise, `color` will have no visible effect.


----





- |void| **set_color_initial_ramp**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_color_initial_ramp**\ (\ )

Each particle's initial color will vary along this [GradientTexture1D](https://docs.godotengine.org/en/4.7/classes/class_gradienttexture1d.html) (multiplied with `color`).

**Note:** `color_initial_ramp` multiplies the particle mesh's vertex colors. To have a visible effect on a [BaseMaterial3D](class_basematerial3d.md), [BaseMaterial3D.vertex_color_use_as_albedo](class_basematerial3d.md) *must* be `true`. For a [ShaderMaterial](class_shadermaterial.md), `ALBEDO *= COLOR.rgb;` must be inserted in the shader's `fragment()` function. Otherwise, `color_initial_ramp` will have no visible effect.


----





- |void| **set_color_ramp**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_color_ramp**\ (\ )

Each particle's color will vary along this [GradientTexture1D](https://docs.godotengine.org/en/4.7/classes/class_gradienttexture1d.html) over its lifetime (multiplied with `color`).

**Note:** `color_ramp` multiplies the particle mesh's vertex colors. To have a visible effect on a [BaseMaterial3D](class_basematerial3d.md), [BaseMaterial3D.vertex_color_use_as_albedo](class_basematerial3d.md) *must* be `true`. For a [ShaderMaterial](class_shadermaterial.md), `ALBEDO *= COLOR.rgb;` must be inserted in the shader's `fragment()` function. Otherwise, `color_ramp` will have no visible effect.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

Damping will vary along this [CurveTexture](class_curvetexture.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

The maximum rate at which particles lose velocity. For example value of `100` means that the particle will go from `100` velocity to `0` in `1` second.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum equivalent of `damping_max`.


----





- |void| **set_direction**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_direction**\ (\ )

Unit vector specifying the particles' emission direction.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

A curve that specifies the velocity along each of the axes of the particle system along its lifetime.

**Note:** Animated velocities will not be affected by damping, use `velocity_limit_curve` instead.


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum directional velocity value, which is multiplied by `directional_velocity_curve`.

**Note:** Animated velocities will not be affected by damping, use `velocity_limit_curve` instead.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum directional velocity value, which is multiplied by `directional_velocity_curve`.

**Note:** Animated velocities will not be affected by damping, use `velocity_limit_curve` instead.


----





- |void| **set_emission_box_extents**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_emission_box_extents**\ (\ )

The box's extents if `emission_shape` is set to `EMISSION_SHAPE_BOX`.

**Note:** `emission_box_extents` starts from the center point and applies the X, Y, and Z values in both directions. The size is twice the area of the extents.


----





- |void| **set_emission_color_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_emission_color_texture**\ (\ )

Particle color will be modulated by color determined by sampling this texture at the same point as the `emission_point_texture`.

**Note:** `emission_color_texture` multiplies the particle mesh's vertex colors. To have a visible effect on a [BaseMaterial3D](class_basematerial3d.md), [BaseMaterial3D.vertex_color_use_as_albedo](class_basematerial3d.md) *must* be `true`. For a [ShaderMaterial](class_shadermaterial.md), `ALBEDO *= COLOR.rgb;` must be inserted in the shader's `fragment()` function. Otherwise, `emission_color_texture` will have no visible effect.


----





- |void| **set_emission_curve**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_emission_curve**\ (\ )

Each particle's color will be multiplied by this [CurveTexture](class_curvetexture.md) over its lifetime.

**Note:** `emission_curve` multiplies the particle mesh's vertex colors. To have a visible effect on a [BaseMaterial3D](class_basematerial3d.md), [BaseMaterial3D.vertex_color_use_as_albedo](class_basematerial3d.md) *must* be `true`. For a [ShaderMaterial](class_shadermaterial.md), `ALBEDO *= COLOR.rgb;` must be inserted in the shader's `fragment()` function. Otherwise, `emission_curve` will have no visible effect.


----





- |void| **set_emission_normal_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_emission_normal_texture**\ (\ )

Particle velocity and rotation will be set by sampling this texture at the same point as the `emission_point_texture`. Used only in `EMISSION_SHAPE_DIRECTED_POINTS`. Can be created automatically from mesh or node by selecting "Create Emission Points from Mesh/Node" under the "Particles" tool in the toolbar.


----





- |void| **set_emission_point_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_emission_point_count**\ (\ )

The number of emission points if `emission_shape` is set to `EMISSION_SHAPE_POINTS` or `EMISSION_SHAPE_DIRECTED_POINTS`.


----





- |void| **set_emission_point_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_emission_point_texture**\ (\ )

Particles will be emitted at positions determined by sampling this texture at a random position. Used with `EMISSION_SHAPE_POINTS` and `EMISSION_SHAPE_DIRECTED_POINTS`. Can be created automatically from mesh or node by selecting "Create Emission Points from Mesh/Node" under the "Particles" tool in the toolbar.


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





- |void| **set_emission_shape_offset**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_emission_shape_offset**\ (\ )

The offset for the `emission_shape`, in local space.


----





- |void| **set_emission_shape_scale**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_emission_shape_scale**\ (\ )

The scale of the `emission_shape`, in local space.


----





- |void| **set_emission_sphere_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_emission_sphere_radius**\ (\ )

The sphere's radius if `emission_shape` is set to `EMISSION_SHAPE_SPHERE`.


----





- |void| **set_flatness**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_flatness**\ (\ )

Amount of `spread` along the Y axis.


----





- |void| **set_gravity**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_gravity**\ (\ )

Gravity applied to every particle.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

Each particle's hue will vary along this [CurveTexture](class_curvetexture.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum initial hue variation applied to each particle. It will shift the particle color's hue.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum equivalent of `hue_variation_max`.


----





- |void| **set_inherit_velocity_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_inherit_velocity_ratio**\ (\ )

Percentage of the velocity of the respective [GPUParticles2D](class_gpuparticles2d.md) or [GPUParticles3D](class_gpuparticles3d.md) inherited by each particle when spawning.


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum initial velocity magnitude for each particle. Direction comes from `direction` and `spread`.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum equivalent of `initial_velocity_max`.


----





- |void| **set_lifetime_randomness**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_lifetime_randomness**\ (\ )

Particle lifetime randomness ratio. The equation for the lifetime of a particle is `lifetime * (1.0 - randf() * lifetime_randomness)`. For example, a `lifetime_randomness` of `0.4` scales the lifetime between `0.6` to `1.0` of its original value.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

Each particle's linear acceleration will vary along this [CurveTexture](class_curvetexture.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum linear acceleration applied to each particle in the direction of motion.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum equivalent of `linear_accel_max`.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

Each particle's orbital velocity will vary along this [CurveTexture](class_curvetexture.md).

**Note:** For 3D orbital velocity, use a [CurveXYZTexture](class_curvexyztexture.md).

**Note:** Animated velocities will not be affected by damping, use `velocity_limit_curve` instead.


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum orbital velocity applied to each particle. Makes the particles circle around origin. Specified in number of full rotations around origin per second.

**Note:** Animated velocities will not be affected by damping, use `velocity_limit_curve` instead.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum equivalent of `orbit_velocity_max`.

**Note:** Animated velocities will not be affected by damping, use `velocity_limit_curve` instead.


----





- |void| **set_particle_flag**\ (\ particle_flag\: `ParticleFlags`, enable\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_particle_flag**\ (\ particle_flag\: `ParticleFlags`\ ) |const|

Align Y axis of particle with the direction of its velocity.


----





- |void| **set_particle_flag**\ (\ particle_flag\: `ParticleFlags`, enable\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_particle_flag**\ (\ particle_flag\: `ParticleFlags`\ ) |const|

Changes the behavior of the damping properties from a linear deceleration to a deceleration based on speed percentage.


----





- |void| **set_particle_flag**\ (\ particle_flag\: `ParticleFlags`, enable\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_particle_flag**\ (\ particle_flag\: `ParticleFlags`\ ) |const|

If `true`, particles will not move on the z axis.


----





- |void| **set_particle_flag**\ (\ particle_flag\: `ParticleFlags`, enable\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_particle_flag**\ (\ particle_flag\: `ParticleFlags`\ ) |const|

If `true`, particles will inherit the scale of the emitter.

**Note:** This has no effect when [GPUParticles3D.local_coords](class_gpuparticles3d.md) is `true`, since particles in local space are already affected by the emitter's scale.


----





- |void| **set_particle_flag**\ (\ particle_flag\: `ParticleFlags`, enable\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_particle_flag**\ (\ particle_flag\: `ParticleFlags`\ ) |const|

If `true`, particles rotate around Y axis by `angle_min`.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

Each particle's radial acceleration will vary along this [CurveTexture](class_curvetexture.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum radial acceleration applied to each particle. Makes particle accelerate away from the origin or towards it if negative.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum equivalent of `radial_accel_max`.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

A [CurveTexture](class_curvetexture.md) that defines the velocity over the particle's lifetime away (or toward) the `velocity_pivot`.

**Note:** Animated velocities will not be affected by damping, use `velocity_limit_curve` instead.


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum radial velocity applied to each particle. Makes particles move away from the `velocity_pivot`, or toward it if negative.

**Note:** Animated velocities will not be affected by damping, use `velocity_limit_curve` instead.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum radial velocity applied to each particle. Makes particles move away from the `velocity_pivot`, or toward it if negative.

**Note:** Animated velocities will not be affected by damping, use `velocity_limit_curve` instead.


----





- |void| **set_rotation_3d_max**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_rotation_3d_max**\ (\ )

The maximum 3D orientation, in degrees. Works only in 3D and if `use_rotation_3d` is enabled.


----





- |void| **set_rotation_3d_min**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_rotation_3d_min**\ (\ )

The minimum 3D orientation, in degrees. Works only in 3D and if `use_rotation_3d` is enabled.


----





- |void| **set_rotation_velocity_3d_curve**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_rotation_velocity_3d_curve**\ (\ )

Rotation velocity curve over lifetime, per-axis. Enable `use_rotation_velocity_3d` to use this.


----





- |void| **set_rotation_velocity_3d_max**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_rotation_velocity_3d_max**\ (\ )

Maximum 3D rotation velocity on the particle's local axis. Enable `use_rotation_velocity_3d` to use this.


----





- |void| **set_rotation_velocity_3d_min**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_rotation_velocity_3d_min**\ (\ )

Minimum 3D rotation velocity on the particle's local axis. Enable `use_rotation_velocity_3d` to use this.


----





- |void| **set_scale_3d_max**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_scale_3d_max**\ (\ )

The maximum value of the random scale vector for each particle.

Works only if `use_scale_3d` is enabled.


----





- |void| **set_scale_3d_min**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_scale_3d_min**\ (\ )

The minimum value of the random scale vector for each particle.

Works only if `use_scale_3d` is enabled.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

Each particle's scale will vary along this [CurveTexture](class_curvetexture.md) over its lifetime. If a [CurveXYZTexture](class_curvexyztexture.md) is supplied instead, the scale will be separated per-axis.


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum initial scale applied to each particle.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum equivalent of `scale_max`.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

Either a [CurveTexture](class_curvetexture.md) or a [CurveXYZTexture](class_curvexyztexture.md) that scales each particle based on its velocity.


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum velocity value reference for `scale_over_velocity_curve`.

\ `scale_over_velocity_curve` will be interpolated between `scale_over_velocity_min` and `scale_over_velocity_max`.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum velocity value reference for `scale_over_velocity_curve`.

\ `scale_over_velocity_curve` will be interpolated between `scale_over_velocity_min` and `scale_over_velocity_max`.


----





- |void| **set_spread**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_spread**\ (\ )

Each particle's initial direction range from `+spread` to `-spread` degrees.


----





- |void| **set_sub_emitter_amount_at_collision**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_sub_emitter_amount_at_collision**\ (\ )

The amount of particles to spawn from the subemitter node when a collision occurs. When combined with `COLLISION_HIDE_ON_CONTACT` on the main particles material, this can be used to achieve effects such as raindrops hitting the ground.

**Note:** This value shouldn't exceed [GPUParticles2D.amount](class_gpuparticles2d.md) or [GPUParticles3D.amount](class_gpuparticles3d.md) defined on the *subemitter node* (not the main node), relative to the subemitter's particle lifetime. If the number of particles is exceeded, no new particles will spawn from the subemitter until enough particles have expired.


----





- |void| **set_sub_emitter_amount_at_end**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_sub_emitter_amount_at_end**\ (\ )

The amount of particles to spawn from the subemitter node when the particle expires.

**Note:** This value shouldn't exceed [GPUParticles2D.amount](class_gpuparticles2d.md) or [GPUParticles3D.amount](class_gpuparticles3d.md) defined on the *subemitter node* (not the main node), relative to the subemitter's particle lifetime. If the number of particles is exceeded, no new particles will spawn from the subemitter until enough particles have expired.


----





- |void| **set_sub_emitter_amount_at_start**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_sub_emitter_amount_at_start**\ (\ )

The amount of particles to spawn from the subemitter node when the particle spawns.

**Note:** This value shouldn't exceed [GPUParticles2D.amount](class_gpuparticles2d.md) or [GPUParticles3D.amount](class_gpuparticles3d.md) defined on the *subemitter node* (not the main node), relative to the subemitter's particle lifetime. If the number of particles is exceeded, no new particles will spawn from the subemitter until enough particles have expired.


----





- |void| **set_sub_emitter_frequency**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_sub_emitter_frequency**\ (\ )

The frequency at which particles should be emitted from the subemitter node. One particle will be spawned every `sub_emitter_frequency` seconds.

**Note:** This value shouldn't exceed [GPUParticles2D.amount](class_gpuparticles2d.md) or [GPUParticles3D.amount](class_gpuparticles3d.md) defined on the *subemitter node* (not the main node), relative to the subemitter's particle lifetime. If the number of particles is exceeded, no new particles will spawn from the subemitter until enough particles have expired.


----





- |void| **set_sub_emitter_keep_velocity**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_sub_emitter_keep_velocity**\ (\ )

If `true`, the subemitter inherits the parent particle's velocity when it spawns.


----





- |void| **set_sub_emitter_mode**\ (\ value\: `SubEmitterMode`\ )
- `SubEmitterMode` **get_sub_emitter_mode**\ (\ )

The particle subemitter mode (see [GPUParticles2D.sub_emitter](class_gpuparticles2d.md) and [GPUParticles3D.sub_emitter](class_gpuparticles3d.md)).


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

Each particle's tangential acceleration will vary along this [CurveTexture](class_curvetexture.md).


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum tangential acceleration applied to each particle. Tangential acceleration is perpendicular to the particle's velocity giving the particles a swirling motion.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum equivalent of `tangential_accel_max`.


----





- |void| **set_turbulence_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_turbulence_enabled**\ (\ )

If `true`, enables turbulence for the particle system. Turbulence can be used to vary particle movement according to its position (based on a 3D noise pattern). In 3D, [GPUParticlesAttractorVectorField3D](class_gpuparticlesattractorvectorfield3d.md) with [NoiseTexture3D](class_noisetexture3d.md) can be used as an alternative to turbulence that works in world space and with multiple particle systems reacting in the same way.

**Note:** Enabling turbulence has a high performance cost on the GPU. Only enable turbulence on a few particle systems at once at most, and consider disabling it when targeting mobile/web platforms.


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum turbulence influence on each particle.

The actual amount of turbulence influence on each particle is calculated as a random value between `turbulence_influence_min` and `turbulence_influence_max` and multiplied by the amount of turbulence influence from `turbulence_influence_over_life`.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum turbulence influence on each particle.

The actual amount of turbulence influence on each particle is calculated as a random value between `turbulence_influence_min` and `turbulence_influence_max` and multiplied by the amount of turbulence influence from `turbulence_influence_over_life`.


----





- |void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_param_texture**\ (\ param\: `Parameter`\ ) |const|

Each particle's amount of turbulence will be influenced along this [CurveTexture](class_curvetexture.md) over its life time.


----





- |void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_max**\ (\ param\: `Parameter`\ ) |const|

Maximum displacement of each particle's spawn position by the turbulence.

The actual amount of displacement will be a factor of the underlying turbulence multiplied by a random value between `turbulence_initial_displacement_min` and `turbulence_initial_displacement_max`.


----





- |void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_min**\ (\ param\: `Parameter`\ ) |const|

Minimum displacement of each particle's spawn position by the turbulence.

The actual amount of displacement will be a factor of the underlying turbulence multiplied by a random value between `turbulence_initial_displacement_min` and `turbulence_initial_displacement_max`.


----





- |void| **set_turbulence_noise_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_turbulence_noise_scale**\ (\ )

This value controls the overall scale/frequency of the turbulence noise pattern.

A small scale will result in smaller features with more detail while a high scale will result in smoother noise with larger features.


----





- |void| **set_turbulence_noise_speed**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_turbulence_noise_speed**\ (\ )

A scrolling velocity for the turbulence field. This sets a directional trend for the pattern to move in over time.

The default value of `Vector3(0, 0, 0)` turns off the scrolling.


----





- |void| **set_turbulence_noise_speed_random**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_turbulence_noise_speed_random**\ (\ )

The in-place rate of change of the turbulence field. This defines how quickly the noise pattern varies over time.

A value of 0.0 will result in a fixed pattern.


----





- |void| **set_turbulence_noise_strength**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_turbulence_noise_strength**\ (\ )

The turbulence noise strength. Increasing this will result in a stronger, more contrasting, flow pattern.


----





- |void| **set_use_rotation_3d**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_rotation_3d**\ (\ )

Enable the usage of `rotation_3d_min` and `rotation_3d_max`.


----





- |void| **set_using_rotation_velocity_3d**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_rotation_velocity_3d**\ (\ )

Enable 3D rotation velocity.


----





- |void| **set_use_scale_3d**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_scale_3d**\ (\ )

Enable the usage of `scale_3d_min` and `scale_3d_max`.


----





- |void| **set_velocity_limit_curve**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_velocity_limit_curve**\ (\ )

A [CurveTexture](class_curvetexture.md) that defines the maximum velocity of a particle during its lifetime.


----





- |void| **set_velocity_pivot**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_velocity_pivot**\ (\ )

A pivot point used to calculate radial and orbital velocity of particles.


----



## Method Descriptions





Returns the minimum and maximum values of the given `param` as a vector.

The `x` component of the returned vector corresponds to minimum and the `y` component corresponds to maximum.


----




Returns the maximum value range for the given parameter.


----




Returns the minimum value range for the given parameter.


----




Returns the [Texture2D](class_texture2d.md) used by the specified parameter.


----




Returns `true` if the specified particle flag is enabled.


----



|void| **set_param**\ (\ param\: `Parameter`, value\: [Vector2](class_vector2.md)\ ) `🔗`

Sets the minimum and maximum values of the given `param`.

The `x` component of the argument vector corresponds to minimum and the `y` component corresponds to maximum.


----



|void| **set_param_max**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ ) `🔗`

Sets the maximum value range for the given parameter.


----



|void| **set_param_min**\ (\ param\: `Parameter`, value\: [float](class_float.md)\ ) `🔗`

Sets the minimum value range for the given parameter.


----



|void| **set_param_texture**\ (\ param\: `Parameter`, texture\: [Texture2D](class_texture2d.md)\ ) `🔗`

Sets the [Texture2D](class_texture2d.md) for the specified `Parameter`.


----



|void| **set_particle_flag**\ (\ particle_flag\: `ParticleFlags`, enable\: [bool](class_bool.md)\ ) `🔗`

Sets the `particle_flag` to `enable`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Material](class_material.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [GPUParticles2D](class_gpuparticles2d.md) · [GPUParticles3D](class_gpuparticles3d.md) · [CurveTexture](class_curvetexture.md) · [Texture2D](class_texture2d.md) · [float](class_float.md) · [bool](class_bool.md) · [Color](class_color.md) · [Vector3](class_vector3.md) · [int](class_int.md) · [Vector2](class_vector2.md) · [GPUParticlesCollision3D](class_gpuparticlescollision3d.md) · [RigidBody3D](class_rigidbody3d.md) · [BaseMaterial3D](class_basematerial3d.md) · [ShaderMaterial](class_shadermaterial.md) · [CanvasItemMaterial](class_canvasitemmaterial.md) · [PhysicsBody3D](class_physicsbody3d.md) · [PhysicsBody2D](class_physicsbody2d.md) · [CurveXYZTexture](class_curvexyztexture.md) · [GPUParticlesAttractorVectorField3D](class_gpuparticlesattractorvectorfield3d.md) · [NoiseTexture3D](class_noisetexture3d.md)
