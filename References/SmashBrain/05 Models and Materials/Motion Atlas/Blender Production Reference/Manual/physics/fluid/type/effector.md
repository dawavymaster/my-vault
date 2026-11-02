---
title: "Effector"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/fluid/type/effector.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/effector.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/effector.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Effector

Section anchor. ^rst-2b75f1fbc86f114e

Effector objects are used to deflect fluids and influence the fluid flow. To define any mesh object
as an effector object, add fluid physics by clicking *Fluid* in **Properties → Physics**.
Then select *Effector* as the fluid *Type*.

**Tip**
[Force Fields](../../forces/force_fields/index.md)
(such as wind or vortex) are supported, like in most physics systems.
The influence individual force types have can be
[controlled](domain/field_weights.md) per domain object.

Reference anchor: `bpy.types.FluidEffectorSettings`. ^rst-69861372bf588b4d

## Settings

Section anchor. ^rst-13d9e3787e15fd3f

**UI reference**
:Panel:     **Physics → Fluid → Settings**
:Type:      Effector
Reference anchor: `bpy.types.FluidEffectorSettings.effector_type`. ^rst-a5cc9e10705139dc

**Effector Type**
**:Collision:**
Objects of this type will collide with fluid.
**:Guide:**
The velocity of objects of this type will be used when baking the guiding.
So fluid guiding objects should move and have some velocity.

Reference anchor: `bpy.types.FluidEffectorSettings.velocity_factor`. ^rst-073c1153fa96ddb8

**Velocity Factor**
Multiply the guiding object velocities by this factor. This is useful when working with
multiple guiding objects and some of them should have higher or smaller velocities.

Reference anchor: `bpy.types.FluidEffectorSettings.guide_mode`. ^rst-b64b9051555bff17

**Guide Mode**
The mode describes how guiding velocities should be written into the global guiding velocity
field of the domain.

**:Maximize:**
The guiding object will compare the existing velocity in the global velocity field with
its own velocity. If its absolute value is greater than the absolute value in the velocity
field the guiding velocity will be kept.
**:Minimize:**
A guiding object will compare the existing velocity in the global velocity field with its
own velocity. If its absolute value is smaller than the absolute value in the velocity
field the guiding velocity will be kept.
**:Override:**
The most intuitive option. A guiding object will always
write its own current velocity into the global guiding velocity field.
Values in the velocity field from a previous frame or guiding object
will be overridden.
**:Averaged:**
A guiding object will write the average of its own current velocity and the existing
guiding velocity at that cell into the global guiding velocity field.

Reference anchor: `bpy.types.FluidEffectorSettings.subframes`. ^rst-f212570c9f877dfd

**Sampling Substeps**
Number of substeps used to reduce gaps in collision of fluid from fast-moving effectors.

Reference anchor: `bpy.types.FluidEffectorSettings.surface_distance`. ^rst-3c4371fd1218a04b

**Surface Thickness**
Additional area around the effector that will be considered as an effector.

Reference anchor: `bpy.types.FluidEffectorSettings.use_effector`. ^rst-49e5a78a7863d5a7

**Use Effector**
Enables or disables the effector object effect on the fluid,
this property is useful for animations to selectively enable and disable
when the effector affects the fluid.

Reference anchor: `bpy.types.FluidEffectorSettings.use_plane_init`. ^rst-e434f79fbf0cb5b3

**Is Planar**
Defines the effector as either a single dimension object i.e. a plane or the mesh is [Non-manifold](../../../glossary/index.md#^rst-7e4ad345ea173bd9).
This ensures that the fluid simulator will give the most accurate results for these types of meshes.

A [Manifold](../../../glossary/index.md#^rst-5d2b8ff9ecb7bb92) mesh can also be declared as planar. The fluid solver will then ignore the volume
inside the mesh and just emit fluid from the mesh sides.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/effector.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/fluid/type/effector.html)
