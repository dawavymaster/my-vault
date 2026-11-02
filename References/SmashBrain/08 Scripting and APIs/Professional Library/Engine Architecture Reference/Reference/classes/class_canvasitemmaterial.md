---
title: "Godot 4.7 - CanvasItemMaterial"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_canvasitemmaterial.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_canvasitemmaterial.rst) · [Unmodified local source](../../Source%20Files/classes/class_canvasitemmaterial.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CanvasItemMaterial


**Inherits:** [Material](class_material.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A material for [CanvasItem](class_canvasitem.md)\ s.



## Description


**CanvasItemMaterial**\ s provide a means of modifying the textures associated with a CanvasItem. They specialize in describing blend and lighting behaviors for textures. Use a [ShaderMaterial](class_shadermaterial.md) to more fully customize a material's interactions with a [CanvasItem](class_canvasitem.md).



## Properties




```text
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+-----------+
| :ref:`BlendMode<enum_CanvasItemMaterial_BlendMode>` | :ref:`blend_mode<class_CanvasItemMaterial_property_blend_mode>`                           | ``0``     |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+-----------+
| :ref:`LightMode<enum_CanvasItemMaterial_LightMode>` | :ref:`light_mode<class_CanvasItemMaterial_property_light_mode>`                           | ``0``     |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                               | :ref:`particles_anim_h_frames<class_CanvasItemMaterial_property_particles_anim_h_frames>` |           |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                             | :ref:`particles_anim_loop<class_CanvasItemMaterial_property_particles_anim_loop>`         |           |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                               | :ref:`particles_anim_v_frames<class_CanvasItemMaterial_property_particles_anim_v_frames>` |           |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                             | :ref:`particles_animation<class_CanvasItemMaterial_property_particles_animation>`         | ``false`` |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------+-----------+
```



----



## Enumerations




enum **BlendMode**: `🔗`




Mix blending mode. Colors are assumed to be independent of the alpha (opacity) value.




Additive blending mode.




Subtractive blending mode.




Multiplicative blending mode.




Mix blending mode. Colors are assumed to be premultiplied by the alpha (opacity) value.


----



enum **LightMode**: `🔗`




Render the material using both light and non-light sensitive material properties.




Render the material as if there were no light.




Render the material as if there were only light.


----



## Property Descriptions






- |void| **set_blend_mode**\ (\ value\: `BlendMode`\ )
- `BlendMode` **get_blend_mode**\ (\ )

The manner in which a material's rendering is applied to underlying textures.


----





- |void| **set_light_mode**\ (\ value\: `LightMode`\ )
- `LightMode` **get_light_mode**\ (\ )

The manner in which material reacts to lighting.


----





- |void| **set_particles_anim_h_frames**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_particles_anim_h_frames**\ (\ )

The number of columns in the spritesheet assigned as [Texture2D](class_texture2d.md) for a [GPUParticles2D](class_gpuparticles2d.md) or [CPUParticles2D](class_cpuparticles2d.md).

**Note:** This property is only used and visible in the editor if `particles_animation` is `true`.


----





- |void| **set_particles_anim_loop**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_particles_anim_loop**\ (\ )

If `true`, the particles animation will loop.

**Note:** This property is only used and visible in the editor if `particles_animation` is `true`.


----





- |void| **set_particles_anim_v_frames**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_particles_anim_v_frames**\ (\ )

The number of rows in the spritesheet assigned as [Texture2D](class_texture2d.md) for a [GPUParticles2D](class_gpuparticles2d.md) or [CPUParticles2D](class_cpuparticles2d.md).

**Note:** This property is only used and visible in the editor if `particles_animation` is `true`.


----





- |void| **set_particles_animation**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_particles_animation**\ (\ )

If `true`, enable spritesheet-based animation features when assigned to [GPUParticles2D](class_gpuparticles2d.md) and [CPUParticles2D](class_cpuparticles2d.md) nodes. The [ParticleProcessMaterial.anim_speed_max](class_particleprocessmaterial.md) or [CPUParticles2D.anim_speed_max](class_cpuparticles2d.md) should also be set to a positive value for the animation to play.

This property (and other `particles_anim_*` properties that depend on it) has no effect on other types of nodes.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Material](class_material.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [CanvasItem](class_canvasitem.md) · [ShaderMaterial](class_shadermaterial.md) · [int](class_int.md) · [bool](class_bool.md) · [Texture2D](class_texture2d.md) · [GPUParticles2D](class_gpuparticles2d.md) · [CPUParticles2D](class_cpuparticles2d.md) · [ParticleProcessMaterial](class_particleprocessmaterial.md)
