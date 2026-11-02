---
title: "Object"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/object_settings/object_data.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/object_settings/object_data.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/object_settings/object_data.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Object

Section anchor. ^rst-8d0a676178525a54

Reference anchor: `render-cycles-object-settings-visibility`. ^rst-076f065345a828f1

## Visibility

Section anchor. ^rst-12f55f2494e12f02

**UI reference**
:Panel:     **Object Properties → Visibility**
**See also**
There are several other [general visibility](../../../scene_layout/object/properties/visibility.md) properties.

Reference anchor: `bpy.types.Object.is_shadow_catcher`. ^rst-08fc391d2a1d694d

**Mask -- Shadow Catcher**
Enables the object to only receive shadow rays. It is to be noted that,
shadow catcher objects will interact with other CG objects via indirect light interaction.
This simplifies compositing CGI (Computer-Generated Imagery) elements into real-world footage.

**Note**
The *Shadow Catcher* outputs different results depending on if the *Shadow Catcher* pass is enabled in
[Render Layer](../../layers/passes.md#^rst-6a5b0a888ea13c35) settings. With the *Shadow Catcher* pass enabled, all
indirect light interactions are captured. With it disabled, a simple approximation is used instead.
The simple approximation is used in viewport rendering.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_object-settings_object-data_shadow-catcher.jpg).
Example of the shadow catcher. Note how the material of the plane can still be viewed in the spheres.

Reference anchor: `cycles-ray-visibility`. ^rst-471944ab85109e73

### Ray Visibility

Section anchor. ^rst-975027ef82a8d1af

Objects can be set to be invisible to particular ray types.
This can be used, for example, to make an emitting mesh invisible to camera rays.
For instanced objects, visibility is inherited; if the parent object is hidden for some ray types,
the children will be hidden for these too.

In terms of performance, using these options is more efficient that using a shader node setup
that achieves the same effect.
Objects invisible to a certain ray will be skipped in ray traversal already,
leading to fewer ray casts and shader executions.

**Camera**
Makes the object visible to the [Camera](../../cameras.md);
this includes the viewport's perspective in viewport rendering.

Reference anchor: `bpy.types.Object.visible_diffuse`. ^rst-97a0b4b8ce38500d

**Diffuse**
Makes the object visible in diffuse rays.

Reference anchor: `bpy.types.Object.visible_glossy`. ^rst-95c45dcb6f9ead73

**Glossy**
Makes the object visible in glossy rays.

Reference anchor: `bpy.types.Object.visible_transmission`. ^rst-9fc7f287487128f5

**Transmission**
Makes the object visible in transmission rays.

Reference anchor: `bpy.types.Object.visible_volume_scatter`. ^rst-3201737751c41c8e

**Volume Scatter**
Makes the object visible in volumetric scatter rays.

**Shadow**
Enables the object to cast shadows.

**Raycast**
Controls whether the object can be intersected by ray cast rays during rendering.

Disabling this option excludes the object from features that rely on ray
casting, such as the [Raycast](../../shader_nodes/input/raycast.md) shader node.

Objects using *Blended* materials are always excluded from ray cast visibility.

### Culling

Section anchor. ^rst-60abee2876b4817b

In order to activate these options the respectively camera cull options have to be enabled
in the scene [simplify panel](../render_settings/simplify.md#^rst-f10c80b6a628c199).

Reference anchor: `bpy.types.CyclesObjectSettings.use_camera_cull`. ^rst-3d37f8388a2b948e

**Use Camera Cull**
Ignore and this way make objects invisible to rays outside of the camera frustum.

Reference anchor: `bpy.types.CyclesObjectSettings.use_distance_cull`. ^rst-79ed7ee7e44bc231

**Use Distance Cull**
Will cull any objects further from the camera than a given distance. When used in combination with
camera frustum culling, this can be used to avoid culling nearby objects that are outside the camera frustum,
but still visible in reflections. It is also useful to cull small objects far from the camera.

Reference anchor: `bpy.types.CyclesObjectSettings.use_motion_blur`. ^rst-9e744ad00d89d498

## Motion Blur

Section anchor. ^rst-33f525c17a7e4744

**UI reference**
:Panel:     **Properties → Object Properties → Motion Blur**
Each object has its own motion blur settings along with
the [Scene Level Motion Blur](../render_settings/motion_blur.md).
These settings can be found in the Object Properties tab of the Properties.

**Note**
This option only applies to the motion of the object itself. Disabling it does not affect motion blur from
other sources, such as camera motion or animated focal length.

Reference anchor: `bpy.types.CyclesObjectSettings.motion_steps`. ^rst-9f98ff117cc57ed9

**Steps**
Controls accuracy of deformation motion blur, more steps uses more memory.
The actual number of time steps is $2^{steps -1}$.

Reference anchor: `bpy.types.CyclesObjectSettings.use_deform_motion`. ^rst-abbc292ff4870945

**Deformation**
Enables motion blur for deformed meshes such as animated characters, including hair.

**Warning**
An object modifier setup that changes mesh topology over time can not render
deformation motion blur correctly. Deformation blur should be disabled for such objects.
Common examples of this are animated Booleans, Deformation
before Edge Split, Remesh, Skin or Decimate modifiers.

## Shading

Section anchor. ^rst-4ca9fbf2d8952cc8

**UI reference**
:Panel:     **Properties → Object Properties → Shading**
### Shadow Terminator

Section anchor. ^rst-cc88479e3796e821

**Geometry Offset**
Offset rays from the surface to reduce shadow terminator artifacts on low-poly geometry.
Higher values affect more triangles, a value of one affecting all triangles and zero having no effect.
The default value only affects triangles at grazing angles to light and should eliminate most artifacts.

Unlike the *Shading Offset*, this option has little affect on the lighting
making it the preferable method to handle shadow terminator artifacts.

Reference anchor: `bpy.types.Object.shadow_terminator_shading_offset`. ^rst-68c2b07e67038d76

**Shading Offset**
Pushes the shadow terminator (the line that divides the light and dark) towards the light
to hide artifacts on low-poly geometry such as the ones below:

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_object-settings_object-data_shading-terminator1.jpg).
Shadow Terminator Artifacts.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_object-settings_object-data_shading-terminator2.jpg).
Result of using an offset of 0.15.

