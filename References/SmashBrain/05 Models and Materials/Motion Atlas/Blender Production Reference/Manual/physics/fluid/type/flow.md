---
title: "Flow"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/fluid/type/flow.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/flow.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/flow.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Flow

Section anchor. ^rst-a4e1dea9439087cb

Fluid *Flow* types are used to add or remove fluid to a domain object. Flow objects should be
contained within the domain's [Bounding Box](../../../glossary/index.md#^rst-749b8100b1db7b73) in order to work.

To define any mesh object as a *Flow* object, add Fluid physics by clicking *Fluid* in
**Properties → Physics**. Then select *Flow* as the fluid *Type*. Now you should have
a default fluid flow source object.

Reference anchor: `bpy.types.FluidFlowSettings`. ^rst-615377b79559adef

## Settings

Section anchor. ^rst-78430d6b97e2ad7b

**UI reference**
:Panel:     **Physics → Fluid → Settings**
:Type:      Flow
Reference anchor: `bpy.types.FluidFlowSettings.flow_type`. ^rst-46a7e9d402c21eaa

**Flow Type**
- :Smoke: Emit only smoke.
- :Fire + Smoke: Emit both fire and smoke.
**:Fire:**
Emit only fire.
Note that the domain will automatically create some smoke to simulate smoke left by burnt fuel.
- :Liquid: Emit liquid.

Reference anchor: `bpy.types.FluidFlowSettings.flow_behavior`. ^rst-465572e3dc78902a

**Flow Behavior**
Controls if the Flow object either adds (*Inflow*), removes (*Outflow*),
or turns the mesh itself into fluid (*Geometry*).

**:Inflow:**
This object will emit fluid into the simulation, like a water tap or base of a fire.
**:Outflow:**
Any fluid that enters the [Bounding Box](../../../glossary/index.md#^rst-749b8100b1db7b73) of this object will be removed from
the domain (think of a drain or a black hole). This can be useful in combination with
an inflow to prevent the whole domain from filling up. Outflow objects can be animated
and the area where the fluid disappears will follow the object as it moves around.
**:Geometry:**
All regions of this object that are inside the domain bounding box will be used as
actual fluid in the simulation. You can place more than one fluid object inside the domain.
Also make sure that the surface normals are pointing outwards or else they will not simulate
properly. In contrast to domain objects, the actual mesh geometry is used for fluid objects.

Reference anchor: `bpy.types.FluidFlowSettings.use_inflow`. ^rst-6f18145f7b928c4b

**Use Flow **Inflow** **Outflow****
Enables or disables the flow of fluid, this property is useful for animations to selectively enable and
disable when fluid is being added to or removed from the domain.

Reference anchor: `bpy.types.FluidFlowSettings.subframes`. ^rst-33aef9c70df40b00

**Sampling Substeps**
Number of sub-steps used to reduce gaps in emission of fluid from fast-moving sources.

**Table: Comparison of smoke inflow quickly rising upwards at different sub-step rates. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_flow_substep-off.png).
Sampling sub-steps: 0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_flow_substep-on.png).
Sampling sub-steps: 3.

**Note**
Sub-Steps occur at every simulation step and not per frame.
The simulation step count is controlled by the adaptive time stepping.

Reference anchor: `bpy.types.FluidFlowSettings.smoke_color`. ^rst-ee551559b9f7d7a3

**Smoke Color**
The color of emitted smoke. When smoke of different colors are mixed they will blend together,
eventually settling into a new combined color.

Reference anchor: `bpy.types.FluidFlowSettings.use_absolute`. ^rst-dee364f551399a51

**Absolute Density**
If this checkbox is enabled, the emitter will only produce more smoke or fire if there is space for
it in the emitter region. Otherwise smoke or fire will always be produced and add up.

Reference anchor: `bpy.types.FluidFlowSettings.temperature`. ^rst-bc83212d67f61417

**Initial Temperature**
Difference between the temperature of emitted smoke and the domain's ambient temperature.
This setting's effect on smoke depends on the domain's [Heat Buoyancy](domain/settings.md#^rst-4a536980157fae15).

Reference anchor: `bpy.types.FluidFlowSettings.density`. ^rst-d7c351d9377470aa

**Density**
Amount of smoke to emit at once. Larger values result in more density being produced.

Reference anchor: `bpy.types.FluidFlowSettings.fuel_amount`. ^rst-6075412d53d00887

**Fuel**
Amount of "fuel" being burned per second. Larger values result in larger flames,
smaller values result in smaller flames:

**Table: Comparison of flames with varying fuel rates. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_flow_fuelrate-0-5.png).
Fuel: 0.5.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_flow_fuelrate-1-0.png).
Fuel: 1.0.

Reference anchor: `bpy.types.FluidFlowSettings.density_vertex_group`. ^rst-9abc655f02445aa4

**Vertex Group**
When set, use the specified [Vertex Group](../../../modeling/meshes/properties/vertex_groups/vertex_groups.md)
to control where smoke is emitted.

Reference anchor: `bpy.types.FluidFlowSettings.use_particle_size`. ^rst-2e0109847b5fb85f

