---
title: "Noise"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/fluid/type/domain/gas/noise.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/gas/noise.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/gas/noise.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.FluidDomainSettings.use_noise`. ^rst-193c042f144c57bb

# Noise

Section anchor. ^rst-43760036661edbb8

**UI reference**
:Type:      Domain
:Panel:     **Physics → Fluid → Noise**
Adding noise to the gas simulation creates a finer detailed looking simulation on top of the base.
This makes it possible to add more details to gases (i.e. fire or smoke or both) without changing
the overall fluid motion.

**See also**
Fluid noise is an implementation of [Wavelet Turbulence for Fluid Simulation ](https://www.cs.cornell.edu/~tedkim/WTURB/).

Besides enabling parts of the interface, checking *Noise* lets the cache know
which simulation data to read. If, for example, *Noise* is enabled but
there is no noise simulation data to read it will show an empty domain.
The checkbox does not reset the cache and can be used to switch
the view between base resolution and noise view.

Reference anchor: `bpy.types.FluidDomainSettings.noise_scale`. ^rst-891616b9308955e1

**Upres Factor**
Factor by which to enhance the resolution of the noise. The scaling factor is coupled
to the [Resolution Divisions](../settings.md#^rst-2587cfbe93c1b744).

Reference anchor: `bpy.types.FluidDomainSettings.noise_strength`. ^rst-e97245554e0530e5

**Strength**
Strength of the noise. Higher values result in more turbulent vortices.

Reference anchor: `bpy.types.FluidDomainSettings.noise_pos_scale`. ^rst-e0eac227cc424eda

**Scale**
Scale of the noise. Greater values result in larger vortices.

Reference anchor: `bpy.types.FluidDomainSettings.noise_time_anim`. ^rst-41d86d838d88aee9

**Time**
Animation time of the noise. This value has an influence on where the noise field is evaluated.
It can be used as a seed to give wavelet noise a slightly different look in two domains that are
otherwise the same.

**Table: Smoke plume with varying animation time. While the fluid motion of all four smoke — structured rows**
**Row 1**
**Column 1:**
plumes are alike each example has a unique look.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_gas_noise_timeanim-0-1.png).
Animation Time: 0.1

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_gas_noise_timeanim-1-0.png).
Animation Time: 1.0

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_gas_noise_timeanim-2-5.png).
Animation Time: 2.5

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_gas_noise_timeanim-10-0.png).
Animation Time: 10.0

**Note**
*Resolution Divisions* and *Upres Factor* are not equivalent.
By using different combinations of these resolution settings,
you can obtain a variety of different styles of smoke.

**Table: Comparison of fire simulations with and without noise at the same grid — structured rows**
**Row 1**
**Column 1:**
resolution.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_gas_noise_base-res-1.png).
Resolution Divisions: 200, without noise

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_gas_noise_base-res-2.png).
Resolution Divisions: 100, Noise scale: 2.

Low division simulations with lots of *Upres Factor* divisions generally appear smaller in
real-world scale and can be used to achieve pyroclastic plumes such as in the following image:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_gas_noise_note-resolution.jpg).
> Figure option: :align: center
Reference anchor: `bpy.ops.fluid.bake_noise`. ^rst-4ef74bcb550ffc56

Reference anchor: `bpy.ops.fluid.free_noise`. ^rst-03e3f0f8ffa12974

**Bake Noise, Free Noise**
This option is only available when using the [Modular](../cache.md#^rst-6b6a935cb36643e4) cache type.

The progress will be displayed in the status bar. Pressing **Esc** will pause the simulation.

Once the simulation has been baked, the cache can be deleted by pressing *Free Noise*.
It is possible to pause or resume a *Bake Noise* process.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/gas/noise.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/fluid/type/domain/gas/noise.html)
