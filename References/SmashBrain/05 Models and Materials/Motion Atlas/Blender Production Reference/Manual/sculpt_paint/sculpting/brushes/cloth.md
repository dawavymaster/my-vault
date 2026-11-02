---
title: "Cloth"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/cloth.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/cloth.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/cloth.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.Brush.cloth`. ^rst-48bc0816fa63dfcb

# Cloth

Section anchor. ^rst-10a4b0d2c4023fc9

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
This brush simulates cloth physics on the mesh under the brush cursor.
There are various deformation types and settings to customize the brush.

It's also easy to sculpt the mesh with other brushes and tools
in between using the cloth brushes.

**Note**
Using a relatively small brush size makes the calculations much faster,
while larger brush sizes might be too slow to get a usable brush.

## Brush Settings

Section anchor. ^rst-42cbe176f739c761

### General

Section anchor. ^rst-5911f51cf67a2e4f

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-6c9b185850712238

**Persistent**
Allows the cloth brush to not accumulate deformation after each stroke.
This is convenient to always simulate the cloth based on the same initial shape,
but applying different forces to it.

When disabled, deformations accumulate after each stroke.

**Set Persistent Base**
Resets the base mesh so that you can add another layer of deformations.

Reference anchor: `bpy.types.Brush.cloth_simulation_area_type`. ^rst-2715660736641009

**Simulation Area**
Selects the part of the mesh that is going to be simulated when the stroke is active.
This can greatly affect performance depending on the complexity of the mesh.

**Local**
Simulates only a specific area around the brush limited by a fixed radius.
**Global**
Simulates the entire mesh.
**Dynamic**
The active simulation area moves with the brush while still being limited by a fixed radius.

Reference anchor: `bpy.types.Brush.cloth_sim_limit`. ^rst-52e85ca607432aca

**Simulation Limit**
The Factor added relative to the size of the radius to limit the cloth simulation effects.

Reference anchor: `bpy.types.Brush.cloth_sim_falloff`. ^rst-9bb640628dc04151

**Simulation Falloff**
The area to apply deformation falloff to the effects of the simulation.
This setting is a factor of the *Simulation Limit* and is shown as a dashed line around the cursor.

Reference anchor: `bpy.types.Brush.use_cloth_pin_simulation_boundary`. ^rst-1ef56de8759c8da5

**Pin Simulation Boundary**
Lock the position of the vertices in the simulation falloff area to avoid artifacts
and create a softer transition with unaffected areas.

Reference anchor: `bpy.types.Brush.cloth_deform_type`. ^rst-fa90c032850ddd35

**Deformation**
The type of cloth deformation that is used by the brush.

**:Drag:**
Simulates pulling the cloth to the cursor,
similar to placing a finger on a table cloth and pulling.
**:Push:**
Simulates pushing the cloth away from the cursor,
similar to placing a finger on a table cloth and pushing.
**:Pinch Point:**
Simulates pulling the cloth into a point.
**:Pinch Perpendicular:**
Simulates pulling the brush into a line.
**:Inflate:**
Simulates air being blown under the cloth so that the cloth lifts up.
**:Grab:**
Simulates picking up and moving the cloth.
**:Expand:**
Simulates stretching the cloth out.
**:Snake Hook:**
Simulates moving the cloth without producing any artifacts in the surface
and creates more natural looking folds than any of the other deformation modes.
This is accomplished by adjusting the strength of the deformation constraints per brush step
to avoid affecting the results of the simulation as much as possible.

Reference anchor: `bpy.types.Brush.cloth_force_falloff_type`. ^rst-2eed6695c7ad0f03

**Force Falloff**
Shape used in the brush to apply force to the cloth.

- :Radial: Applies the force as a sphere.
- :Plane: Applies the force as a plane.

Reference anchor: `bpy.types.Brush.cloth_mass`. ^rst-9ff67aa564898712

**Cloth Mass**
Mass of each simulation particle.

Reference anchor: `bpy.types.Brush.cloth_damping`. ^rst-ba9e0cfde76ae496

**Cloth Damping**
How much the applied forces are propagated through the cloth.

Reference anchor: `bpy.types.Brush.cloth_constraint_softbody_strength`. ^rst-f0ad8a504499fbd8

**Soft Body Plasticity**
The amount the cloth preserves its original shape,
acting as a [Soft Body](../../../physics/soft_body/index.md).

Reference anchor: `bpy.types.Brush.use_cloth_collision`. ^rst-ccecebc5c2294081

**Use Collisions**
Enables the detection of collisions with other objects during the simulation.
In order for the sculpt object to collide with objects,
the collision object must have [Collision Physics](../../../physics/collision.md) activated.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/cloth.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/cloth.html)
