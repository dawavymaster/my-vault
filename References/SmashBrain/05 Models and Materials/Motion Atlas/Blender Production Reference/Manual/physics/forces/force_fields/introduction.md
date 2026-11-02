---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/forces/force_fields/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/forces/force_fields/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/forces/force_fields/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Force Fields
# Introduction

Section anchor. ^rst-c6786ff71aeb56f1

Force fields offer a way to influence a simulation, for example to add extra movement.
[Particles](../../particles/index.md), [Soft Bodies](../../soft_body/index.md),
[Rigid Bodies](../../rigid_body/index.md), and [Cloth objects](../../cloth/index.md)
can all be affected by forces fields.
Force fields automatically affect everything.
To remove a simulation or particle system from their influence,
simply turn down the influence of that type of force field in its Field Weights panel.

- All types of objects and particles can generate fields,
but only curve object can bear a [Curve Guide](types/curve_guide.md) field.
- Force fields can also be generated from particles.
See [Particle Physics](../../particles/emitter/physics/index.md).
- The objects need to share at least one common layer to have an effect.

You may limit the effect on particles to a group of objects
(see the [Particle Physics](../../particles/emitter/physics/index.md) page).

## Creating a Force Field

Section anchor. ^rst-6388ffc95d40ce20

**UI reference**
:Mode:      Object Mode
:Menu:      **Add → Force Field**
:Panel:     **Physics → Force Field**
To create a single force field,
you can select **Add → Force Field** and select the desired force field.
This method creates an empty with the force field attached.

**Table: Examples of an empty with the force field attached. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_forces_force-fields_types_vortex_visualzation.png).
Vortex: force field.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_forces_force-fields_types_wind_visualzation.png).
Wind: force field.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_forces_force-fields_types_force_visualzation.png).
Force: force field.

To create a field from an existing object you have to select the object and
change to the *Physics* tab. Select the field type in the *Fields* menu.

**Note**
After changing the fields *Fields* panel or deflection *Collision* panel settings,
you have to recalculate the particle, soft body or cloth system by *Free Cache*,
this is not done automatically.

Particles react to all kinds of force fields,
soft bodies only to *Force*, *Wind*, *Vortex*
(they react on *Harmonic* fields but not in a useful way).

Reference anchor: `force-field-common-settings`. ^rst-eaac5df04099ea6e

## Common Field Settings

Section anchor. ^rst-357d5f97cc222779

Most fields have the same settings, even though they act very differently.
Settings unique to a field type are described below.
Curve Guide and Texture fields have very different options.

Reference anchor: `bpy.types.FieldSettings.shape`. ^rst-0767bfe93193ee29

**Shape**
Sets the direction which is used to calculate the effector force.
For force fields from an empty object only *Point*, *Line* and *Plane* shapes are available,
as for a field from a 3D object there are additional *Surface* and *Every Point* options,
and *Curve* for a field from a curve.

- :Point: Point with omnidirectional influence. Uses the object origin as the effector point.
**:Line:**
The force only acts in the local XY plane, using the Z axis line as the effector.
**:Plane:**
The force only acts in the local Z direction, using the XY axis plane as the effector.
**:Surface:**
The force field acts on a 3D object's surface.
In this case, the Z axis is the surface normal.
- :Every Point: Uses every vertex in the mesh object as an effector point.

Reference anchor: `bpy.types.FieldSettings.strength`. ^rst-1f9ff56d1d2e16d6

**Strength**
The strength of the field effect.
This can be positive or negative to change the direction that the force operates in.
A force field's strength is scaled with the force object's scale,
allowing you to scale up and down the scene, keeping the same effects.

Reference anchor: `bpy.types.FieldSettings.flow`. ^rst-b929e4db1dbdb4aa

**Flow**
If nonzero, this adds a drag force proportional and opposite to the point velocity.

This effectively re-interprets the force field so that the *Strength* to *Flow* ratio
at a certain point defines the velocity of an "air flow" field, and objects are
encouraged to follow the flow by the resistance caused by the *Flow* drag force.

Reference anchor: `bpy.types.FieldSettings.apply_to_location`. ^rst-1cdc676a2e37693d

Reference anchor: `bpy.types.FieldSettings.apply_to_rotation`. ^rst-23e1cc1ccd444971

**Affect**
**Location**
Influence the location of particles and other physics entities.
**Rotation**
Influence the rotation of particles with [Dynamic Rotation](../../particles/emitter/rotation.md).
The option is not relevant for other types of physics systems.

Disabling both options completely deactivates the force field.

Reference anchor: `bpy.types.FieldSettings.noise`. ^rst-e5567bd5de185185

**Noise Amount**
Adds noise to the strength of the force.

Reference anchor: `bpy.types.FieldSettings.seed`. ^rst-12ff3df60e9cf899

**Seed**
Changes the seed of the random noise.

Reference anchor: `bpy.types.FieldSettings.use_absorption`. ^rst-2fe1d1da853a3b13

**Absorption**
Force gets absorbed by collision objects.

Reference anchor: `bpy.types.FieldSettings.wind_factor`. ^rst-0625dad77850b416

**Wind Factor**
Specifies how much the force is reduced when acting parallel to a surface, e.g. cloth.
If set to 1, only the normal component of the force is taken into account.

### Falloff

Section anchor. ^rst-28d6d08bc9a3b0b5

Here you can specify the shape of the force field
(if the falloff *Power* is greater than 0).

Reference anchor: `bpy.types.FieldSettings.falloff_type`. ^rst-db2c8b9c18f0a731

**Shape**
**:Cone:**
The falloff results in a cone-shaped force field. Additional options are the same as those of *Tube* options.
**:Sphere:**
The falloff is uniform in all directions, as in a sphere.
**:Tube:**
The falloff results in a tube-shaped force field.
The field's *Radial Power* can be adjusted,
as well as the *Minimum* and *Maximum* distances of the field.

Reference anchor: `bpy.types.FieldSettings.z_direction`. ^rst-8b6e034b458b75fa

**Z Direction**
The direction the force affects on the Z axis.

:+Z: The force only has an affect on the positive Z axis.
:-Z: The force only has an affect on the negative Z axis.
- :Both Z: The force has an affect on the positive and negative Z axis.

Reference anchor: `bpy.types.FieldSettings.falloff_power`. ^rst-c85241f18c04b81a

**Power**
How the power of the force field changes with the distance from the force field.
If *r* is the distance from the origin of the object, the force changes with 1/(*r* - *min* + 1)\ <sup>power</sup>.
A falloff of 2 changes the force field with 1/(*r* - *min* + 1)\ <sup>2</sup>,
which is similar to the falloff of gravitational pull.

Reference anchor: `bpy.types.FieldSettings.use_min_distance`. ^rst-cd3507fb1519fd7e

Reference anchor: `bpy.types.FieldSettings.distance_min`. ^rst-7f331979f6ac7581

**Min Distance**
The distance from the object's origin, up to where the force field is effective with full strength.
If you have a falloff of 0, this parameter will have no effect,
because the field is effective with full strength up to *Max Distance* (or infinite).
Shown by an additional circle around the object.

Reference anchor: `bpy.types.FieldSettings.use_max_distance`. ^rst-a3707a621294f945

Reference anchor: `bpy.types.FieldSettings.distance_max`. ^rst-1d1d725592688989

**Max Distance**
Specifies the maximum radius in which the force field affects other objects
(shown by an additional circle around the object).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/forces/force_fields/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/forces/force_fields/introduction.html)
