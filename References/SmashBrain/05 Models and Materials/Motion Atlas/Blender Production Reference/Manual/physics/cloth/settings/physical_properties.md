---
title: "Physical Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/cloth/settings/physical_properties.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/physical_properties.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/physical_properties.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Physical Properties

Section anchor. ^rst-711385aac1d814ca

**UI reference**
:Panel:     **Physics → Cloth → Physical Properties**
Reference anchor: `bpy.types.ClothSettings.mass`. ^rst-ebdb5d671537ce2c

**Vertex Mass**
The mass of the cloth material.

Reference anchor: `bpy.types.ClothSettings.air_damping`. ^rst-b0a3841fc340ab01

**Air Viscosity**
Air has some thickness which slows falling things down.

Reference anchor: `bpy.types.ClothSettings.bending_model`. ^rst-1378ed6c01aa98c3

**Bending Model**
- :Linear: Cloth model with linear bending springs (old).
- :Angular: Cloth model with angular bending springs.

## Stiffness

Section anchor. ^rst-c394f9a4e03eb623

Reference anchor: `bpy.types.ClothSettings.tension_stiffness`. ^rst-3a1bc349a4f28643

**Tension**
How much the material resists stretching.

Reference anchor: `bpy.types.ClothSettings.compression_stiffness`. ^rst-adc282e08441d4c9

**Compression**
How much the material resists compression.

**Structural**
Overall stiffness of the cloth (only in linear bending model).

Reference anchor: `bpy.types.ClothSettings.shear_stiffness`. ^rst-efdba16a6adefa2e

**Shear**
How much the material resists shearing.

Reference anchor: `bpy.types.ClothSettings.bending_stiffness`. ^rst-bbbff14855aec52b

**Bending**
Wrinkle coefficient. Higher creates more large folds.

## Damping

Section anchor. ^rst-2628ef4f9a57ee22

Reference anchor: `bpy.types.ClothSettings.tension_damping`. ^rst-7b075a09a87c09a2

**Tension**
Amount of damping in stretching behavior.

Reference anchor: `bpy.types.ClothSettings.compression_damping`. ^rst-e543c749c7fb0663

**Compression**
Amount of damping in compression behavior.

**Structural**
Amount of damping in stretching behavior (only in linear bending model).

Reference anchor: `bpy.types.ClothSettings.shear_damping`. ^rst-a57f8fbd1a2116a8

**Shear**
Amount of damping in shearing behavior.

Reference anchor: `bpy.types.ClothSettings.bending_damping`. ^rst-265be58e03448173

**Bending**
Amount of damping in bending behavior.

Reference anchor: `bpy.types.ClothSettings.use_internal_springs`. ^rst-8b9e32693b0e99d2

## Internal Springs

Section anchor. ^rst-c72ce41b7d969e43