### Flow Source

Section anchor. ^rst-6e10d188e2558277

Reference anchor: `bpy.types.FluidFlowSettings.flow_source`. ^rst-b8bef71b37c4d371

**Flow Source**
This setting defines the method used to emit fluid.

- :Mesh: Emit fluid directly from the object's mesh.

Reference anchor: `bpy.types.FluidFlowSettings.use_plane_init`. ^rst-1e4132a9248733b2

**Is Planar**
Defines the effector as either a single dimension object i.e. a plane or the mesh is [Non-manifold](../../../glossary/index.md#^rst-7e4ad345ea173bd9).
This ensures that the fluid simulator will give the most accurate results for these types of meshes.

Reference anchor: `bpy.types.FluidFlowSettings.surface_distance`. ^rst-043352b3732755f4

**Surface Emission**
Maximum distance in [Voxels](../../../glossary/index.md#^rst-da3e71d13a500f68) from the surface of the mesh in which fluid is emitted.
Since this setting uses voxels to determine the distance,
results will vary depending on the domain's resolution.

Reference anchor: `bpy.types.FluidFlowSettings.volume_density`. ^rst-940d3e7dd5da92ef

**Volume Emission **Fire or Smoke Only**:**
Amount of fluid to emit inside the emitter mesh, where 0 is none and 1 is the full amount.
Note that emitting fluid based on volume can have unpredictable results
if your mesh is [Non-manifold](../../../glossary/index.md#^rst-7e4ad345ea173bd9).

**:Particle System:**
**Fire or Smoke Only**:
Create smoke or fire from a particle system on the flow object.

Reference anchor: `bpy.types.FluidFlowSettings.particle_system`. ^rst-e2a41f7229868131

The particle system can be selected with a [ui-data-id](../../../interface/controls/templates/data_block.md#^rst-eb3d55a97429e6ec).

Note that only *Emitter* type particle systems can add smoke.
See [Particles](../../particles/introduction.md) for information on
how to create a particle system.

**Set Size**
When this setting is enabled, it allows the *Size* setting to define the maximum distance in voxels
at which particles can emit smoke, similar to the *Surface Emission* setting for mesh sources.

When disabled, particles will fill the nearest [Voxel](../../../glossary/index.md#^rst-da3e71d13a500f68) with smoke.

Reference anchor: `bpy.types.FluidFlowSettings.use_initial_velocity`. ^rst-a5e0631d30646a23

### Initial Velocity

Section anchor. ^rst-8bd9277d90fb971e

When enabled, the fluid will inherit the momentum of the flow source.

Reference anchor: `bpy.types.FluidFlowSettings.velocity_factor`. ^rst-2848bb375477426d

**Source**
Factor for the inherited velocity. A value of 1 will emit fluid moving at the same speed as the source.

Reference anchor: `bpy.types.FluidFlowSettings.velocity_normal`. ^rst-987bdd305ea9cc66

**Normal**
This option controls how much velocity fluid is given along a face [Normal](../../../glossary/index.md#^rst-26d54bb961ac832a).
Note that, initial velocities will always be applied along all face normals.
Thus with a closed flow source mesh, fluid will always be emitted in more than one direction.
To set initial velocities along only one direction all normals need to point in the same direction.
This can be achieved when using a plane as the flow object.

Reference anchor: `bpy.types.FluidFlowSettings.velocity_coord`. ^rst-82c88185b3a91b27

**Initial X, Y, Z**
Initial velocity along X, Y, Z coordinates in world space.
This can be used in addition to the initial velocity along
the [Normal](flow.md#^rst-987bdd305ea9cc66).

Reference anchor: `bpy.types.FluidFlowSettings.use_texture`. ^rst-1d9cdc681f47019e

### Texture

Section anchor. ^rst-a24f11452606c672

**UI reference**
:Type:      Flow
:Panel:     **Physics → Fluid → Settings → Texture**
When enabled, use the specified texture and settings to control where on
the mesh smoke or fire can be emitted from. These settings have no effect on *Outflow Flow Behavior*.

Reference anchor: `bpy.types.FluidFlowSettings.noise_texture`. ^rst-96844bb33f9e9db6

**Texture**
A [ui-data-id](../../../interface/controls/templates/data_block.md#^rst-eb3d55a97429e6ec) selector to choose the [Texture](../../../render/materials/legacy_textures/index.md).

Reference anchor: `bpy.types.FluidFlowSettings.texture_map_type`. ^rst-384fe7626131610b

**Mapping**
Controls whether to use [Generated UVs](../../../modeling/meshes/uv/uv_texture_spaces.md#^rst-33edc8427b63cd90) or manual UV mapping.

Reference anchor: `bpy.types.FluidFlowSettings.texture_size`. ^rst-833173c0a7ae8917

**Size**
Overall texture scale.

Reference anchor: `bpy.types.FluidFlowSettings.texture_offset`. ^rst-cb8679979b4b915b

**Offset**
Translates the texture along the Z axis.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/flow.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/fluid/type/flow.html)
