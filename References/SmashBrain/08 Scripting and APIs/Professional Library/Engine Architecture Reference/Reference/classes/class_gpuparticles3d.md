---
title: "Godot 4.7 - GPUParticles3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gpuparticles3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gpuparticles3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_gpuparticles3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GPUParticles3D


**Inherits:** [GeometryInstance3D](class_geometryinstance3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A 3D particle emitter.



## Description


3D particle node used to create a variety of particle systems and effects. **GPUParticles3D** features an emitter that generates some number of particles at a given rate.

Use `process_material` to add a [ParticleProcessMaterial](class_particleprocessmaterial.md) to configure particle appearance and behavior. Alternatively, you can add a [ShaderMaterial](class_shadermaterial.md) which will be applied to all particles.



## Tutorials


- [Particle systems (3D)](https://docs.godotengine.org/en/4.7/tutorials/3d/particles/index.html)

- [Controlling thousands of fish with Particles](../tutorials/performance/vertex_animation/controlling_thousands_of_fish.md)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`int<class_int>`                                                                          | :ref:`amount<class_GPUParticles3D_property_amount>`                                                 | ``8``                         |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`float<class_float>`                                                                      | :ref:`amount_ratio<class_GPUParticles3D_property_amount_ratio>`                                     | ``1.0``                       |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`float<class_float>`                                                                      | :ref:`collision_base_size<class_GPUParticles3D_property_collision_base_size>`                       | ``0.01``                      |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`DrawOrder<enum_GPUParticles3D_DrawOrder>`                                                | :ref:`draw_order<class_GPUParticles3D_property_draw_order>`                                         | ``0``                         |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`Mesh<class_Mesh>`                                                                        | :ref:`draw_pass_1<class_GPUParticles3D_property_draw_pass_1>`                                       |                               |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`Mesh<class_Mesh>`                                                                        | :ref:`draw_pass_2<class_GPUParticles3D_property_draw_pass_2>`                                       |                               |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`Mesh<class_Mesh>`                                                                        | :ref:`draw_pass_3<class_GPUParticles3D_property_draw_pass_3>`                                       |                               |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`Mesh<class_Mesh>`                                                                        | :ref:`draw_pass_4<class_GPUParticles3D_property_draw_pass_4>`                                       |                               |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`int<class_int>`                                                                          | :ref:`draw_passes<class_GPUParticles3D_property_draw_passes>`                                       | ``1``                         |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`Skin<class_Skin>`                                                                        | :ref:`draw_skin<class_GPUParticles3D_property_draw_skin>`                                           |                               |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`bool<class_bool>`                                                                        | :ref:`emitting<class_GPUParticles3D_property_emitting>`                                             | ``true``                      |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`float<class_float>`                                                                      | :ref:`explosiveness<class_GPUParticles3D_property_explosiveness>`                                   | ``0.0``                       |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`int<class_int>`                                                                          | :ref:`fixed_fps<class_GPUParticles3D_property_fixed_fps>`                                           | ``30``                        |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`bool<class_bool>`                                                                        | :ref:`fract_delta<class_GPUParticles3D_property_fract_delta>`                                       | ``true``                      |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`float<class_float>`                                                                      | :ref:`interp_to_end<class_GPUParticles3D_property_interp_to_end>`                                   | ``0.0``                       |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`bool<class_bool>`                                                                        | :ref:`interpolate<class_GPUParticles3D_property_interpolate>`                                       | ``true``                      |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`float<class_float>`                                                                      | :ref:`lifetime<class_GPUParticles3D_property_lifetime>`                                             | ``1.0``                       |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`bool<class_bool>`                                                                        | :ref:`local_coords<class_GPUParticles3D_property_local_coords>`                                     | ``false``                     |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`bool<class_bool>`                                                                        | :ref:`one_shot<class_GPUParticles3D_property_one_shot>`                                             | ``false``                     |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`float<class_float>`                                                                      | :ref:`preprocess<class_GPUParticles3D_property_preprocess>`                                         | ``0.0``                       |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`Material<class_Material>`                                                                | :ref:`process_material<class_GPUParticles3D_property_process_material>`                             |                               |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`float<class_float>`                                                                      | :ref:`randomness<class_GPUParticles3D_property_randomness>`                                         | ``0.0``                       |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`int<class_int>`                                                                          | :ref:`seed<class_GPUParticles3D_property_seed>`                                                     | ``0``                         |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`float<class_float>`                                                                      | :ref:`speed_scale<class_GPUParticles3D_property_speed_scale>`                                       | ``1.0``                       |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`NodePath<class_NodePath>`                                                                | :ref:`sub_emitter<class_GPUParticles3D_property_sub_emitter>`                                       | ``NodePath("")``              |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`bool<class_bool>`                                                                        | :ref:`trail_enabled<class_GPUParticles3D_property_trail_enabled>`                                   | ``false``                     |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`float<class_float>`                                                                      | :ref:`trail_lifetime<class_GPUParticles3D_property_trail_lifetime>`                                 | ``0.3``                       |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`TransformAlign<enum_GPUParticles3D_TransformAlign>`                                      | :ref:`transform_align<class_GPUParticles3D_property_transform_align>`                               | ``0``                         |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`ParticlesTransformAlignAxis<enum_RenderingServer_ParticlesTransformAlignAxis>`           | :ref:`transform_align_axis<class_GPUParticles3D_property_transform_align_axis>`                     |                               |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`ParticlesTransformAlignCustomSrc<enum_RenderingServer_ParticlesTransformAlignCustomSrc>` | :ref:`transform_align_channel_filter<class_GPUParticles3D_property_transform_align_channel_filter>` |                               |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`bool<class_bool>`                                                                        | :ref:`use_fixed_seed<class_GPUParticles3D_property_use_fixed_seed>`                                 | ``false``                     |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
| :ref:`AABB<class_AABB>`                                                                        | :ref:`visibility_aabb<class_GPUParticles3D_property_visibility_aabb>`                               | ``AABB(-4, -4, -4, 8, 8, 8)`` |
+------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-------------------------------+
```




## Methods




```text
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AABB<class_AABB>` | :ref:`capture_aabb<class_GPUParticles3D_method_capture_aabb>`\ (\ ) |const|                                                                                                                                                                                          |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`convert_from_particles<class_GPUParticles3D_method_convert_from_particles>`\ (\ particles\: :ref:`Node<class_Node>`\ )                                                                                                                                         |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`emit_particle<class_GPUParticles3D_method_emit_particle>`\ (\ xform\: :ref:`Transform3D<class_Transform3D>`, velocity\: :ref:`Vector3<class_Vector3>`, color\: :ref:`Color<class_Color>`, custom\: :ref:`Color<class_Color>`, flags\: :ref:`int<class_int>`\ ) |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Mesh<class_Mesh>` | :ref:`get_draw_pass_mesh<class_GPUParticles3D_method_get_draw_pass_mesh>`\ (\ pass\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`request_particles_process<class_GPUParticles3D_method_request_particles_process>`\ (\ process_time\: :ref:`float<class_float>`, process_time_residual\: :ref:`float<class_float>` = 0.0\ )                                                                     |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`restart<class_GPUParticles3D_method_restart>`\ (\ keep_seed\: :ref:`bool<class_bool>` = false\ )                                                                                                                                                               |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_draw_pass_mesh<class_GPUParticles3D_method_set_draw_pass_mesh>`\ (\ pass\: :ref:`int<class_int>`, mesh\: :ref:`Mesh<class_Mesh>`\ )                                                                                                                        |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**finished**\ (\ ) `🔗`

Emitted when all active particles have finished processing. To immediately restart the emission cycle, call `restart()`.

This signal is never emitted when `one_shot` is disabled, as particles will be emitted and processed continuously.

**Note:** For `one_shot` emitters, due to the particles being computed on the GPU, there may be a short period after receiving the signal during which setting `emitting` to `true` will not restart the emission cycle. This delay is avoided by instead calling `restart()`.


----



## Enumerations




enum **DrawOrder**: `🔗`




Particles are drawn in the order emitted.




Particles are drawn in order of remaining lifetime. In other words, the particle with the highest lifetime is drawn at the front.




Particles are drawn in reverse order of remaining lifetime. In other words, the particle with the lowest lifetime is drawn at the front.




Particles are drawn in order of depth.


----



enum **EmitFlags**: `🔗`




Particle starts at the specified position.




Particle starts with specified rotation and scale.




Particle starts with the specified velocity vector, which defines the emission direction and speed.




Particle starts with specified color.




Particle starts with specified `CUSTOM` data.


----



enum **TransformAlign**: `🔗`




Do not align particle transforms relative to the camera or velocity.




Align each particle's Z axis to face the camera.




Align each particle's Y axis to the velocity vector.




Align each particle's Z axis to face the camera and Y axis to the velocity vector.




Align each particle's Z axis to face the camera, while preserving a given axis (X or Y).


----



## Constants




**MAX_DRAW_PASSES** = `4` `🔗`

Maximum number of draw passes supported.


----



## Property Descriptions






- |void| **set_amount**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_amount**\ (\ )

The number of particles to emit in one emission cycle. The effective emission rate is `(amount * amount_ratio) / lifetime` particles per second. Higher values will increase GPU requirements, even if not all particles are visible at a given time or if `amount_ratio` is decreased.

**Note:** Changing this value will cause the particle system to restart. To avoid this, change `amount_ratio` instead.


----





- |void| **set_amount_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_amount_ratio**\ (\ )

The ratio of particles that should actually be emitted. If set to a value lower than `1.0`, this will set the amount of emitted particles throughout the lifetime to `amount * amount_ratio`. Unlike changing `amount`, changing `amount_ratio` while emitting does not affect already-emitted particles and doesn't cause the particle system to restart. `amount_ratio` can be used to create effects that make the number of emitted particles vary over time.

**Note:** Reducing the `amount_ratio` has no performance benefit, since resources need to be allocated and processed for the total `amount` of particles regardless of the `amount_ratio`. If you don't intend to change the number of particles emitted while the particles are emitting, make sure `amount_ratio` is set to `1` and change `amount` to your liking instead.


----





- |void| **set_collision_base_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_collision_base_size**\ (\ )

The base diameter for particle collision in meters. If particles appear to sink into the ground when colliding, increase this value. If particles appear to float when colliding, decrease this value. Only effective if [ParticleProcessMaterial.collision_mode](class_particleprocessmaterial.md) is [ParticleProcessMaterial.COLLISION_RIGID](class_particleprocessmaterial.md) or [ParticleProcessMaterial.COLLISION_HIDE_ON_CONTACT](class_particleprocessmaterial.md).

**Note:** Particles always have a spherical collision shape.


----





- |void| **set_draw_order**\ (\ value\: `DrawOrder`\ )
- `DrawOrder` **get_draw_order**\ (\ )

Particle draw order.

**Note:** `DRAW_ORDER_INDEX` is the only option that supports motion vectors for effects like TAA. It is suggested to use this draw order if the particles are opaque to fix ghosting artifacts.


----





- |void| **set_draw_pass_mesh**\ (\ pass\: [int](class_int.md), mesh\: [Mesh](class_mesh.md)\ )
- [Mesh](class_mesh.md) **get_draw_pass_mesh**\ (\ pass\: [int](class_int.md)\ ) |const|



----





- |void| **set_draw_pass_mesh**\ (\ pass\: [int](class_int.md), mesh\: [Mesh](class_mesh.md)\ )
- [Mesh](class_mesh.md) **get_draw_pass_mesh**\ (\ pass\: [int](class_int.md)\ ) |const|



----





- |void| **set_draw_pass_mesh**\ (\ pass\: [int](class_int.md), mesh\: [Mesh](class_mesh.md)\ )
- [Mesh](class_mesh.md) **get_draw_pass_mesh**\ (\ pass\: [int](class_int.md)\ ) |const|



----





- |void| **set_draw_pass_mesh**\ (\ pass\: [int](class_int.md), mesh\: [Mesh](class_mesh.md)\ )
- [Mesh](class_mesh.md) **get_draw_pass_mesh**\ (\ pass\: [int](class_int.md)\ ) |const|



----





- |void| **set_draw_passes**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_draw_passes**\ (\ )

The number of draw passes when rendering particles.


----





- |void| **set_skin**\ (\ value\: [Skin](class_skin.md)\ )
- [Skin](class_skin.md) **get_skin**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_emitting**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_emitting**\ (\ )

If `true`, particles are being emitted. `emitting` can be used to start and stop particles from emitting. However, if `one_shot` is `true` setting `emitting` to `true` will not restart the emission cycle unless all active particles have finished processing. Use the `finished` signal to be notified once all active particles finish processing.

**Note:** For `one_shot` emitters, due to the particles being computed on the GPU, there may be a short period after receiving the `finished` signal during which setting this to `true` will not restart the emission cycle.

**Tip:** If your `one_shot` emitter needs to immediately restart emitting particles once `finished` signal is received, consider calling `restart()` instead of setting `emitting`.


----





- |void| **set_explosiveness_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_explosiveness_ratio**\ (\ )

Time ratio between each emission. If `0`, particles are emitted continuously. If `1`, all particles are emitted simultaneously.


----





- |void| **set_fixed_fps**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_fixed_fps**\ (\ )

The particle system's frame rate is fixed to a value. For example, changing the value to 2 will make the particles render at 2 frames per second. Note this does not slow down the simulation of the particle system itself.


----





- |void| **set_fractional_delta**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_fractional_delta**\ (\ )

If `true`, results in fractional delta calculation which has a smoother particles display effect.


----





- |void| **set_interp_to_end**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_interp_to_end**\ (\ )

Causes all the particles in this node to interpolate towards the end of their lifetime.

**Note:** This only works when used with a [ParticleProcessMaterial](class_particleprocessmaterial.md). It needs to be manually implemented for custom process shaders.


----





- |void| **set_interpolate**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_interpolate**\ (\ )

Enables particle interpolation, which makes the particle movement smoother when their `fixed_fps` is lower than the screen refresh rate.


----





- |void| **set_lifetime**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_lifetime**\ (\ )

The amount of time each particle will exist (in seconds). The effective emission rate is `(amount * amount_ratio) / lifetime` particles per second.


----





- |void| **set_use_local_coordinates**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_local_coordinates**\ (\ )

If `true`, particles use the parent node's coordinate space (known as local coordinates). This will cause particles to move and rotate along the **GPUParticles3D** node (and its parents) when it is moved or rotated. If `false`, particles use global coordinates; they will not move or rotate along the **GPUParticles3D** node (and its parents) when it is moved or rotated.


----





- |void| **set_one_shot**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_one_shot**\ (\ )

If `true`, only the number of particles equal to `amount` will be emitted.


----





- |void| **set_pre_process_time**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_pre_process_time**\ (\ )

Amount of time to preprocess the particles before animation starts. Lets you start the animation some time after particles have started emitting.

**Note:** This can be very expensive if set to a high number as it requires running the particle shader a number of times equal to the `fixed_fps` (or 30, if `fixed_fps` is 0) for every second. In extreme cases it can even lead to a GPU crash due to the volume of work done in a single frame.


----





- |void| **set_process_material**\ (\ value\: [Material](class_material.md)\ )
- [Material](class_material.md) **get_process_material**\ (\ )



----





- |void| **set_randomness_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_randomness_ratio**\ (\ )

Emission randomness ratio.


----





- |void| **set_seed**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_seed**\ (\ )

Sets the random seed used by the particle system. Only effective if `use_fixed_seed` is `true`.


----





- |void| **set_speed_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_speed_scale**\ (\ )

Speed scaling ratio. A value of `0` can be used to pause the particles.


----





- |void| **set_sub_emitter**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_sub_emitter**\ (\ )

Path to another **GPUParticles3D** node that will be used as a subemitter (see [ParticleProcessMaterial.sub_emitter_mode](class_particleprocessmaterial.md)). Subemitters can be used to achieve effects such as fireworks, sparks on collision, bubbles popping into water drops, and more.

**Note:** When `sub_emitter` is set, the target **GPUParticles3D** node will no longer emit particles on its own.


----





- |void| **set_trail_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_trail_enabled**\ (\ )

If `true`, enables particle trails using a mesh skinning system. Designed to work with [RibbonTrailMesh](class_ribbontrailmesh.md) and [TubeTrailMesh](class_tubetrailmesh.md).

**Note:** [BaseMaterial3D.use_particle_trails](class_basematerial3d.md) must also be enabled on the particle mesh's material. Otherwise, setting `trail_enabled` to `true` will have no effect.

**Note:** Unlike [GPUParticles2D](class_gpuparticles2d.md), the number of trail sections and subdivisions is set in the [RibbonTrailMesh](class_ribbontrailmesh.md) or the [TubeTrailMesh](class_tubetrailmesh.md)'s properties.


----





- |void| **set_trail_lifetime**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_trail_lifetime**\ (\ )

The amount of time the particle's trail should represent (in seconds). Only effective if `trail_enabled` is `true`.


----





- |void| **set_transform_align**\ (\ value\: `TransformAlign`\ )
- `TransformAlign` **get_transform_align**\ (\ )

The alignment of particles. Use this for billboarding and aligning to velocity.


----





- |void| **set_transform_align_axis**\ (\ value\: [ParticlesTransformAlignAxis](class_renderingserver.md)\ )
- [ParticlesTransformAlignAxis](class_renderingserver.md) **get_transform_align_axis**\ (\ )

When using transform align local billboard, which axis to use for the billboarding. Supports only X or Y.


----





- |void| **set_transform_align_channel_filter**\ (\ value\: [ParticlesTransformAlignCustomSrc](class_renderingserver.md)\ )
- [ParticlesTransformAlignCustomSrc](class_renderingserver.md) **get_transform_align_channel_filter**\ (\ )

In the case of billboarded particles, which custom channel to read from to calculate their angle.


----





- |void| **set_use_fixed_seed**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_fixed_seed**\ (\ )

If `true`, particles will use the same seed for every simulation using the seed defined in `seed`. This is useful for situations where the visual outcome should be consistent across replays, for example when using Movie Maker mode.


----





- |void| **set_visibility_aabb**\ (\ value\: [AABB](class_aabb.md)\ )
- [AABB](class_aabb.md) **get_visibility_aabb**\ (\ )

The [AABB](class_aabb.md) that determines the node's region which needs to be visible on screen for the particle system to be active. [GeometryInstance3D.extra_cull_margin](class_geometryinstance3d.md) is added on each of the AABB's axes. Particle collisions and attraction will only occur within this area.

Grow the box if particles suddenly appear/disappear when the node enters/exits the screen. The [AABB](class_aabb.md) can be grown via code or with the **Particles → Generate AABB** editor tool.

**Note:** `visibility_aabb` is overridden by [GeometryInstance3D.custom_aabb](class_geometryinstance3d.md) if that property is set to a non-default value.


----



## Method Descriptions





Returns the axis-aligned bounding box that contains all the particles that are active in the current frame.


----



|void| **convert_from_particles**\ (\ particles\: [Node](class_node.md)\ ) `🔗`

Sets this node's properties to match a given [CPUParticles3D](class_cpuparticles3d.md) node.


----



|void| **emit_particle**\ (\ xform\: [Transform3D](class_transform3d.md), velocity\: [Vector3](class_vector3.md), color\: [Color](class_color.md), custom\: [Color](class_color.md), flags\: [int](class_int.md)\ ) `🔗`

Emits a single particle. Whether `xform`, `velocity`, `color` and `custom` are applied depends on the value of `flags`. See `EmitFlags`.

The default ParticleProcessMaterial will overwrite `color` and use the contents of `custom` as `(rotation, age, animation, lifetime)`.

**Note:** `emit_particle()` is only supported on the Forward+ and Mobile rendering methods, not Compatibility.


----




Returns the [Mesh](class_mesh.md) that is drawn at index `pass`.


----



|void| **request_particles_process**\ (\ process_time\: [float](class_float.md), process_time_residual\: [float](class_float.md) = 0.0\ ) `🔗`

Requests the particles to process for extra process time during a single frame.

\ `process_time` defines the time that the particles will process while emitting is on. `process_time_residual` defines the time that particles will process with emitting turned off for the simulation. When combined with `speed_scale` set to `0.0`, this is useful to be able to seek a particle system timeline.


----



|void| **restart**\ (\ keep_seed\: [bool](class_bool.md) = false\ ) `🔗`

Restarts the particle emission cycle, clearing existing particles. To avoid particles vanishing from the viewport, wait for the `finished` signal before calling.

**Note:** The `finished` signal is only emitted by `one_shot` emitters.

If `keep_seed` is `true`, the current random seed will be preserved. Useful for seeking and playback.


----



|void| **set_draw_pass_mesh**\ (\ pass\: [int](class_int.md), mesh\: [Mesh](class_mesh.md)\ ) `🔗`

Sets the [Mesh](class_mesh.md) that is drawn at index `pass`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [ParticleProcessMaterial](class_particleprocessmaterial.md) · [ShaderMaterial](class_shadermaterial.md) · [int](class_int.md) · [float](class_float.md) · [Mesh](class_mesh.md) · [Skin](class_skin.md) · [bool](class_bool.md) · [Material](class_material.md) · [NodePath](class_nodepath.md) · [RenderingServer](class_renderingserver.md) · [AABB](class_aabb.md) · [Transform3D](class_transform3d.md) · [Vector3](class_vector3.md) · [Color](class_color.md) · [RibbonTrailMesh](class_ribbontrailmesh.md) · [TubeTrailMesh](class_tubetrailmesh.md) · [BaseMaterial3D](class_basematerial3d.md) · [GPUParticles2D](class_gpuparticles2d.md) · [CPUParticles3D](class_cpuparticles3d.md)