**Note**
This property artificially alters the scene's lighting
and is not energy conserving and consequently not physically accurate (see *Geometry Offset* instead).

### Fast GI Approximation

Section anchor. ^rst-2c5811742f1c3a31

Reference anchor: `bpy.types.CyclesObjectSettings.ao_distance`. ^rst-44d170f8a4933156

**AO Distance**
Override for the world's [AO Distance](../render_settings/light_paths.md#^rst-4714f49d52ecd989),
if the value is zero the world's distance is used.

### Caustics

Section anchor. ^rst-71379494affbc001

Mark objects as caustic casters or receivers. This is used in conjunction with a
[Light](../light_settings.md#^rst-26b548e7c5659e6b) or
[World Shader](../world_settings.md#^rst-0115f9e4cb44ebd4) with *Shadow Caustics* enabled
to selectively speed up caustic rendering of objects in your scene.

**Note**
The rendering technique used to speed up the rendering of caustics is based on
MNEE (Manifold Next Event Estimation). There are a number of limitations with this technique
and its implementation in Cycles:

- Only refractive caustics in the shadows of objects work. Caustics from reflections or caustics that
fall outside shadows are not rendered with this technique.
- MNEE Caustics are an approximation of caustics and will produce physically inaccurate results
in many situations. Examples include incorrect brightnesses and the incorrect representation of
caustics caused by rough or curved surfaces.
- In complex materials with multiple refractive BSDFs, MNEE will only generate caustics for one of
the BSDFs.
- [Filter Glossy](../render_settings/light_paths.md#^rst-ebc9e806979c1b41) settings are ignored when using
MNEE for refractive caustics.
- MNEE Caustic rays can pass through up to 6 Caustic Caster surfaces between a Caustic Receiver and a
Shadow Caustic light before the ray is terminated and caustics are ignored.
- The [Ambient Occlusion](../../shader_nodes/input/ao.md#^rst-ee0c481de9633227) and
[Bevel](../../shader_nodes/input/bevel.md#^rst-57e338dfdbb2a86a) nodes will not produce a valid result on objects that are
a Caustic caster or Caustic receiver while the scene contains a active Caustic caster,
Caustic receiver, and [Shadow Caustic Light](../light_settings.md#^rst-26b548e7c5659e6b).
- MNEE Caustics only work if the caustic caster has smooth normals.
- Volumetric materials are not considered when calculating MNEE caustics.
- Bump and normal maps are ignored when calculating caustics.
- GPU rendering using Radeon RX 6000 series *HIP* devices on Windows is not supported.

Reference anchor: `bpy.types.CyclesObjectSettings.is_caustics_caster`. ^rst-81ba1c4afe4d65c2

**Cast Shadow Caustics**
Mark an object as a caustic caster.

Reference anchor: `bpy.types.CyclesObjectSettings.is_caustics_receiver`. ^rst-46e05c103da2ce42

**Receive Shadow Caustics**
Mark an object as a caustic receiver.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_object-settings_caustics-example1.png).
Rendering caustics inside an eye without MNEE at 32 samples per pixel.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_object-settings_caustics-example2.png).
Rendering caustics inside an eye using MNEE at 32 samples per pixel.

### Light Group

Section anchor. ^rst-f732c0ea17062b39

Reference anchor: `bpy.types.Object.lightgroup`. ^rst-d830aa4069c237b5

**Light Group**
Select the [Light Group](../../layers/passes.md#^rst-13308798add2079d) to add the
current *Object* or *Light* too.

**Add Light Group**
If the name input into the *Light Group* field does not align with an existing
Light Group, then pressing this button will create a *Light Group* with that name
and assign the selected *Object* or *Light* to it.

### Light Linking

Section anchor. ^rst-6a39467bb4e6c599

Reference anchor: `render-cycles-object-light-linking-settings`. ^rst-0e403ba31f76a246

Limit light influence to specified objects, with [Light Linking](../../lights/light_linking.md#^rst-ab43820c4f791bde).

**Receiver Collection**
Collection of objects that will receive light emitted from the object.

### Shadow Linking

Section anchor. ^rst-4e91194f9d26dbe1

Limit shadows to specified objects, with [Light Linking](../../lights/light_linking.md#^rst-ab43820c4f791bde).

**Shadow Blocker Collection**
Collection of objects that will act as shadow blockers for light emitted from the object.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/object_settings/object_data.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/object_settings/object_data.html)