As stated in the introduction, cloth physics are simulated through [physics-cloth-introduction-springs](../introduction.md#^rst-4fd56b335647f763)
connecting vertices on the surface of a mesh. But these springs only interact on the surface
and only apply to 2D surfaces. 3D or *Internal Springs* can be used to make a mesh behave similarly to
a [Soft Body](../../soft_body/index.md). Internal springs can be enabled by toggling the checkbox in
the *Internal Springs* panel header.

Reference anchor: `bpy.types.ClothSettings.internal_spring_max_length`. ^rst-54945b1538909095

**Max Spring Creation Length**
The maximum length an internal spring can have during creation.
If the distance between internal points is greater than this,
no internal spring will be created between these points.
A length of zero means that there is no length limit.

Reference anchor: `bpy.types.ClothSettings.internal_spring_max_diversion`. ^rst-dc250cbedf3b1e3c

**Max Creation Diversion**
The maximum angle that is allowed to use to connect the internal points can diverge from the vertex normal.

Reference anchor: `bpy.types.ClothSettings.internal_spring_normal_check`. ^rst-a43f7563c57d7b7b

**Check Surface Normals**
Requires the points the internal springs connect to have opposite normal directions.

Reference anchor: `bpy.types.ClothSettings.internal_tension_stiffness`. ^rst-0e702a795ed06b0b

**Tension**
How much the material resists stretching.

Reference anchor: `bpy.types.ClothSettings.internal_compression_stiffness`. ^rst-5175f104087fc8f5

**Compression**
How much the material resists compression.

Reference anchor: `bpy.types.ClothSettings.vertex_group_intern`. ^rst-114888c56d805c80

**Vertex Group**
The *Tension* and *Compression* of internal springs can be controlled via
a [Vertex Group](../../../modeling/meshes/properties/vertex_groups/index.md) to
specify which portions of the mesh have internal springs or the spring strength.

Reference anchor: `bpy.types.ClothSettings.internal_tension_stiffness_max`. ^rst-c650e3944bc1dd2c

**Max Tension**
Maximum tension stiffness value.

Reference anchor: `bpy.types.ClothSettings.internal_compression_stiffness_max`. ^rst-5c0b0614e0456c01

**Max Compression**
Maximum Compression stiffness value.

Reference anchor: `bpy.types.ClothSettings.use_pressure`. ^rst-b2d920569edf136d

## Pressure

Section anchor. ^rst-a6eff88c7726a917

Cloth pressure allows the simulation of soft-shelled objects
such as balloons or balls that are filled with a type of fluid.
This fluid is modeled as a gas; to emulate an incompressible liquid set
*Pressure Scale* as high as possible without breaking the simulation.
Cloth pressure can be enabled by toggling the checkbox in the *Pressure* panel header.

**Note**
[Non-manifold](../../../glossary/index.md#^rst-7e4ad345ea173bd9) meshes will work with cloth pressure however,
pressure will escape out of the mesh holes and cause drifting or propulsion forces.
One way to get around this is by using the *Vertex Group* to exclude the non-manifold portions of the mesh.

Reference anchor: `bpy.types.ClothSettings.uniform_pressure_force`. ^rst-286ee035ce7d689b

**Pressure**
The uniform pressure that is constantly applied to the mesh.
This value is specified in units of *Pressure Scale*, and can be
negative to simulate implosions or any other case where an object
has outside pressure pushing inwards.

Reference anchor: `bpy.types.ClothSettings.use_pressure_volume`. ^rst-c5098c0873aae073

**Custom Volume**
Use the *Target Volume* parameter as the initial volume for the cloth,
instead of computing it from the mesh itself.

Reference anchor: `bpy.types.ClothSettings.target_volume`. ^rst-69c83855d1c690da

**Target Volume**
The mesh volume where the inner/outer pressure will be the same.
If set to zero, changes in the volume of the object will not affect pressure.

Reference anchor: `bpy.types.ClothSettings.pressure_factor`. ^rst-c02a2178b749644a

**Pressure Scale**
Ambient pressure (in kPa) that exists both inside and outside the object,
balancing out when the volume matches the target. Increase the value to
make the object resist changes in volume more strongly.

Reference anchor: `bpy.types.ClothSettings.fluid_density`. ^rst-aa1787f2b944603f

**Fluid Density**
Specifies the density of the fluid contained inside the object
(in kg/liter = 1000 |kg/m3|, use 1 for water), used to generate
a hydrostatic pressure gradient that simulates the weight of the fluid.
If the value is negative, it instead models buoyancy from a surrounding fluid.

The fluid is not actually simulated, so while the setting helps to achieve
more plausible object shapes at rest, it cannot create realistic fluid dynamics effects.
It can also be used to give more weight to a soft body like object with heavy and
sufficiently flexible filling, even if it is not a fluid by itself.

The volume of the object is not preserved. If that is desired it should be used
together with *Pressure Scale*. *Fluid density* times *object size* times 50
is a good start value for *Scale* to make sure that no more than 10% volume change
if the object does not experience higher acceleration than standard gravity.

Reference anchor: `bpy.types.ClothSettings.vertex_group_pressure`. ^rst-b6c7a995a798ae4d

**Vertex Group**
Cloth pressure can be controlled via a [Vertex Group](../../../modeling/meshes/properties/vertex_groups/index.md)
to specify which portions of the mesh to apply pressure.
Zero weight means no pressure while a weight of one means full pressure.

Note, faces with a vertex that has zero weight will be excluded from the *Target Volume* calculation.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/physical_properties.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/cloth/settings/physical_properties.html)
