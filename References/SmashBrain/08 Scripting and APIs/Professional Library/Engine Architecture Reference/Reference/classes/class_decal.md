---
title: "Godot 4.7 - Decal"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_decal.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_decal.rst) · [Unmodified local source](../../Source%20Files/classes/class_decal.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Decal


**Inherits:** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Node that projects a texture onto a [MeshInstance3D](class_meshinstance3d.md).



## Description


**Decal**\ s are used to project a texture onto a [Mesh](class_mesh.md) in the scene. Use Decals to add detail to a scene without affecting the underlying [Mesh](class_mesh.md). They are often used to add weathering to building, add dirt or mud to the ground, or add variety to props. Decals can be moved at any time, making them suitable for things like blob shadows or laser sight dots.

They are made of an [AABB](class_aabb.md) and a group of [Texture2D](class_texture2d.md)\ s specifying [Color](class_color.md), normal, ORM (ambient occlusion, roughness, metallic), and emission. Decals are projected within their [AABB](class_aabb.md) so altering the orientation of the Decal affects the direction in which they are projected. By default, Decals are projected down (i.e. from positive Y to negative Y).

The [Texture2D](class_texture2d.md)\ s associated with the Decal are automatically stored in a texture atlas which is used for drawing the decals so all decals can be drawn at once. Godot uses clustered decals, meaning they are stored in cluster data and drawn when the mesh is drawn, they are not drawn as a post-processing effect after.

**Note:** Decals cannot affect an underlying material's transparency, regardless of its transparency mode (alpha blend, alpha scissor, alpha hash, opaque pre-pass). This means translucent or transparent areas of a material will remain translucent or transparent even if an opaque decal is applied on them.

**Note:** Decals are only supported in the Forward+ and Mobile rendering methods, not Compatibility. When using the Mobile rendering method, only 8 decals can be displayed on each mesh resource. Attempting to display more than 8 decals on a single mesh resource will result in decals flickering in and out as the camera moves.

**Note:** When using the Mobile rendering method, decals will only correctly affect meshes whose visibility AABB intersects with the decal's AABB. If using a shader to deform the mesh in a way that makes it go outside its AABB, [GeometryInstance3D.extra_cull_margin](class_geometryinstance3d.md) must be increased on the mesh. Otherwise, the decal may not be visible on the mesh.



## Properties




```text
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`         | :ref:`albedo_mix<class_Decal_property_albedo_mix>`                       | ``1.0``               |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`             | :ref:`cull_mask<class_Decal_property_cull_mask>`                         | ``1048575``           |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`         | :ref:`distance_fade_begin<class_Decal_property_distance_fade_begin>`     | ``40.0``              |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`           | :ref:`distance_fade_enabled<class_Decal_property_distance_fade_enabled>` | ``false``             |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`         | :ref:`distance_fade_length<class_Decal_property_distance_fade_length>`   | ``10.0``              |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`         | :ref:`emission_energy<class_Decal_property_emission_energy>`             | ``1.0``               |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`         | :ref:`lower_fade<class_Decal_property_lower_fade>`                       | ``0.3``               |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`         | :ref:`modulate<class_Decal_property_modulate>`                           | ``Color(1, 1, 1, 1)`` |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`         | :ref:`normal_fade<class_Decal_property_normal_fade>`                     | ``0.0``               |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`Vector3<class_Vector3>`     | :ref:`size<class_Decal_property_size>`                                   | ``Vector3(2, 2, 2)``  |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`texture_albedo<class_Decal_property_texture_albedo>`               |                       |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`texture_emission<class_Decal_property_texture_emission>`           |                       |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`texture_normal<class_Decal_property_texture_normal>`               |                       |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`texture_orm<class_Decal_property_texture_orm>`                     |                       |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`         | :ref:`upper_fade<class_Decal_property_upper_fade>`                       | ``0.3``               |
+-----------------------------------+--------------------------------------------------------------------------+-----------------------+
```




## Methods




```text
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`get_texture<class_Decal_method_get_texture>`\ (\ type\: :ref:`DecalTexture<enum_Decal_DecalTexture>`\ ) |const|                                      |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_texture<class_Decal_method_set_texture>`\ (\ type\: :ref:`DecalTexture<enum_Decal_DecalTexture>`, texture\: :ref:`Texture2D<class_Texture2D>`\ ) |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **DecalTexture**: `🔗`




















Max size of `DecalTexture` enum.


----



## Property Descriptions






- |void| **set_albedo_mix**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_albedo_mix**\ (\ )

Blends the albedo [Color](class_color.md) of the decal with albedo [Color](class_color.md) of the underlying mesh. This can be set to `0.0` to create a decal that only affects normal or ORM. In this case, an albedo texture is still required as its alpha channel will determine where the normal and ORM will be overridden. See also `modulate`.


----





- |void| **set_cull_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_cull_mask**\ (\ )

Specifies which [VisualInstance3D.layers](class_visualinstance3d.md) this decal will project on. By default, Decals affect all layers. This is used so you can specify which types of objects receive the Decal and which do not. This is especially useful so you can ensure that dynamic objects don't accidentally receive a Decal intended for the terrain under them.


----





- |void| **set_distance_fade_begin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_distance_fade_begin**\ (\ )

The distance from the camera at which the Decal begins to fade away (in 3D units).


----





- |void| **set_enable_distance_fade**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_distance_fade_enabled**\ (\ )

If `true`, decals will smoothly fade away when far from the active [Camera3D](class_camera3d.md) starting at `distance_fade_begin`. The Decal will fade out over `distance_fade_begin` + `distance_fade_length`, after which it will be culled and not sent to the shader at all. Use this to reduce the number of active Decals in a scene and thus improve performance.


----





- |void| **set_distance_fade_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_distance_fade_length**\ (\ )

The distance over which the Decal fades (in 3D units). The Decal becomes slowly more transparent over this distance and is completely invisible at the end. Higher values result in a smoother fade-out transition, which is more suited when the camera moves fast.


----





- |void| **set_emission_energy**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_emission_energy**\ (\ )

Energy multiplier for the emission texture. This will make the decal emit light at a higher or lower intensity, independently of the albedo color. See also `modulate`.


----





- |void| **set_lower_fade**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_lower_fade**\ (\ )

Sets the curve over which the decal will fade as the surface gets further from the center of the [AABB](class_aabb.md). Only positive values are valid (negative values will be clamped to `0.0`). See also `upper_fade`.


----





- |void| **set_modulate**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_modulate**\ (\ )

Changes the [Color](class_color.md) of the Decal by multiplying the albedo and emission colors with this value. The alpha component is only taken into account when multiplying the albedo color, not the emission color. See also `emission_energy` and `albedo_mix` to change the emission and albedo intensity independently of each other.


----





- |void| **set_normal_fade**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_normal_fade**\ (\ )

Fades the Decal if the angle between the Decal's [AABB](class_aabb.md) and the target surface becomes too large. A value of `0` projects the Decal regardless of angle, a value of `1` limits the Decal to surfaces that are nearly perpendicular.

**Note:** Setting `normal_fade` to a value greater than `0.0` has a small performance cost due to the added normal angle computations.


----





- |void| **set_size**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_size**\ (\ )

Sets the size of the [AABB](class_aabb.md) used by the decal. All dimensions must be set to a value greater than zero (they will be clamped to `0.001` if this is not the case). The AABB goes from `-size/2` to `size/2`.

**Note:** To improve culling efficiency of "hard surface" decals, set their `upper_fade` and `lower_fade` to `0.0` and set the Y component of the `size` as low as possible. This will reduce the decals' AABB size without affecting their appearance.


----





- |void| **set_texture**\ (\ type\: `DecalTexture`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture**\ (\ type\: `DecalTexture`\ ) |const|


**Note:** Unlike [BaseMaterial3D](class_basematerial3d.md) whose filter mode can be adjusted on a per-material basis, the filter mode for **Decal** textures is set globally with [ProjectSettings.rendering/textures/decals/filter](class_projectsettings.md).


----





- |void| **set_texture**\ (\ type\: `DecalTexture`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture**\ (\ type\: `DecalTexture`\ ) |const|


**Note:** Unlike [BaseMaterial3D](class_basematerial3d.md) whose filter mode can be adjusted on a per-material basis, the filter mode for **Decal** textures is set globally with [ProjectSettings.rendering/textures/decals/filter](class_projectsettings.md).


----





- |void| **set_texture**\ (\ type\: `DecalTexture`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture**\ (\ type\: `DecalTexture`\ ) |const|


**Note:** Unlike [BaseMaterial3D](class_basematerial3d.md) whose filter mode can be adjusted on a per-material basis, the filter mode for **Decal** textures is set globally with [ProjectSettings.rendering/textures/decals/filter](class_projectsettings.md).

**Note:** Setting this texture alone will not result in a visible decal, as `texture_albedo` must also be set. To create a normal-only decal, load an albedo texture into `texture_albedo` and set `albedo_mix` to `0.0`. The albedo texture's alpha channel will be used to determine where the underlying surface's normal map should be overridden (and its intensity).


----





- |void| **set_texture**\ (\ type\: `DecalTexture`, texture\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture**\ (\ type\: `DecalTexture`\ ) |const|


**Note:** Unlike [BaseMaterial3D](class_basematerial3d.md) whose filter mode can be adjusted on a per-material basis, the filter mode for **Decal** textures is set globally with [ProjectSettings.rendering/textures/decals/filter](class_projectsettings.md).

**Note:** Setting this texture alone will not result in a visible decal, as `texture_albedo` must also be set. To create an ORM-only decal, load an albedo texture into `texture_albedo` and set `albedo_mix` to `0.0`. The albedo texture's alpha channel will be used to determine where the underlying surface's ORM map should be overridden (and its intensity).

**Note:** Due to technical limitations, modifying the underlying surface's roughness using `texture_orm` does *not* affect screen-space reflections ([Environment.ssr_enabled](class_environment.md)), reflections from [VoxelGI](class_voxelgi.md), and reflections from SDFGI ([Environment.sdfgi_enabled](class_environment.md)). Only reflections from [ReflectionProbe](class_reflectionprobe.md)\ s are affected.


----





- |void| **set_upper_fade**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_upper_fade**\ (\ )

Sets the curve over which the decal will fade as the surface gets further from the center of the [AABB](class_aabb.md). Only positive values are valid (negative values will be clamped to `0.0`). See also `lower_fade`.


----



## Method Descriptions





Returns the [Texture2D](class_texture2d.md) associated with the specified `DecalTexture`. This is a convenience method, in most cases you should access the texture directly.

For example, instead of `albedo_tex = $Decal.get_texture(Decal.TEXTURE_ALBEDO)`, use `albedo_tex = $Decal.texture_albedo`.

One case where this is better than accessing the texture directly is when you want to copy one Decal's textures to another. For example:




```gdscript
for i in Decal.TEXTURE_MAX:
    $NewDecal.set_texture(i, $OldDecal.get_texture(i))
```


```csharp
for (int i = 0; i < (int)Decal.DecalTexture.Max; i++)
{
    GetNode<Decal>("NewDecal").SetTexture(i, GetNode<Decal>("OldDecal").GetTexture(i));
}
```


----



|void| **set_texture**\ (\ type\: `DecalTexture`, texture\: [Texture2D](class_texture2d.md)\ ) `🔗`

Sets the [Texture2D](class_texture2d.md) associated with the specified `DecalTexture`. This is a convenience method, in most cases you should access the texture directly.

For example, instead of `$Decal.set_texture(Decal.TEXTURE_ALBEDO, albedo_tex)`, use `$Decal.texture_albedo = albedo_tex`.

One case where this is better than accessing the texture directly is when you want to copy one Decal's textures to another. For example:




```gdscript
for i in Decal.TEXTURE_MAX:
    $NewDecal.set_texture(i, $OldDecal.get_texture(i))
```


```csharp
for (int i = 0; i < (int)Decal.DecalTexture.Max; i++)
{
    GetNode<Decal>("NewDecal").SetTexture(i, GetNode<Decal>("OldDecal").GetTexture(i));
}
```

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [MeshInstance3D](class_meshinstance3d.md) · [Mesh](class_mesh.md) · [AABB](class_aabb.md) · [Texture2D](class_texture2d.md) · [Color](class_color.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [float](class_float.md) · [int](class_int.md) · [bool](class_bool.md) · [Vector3](class_vector3.md) · [Camera3D](class_camera3d.md) · [BaseMaterial3D](class_basematerial3d.md) · [ProjectSettings](class_projectsettings.md) · [Environment](class_environment.md) · [VoxelGI](class_voxelgi.md) · [ReflectionProbe](class_reflectionprobe.md)
