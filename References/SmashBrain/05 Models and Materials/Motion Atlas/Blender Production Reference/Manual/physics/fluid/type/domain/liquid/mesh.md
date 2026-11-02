---
title: "Mesh"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/fluid/type/domain/liquid/mesh.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/liquid/mesh.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/liquid/mesh.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.FluidDomainSettings.use_mesh`. ^rst-46dd9e6cb74801e8

# Mesh

Section anchor. ^rst-ed783e0ea3aeea2e

The liquid mesh is, besides the liquid particles, another way to visualize the liquid simulation.
It is generated directly from the liquid particles and often uses a higher resolution than
the base [Resolution Divisions](../settings.md#^rst-2587cfbe93c1b744).

Besides enabling parts of the interface, checking *Mesh* lets the cache know
which simulation data to read. If, for example, *Mesh* is enabled but
there is no mesh simulation data to read it will show the original domain.
The checkbox does not reset the cache and can be used to switch the view between
the original domain and the baked liquid mesh.

It is important to keep in mind that the shape of the mesh depends on a combination of *all* these
parameters. E.g. changing the [Particle Radius](../settings.md#^rst-2587cfbe93c1b744)
will lead to a different interpretation of the concavity values.

Reference anchor: `bpy.types.FluidDomainSettings.mesh_scale`. ^rst-91e0197770a8f6c0

**Upres Factor**
Factor by which to enhance the resolution of the mesh. The scaling factor is coupled to
the [Resolution Divisions](../settings.md#^rst-2587cfbe93c1b744)
(i.e. the mesh is this times bigger than the base simulation).

Reference anchor: `bpy.types.FluidDomainSettings.mesh_particle_radius`. ^rst-f32c54c53a651987

**Particle Radius**
The radius of one liquid particle in grid cells units. This value describes how much area is covered
by a particle and thus determines how much area around it can be considered as liquid.
A greater radius will let particles cover more area. This will result in meshes covering more
volume around liquid particles.

This property refers to the same [Particle Radius](../settings.md#^rst-cc39db14fa4fa87e)
described in the liquid domain settings. Yet for the mesh, it is useful to interpret
the particle radius on its own. For one, the mesh can have a resolution different from the base
resolution through the [Upres Factor](mesh.md#^rst-91e0197770a8f6c0). For another,
it is often desirable to be able to control the mesh size around a single liquid particle.

Reference anchor: `bpy.types.FluidDomainSettings.use_speed_vectors`. ^rst-f0127632fc69caac

**Speed Vectors**
Creates a `velocity` [Attribute](../../../../../modeling/geometry_nodes/attributes_reference.md)
which records the velocity of each vertex per frame.
These will be used (automatically) when rendering with motion blur enabled.

**Note**
In order to render motion blur with Cycles,
[Deformation Motion Blur](../../../../../render/cycles/object_settings/object_data.md#^rst-abbc292ff4870945)
must be enabled.

**Table: Comparison of a liquid splash with and without motion blur (rendered with Cycles). — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_mesh_motionblur-on.png).
Motion blur enabled.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_mesh_motionblur-off.png).
Motion blur disabled.

Reference anchor: `bpy.types.FluidDomainSettings.mesh_generator`. ^rst-013f249e84a8cff4

**Mesh Generator**
The mesh generator method determines the accuracy of the mesh. The *Final* option produces a higher
quality mesh and provides more configuration option than the *Preview* option which in turn is
faster but not as smooth.

Reference anchor: `bpy.types.FluidDomainSettings.mesh_smoothen_pos`. ^rst-390a00df014a4f10

**Smoothing Positive**
Positive mesh smoothing iterations. Higher values will make the mesh outline increasingly smooth.
Yet higher values can prevent small details (e.g. smaller liquid drops) from getting meshed.

Reference anchor: `bpy.types.FluidDomainSettings.mesh_smoothen_neg`. ^rst-533fe5ac9da95d0b

**Smoothing Negative**
Negative mesh smoothing iterations. Higher values will make the mesh outline sharper.
High values will preserve details, however, the mesh outline will become more ragged
(e.g. a single mesh particle will become less rounded and have more flat sides).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_mesh_smoothing-comparison.png).
> Figure option: :align: center
Comparison of a liquid drop hitting a surface (viewed from top) with varying smoothing values.
Left: 1, 1 (Smoothing Positive, Smoothing Negative). Middle: 10, 1. Right: 1, 10.
Note the slightly sharper corners in the right splash (compared to the left one).

Reference anchor: `bpy.types.FluidDomainSettings.mesh_concave_upper`. ^rst-7b24c56c9ac982de

**Concavity Upper**
Upper mesh concavity bound. High values tend to smoothen and fill out concave regions.

Reference anchor: `bpy.types.FluidDomainSettings.mesh_concave_lower`. ^rst-505ce0134b75dbe7

**Concavity Lower**
Lower mesh concavity bound. High values tend to smoothen and fill out concave regions.

Using a lower concavity which is greater the upper concavity can result in distorted, non-manifold meshes.
Unless the artist sees value in this kind of mesh, such concavity value combinations should be avoided.

**Table: Crown splash with varying upper and lower concavity settings. Note that setting — structured rows**
**Row 1**
**Column 1:**
the concavity values to the same value produces a very granular mesh.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_mesh_concavity-01.png).
Upper: 1.0, Lower: 0.0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_mesh_concavity-02.png).
Upper: 1.0, Lower: 0.5.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_mesh_concavity-03.png).
Upper: 1.0, Lower: 1.0.

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_mesh_concavity-04.png).
Upper: 1.5, Lower: 0.0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_mesh_concavity-05.png).
Upper: 1.5, Lower: 0.5.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_mesh_concavity-06.png).
Upper: 1.5, Lower: 1.0.

**Row 4**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_mesh_concavity-07.png).
Upper: 2.0, Lower: 0.0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_mesh_concavity-08.png).
Upper: 2.0, Lower: 0.5.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_mesh_concavity-09.png).
Upper: 2.0, Lower: 1.0.

Reference anchor: `bpy.ops.fluid.bake_mesh`. ^rst-a85d7eb7ce74c71c

Reference anchor: `bpy.ops.fluid.free_mesh`. ^rst-294c4f213d188ec2

**Bake Mesh, Free Mesh**
This option is only available when using the [Modular](../cache.md#^rst-6b6a935cb36643e4)
cache type.

The progress will be displayed in the status bar. Pressing **Esc** will abort the simulation.

Once the simulation has been baked, the cache can be deleted by pressing *Free Mesh*.
It is possible to pause or resume a *Bake Mesh* process.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/liquid/mesh.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/fluid/type/domain/liquid/mesh.html)
