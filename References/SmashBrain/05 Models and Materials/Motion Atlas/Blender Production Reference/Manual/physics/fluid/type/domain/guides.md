---
title: "Guides"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/fluid/type/domain/guides.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/guides.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/guides.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.FluidDomainSettings.use_guide`. ^rst-da62827a15f3f541

# Guides

Section anchor. ^rst-9ee6038ab4bf85be

**UI reference**
:Panel:     **Physics → Fluid → Guides**
:Type:      Domain
Fluid guides are used to apply forces onto the simulation. They are like simple external forces
but also seek to preserve the physically accurate flow of the fluid.
The *Guides* panel allows you to adjust guiding forces globally, i.e. for the entire domain.
Enabling the guides hints the fluid solver to use the more accurate,
but also computationally more expensive pressure solving step.

Even when there are no guiding objects baked or there is no guiding domain attached,
the fluid solver will still perform the more expensive pressure guiding algorithm
if guiding is enabled. It is
therefore recommended to only enable *Guides* when there is a clear intention to
use guiding in the simulation.

**See also**
Fluid guiding is an implementation of
[Primal-Dual Optimization for Fluids ](https://ge.in.tum.de/publications/2017-cgf-eckert/).

Reference anchor: `bpy.types.FluidDomainSettings.guide_alpha`. ^rst-c886db7d4cc16b29

**Weight**
Controls the lag of the guiding. A larger value (also known as the 'alpha' guiding value)
results in a greater lag.

Reference anchor: `bpy.types.FluidDomainSettings.guide_beta`. ^rst-edd9b52c68a7d085

**Size**
This setting determines the size of the vortices that the guiding produces.
A greater guiding size (also known as the blur radius or 'beta' guiding value)
results in larger vortices.

Reference anchor: `bpy.types.FluidDomainSettings.guide_vel_factor`. ^rst-30de39b75d89a666

**Velocity Factor**
All guiding velocities are multiplied by this factor. That is, every cell of the guiding grid,
which has the same size as the domain object, is multiplied by this factor.

Reference anchor: `bpy.types.FluidDomainSettings.guide_source`. ^rst-4eb550dda7380869

**Velocity Source**
Guiding velocities can either come from objects that move inside the domain or from other fluid
domains.

**:Effector:**
All effector objects inside the domain will be considered for the global guiding velocity grid.
Once effector objects have been baked it is not possible to change the fluid domain resolution
anymore.
**:Domain:**
When using another fluid domain as the guiding velocity source this domain may have a different
resolution and may also be of a different type (e.g. the guiding domain is of type *Gas*
while the actual domain with the guiding effect in it is of type *Liquid*).

In order to use a domain as the velocity source, this domain needs to be baked already.

Reference anchor: `bpy.types.FluidDomainSettings.guide_parent`. ^rst-43de89a5e1513def

**Guide Parent**
When using *Domain* as the velocity source, this field serves to select the guiding domain object.

Reference anchor: `bpy.ops.fluid.bake_guides`. ^rst-868fa3e6362a83da

Reference anchor: `bpy.ops.fluid.free_guides`. ^rst-0870baf2390e2bb0

**Bake Guides, Free Guides**
This option is only available when using the [Modular](cache.md#^rst-6b6a935cb36643e4) cache type
and when using *Effector* as the [Velocity Source](guides.md#^rst-4eb550dda7380869).
*Bake Guides* writes vertex velocities of effector objects to drive.
It is meant to be used before baking the fluid simulation.

The progress will be displayed in the status bar. Pressing **Esc** will pause the simulation.

Once the simulation has been baked, the cache can be deleted by pressing *Free Guides*.
It is possible to pause or resume a *Bake Guides* process.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/guides.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/fluid/type/domain/guides.html)
