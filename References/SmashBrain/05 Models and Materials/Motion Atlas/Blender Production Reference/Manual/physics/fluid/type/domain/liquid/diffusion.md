---
title: "Diffusion"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/fluid/type/domain/liquid/diffusion.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/liquid/diffusion.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/liquid/diffusion.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.fluid.preset`. ^rst-534c2a3c82fb0072

Reference anchor: `bpy.types.FluidDomainSettings.use_diffusion`. ^rst-534f8417dfc9402a

# Diffusion

Section anchor. ^rst-971f8bdecee35d27

**UI reference**
:Type:      Domain
:Panel:     **Physics → Fluid → Diffusion**
Liquid diffusion defines the physical properties of a liquid
and in turn define how a liquid interacts with its environment.
The main factors of diffusion are the *Viscosity* and *Surface Tension*.
These properties can be adjusted to create virtual liquids that behave like water,
oil, honey, or any other liquid. A couple presets exist to change the diffusion
for different substances are predefined and can be changed in the preset menu.
Fluid Diffusion settings can be enabled/disabled in the panel header.

### Viscosity
The viscosity refers to the "thickness" of the fluid and actually the force needed to
move an object of a certain surface area through it at a certain speed.

For manual entry, please note that real-world viscosity
(the so-called dynamic viscosity) is normally measured in Pascal-seconds ($Pa\cdot s$),
or in Poise units (P, equal to 0.1 $Pa\cdot s$), and commonly centiPoise units (cP, equal to 0.001 $Pa\cdot s$).

Blender, on the other hand, uses the kinematic viscosity which is the dynamic viscosity divided by
the density, $\frac{Pa\cdot s}{kg/m^{3}}$, which is $m^{2}/s$. So for example, the viscosity
of water at room temperature is 1.002 cP, or 0.001002 $Pa\cdot s$; the density of water is about
1000 $kg/m^{3}$, which gives a kinematic viscosity of 0.000001002 $m^{2}/s$ --  so the entry would be
1.002 times 10 to the minus six (1.002×10\ <sup>-6</sup> in scientific notation).

The table below gives some examples of fluids together with their dynamic and kinematic viscosities.

**Table: Blender viscosity unit conversion. — structured rows**
Table option: :header-rows: 1
**Row 1**
**Column 1:**
Fluid
**Column 2:**
Dynamic viscosity (in cP)
**Column 3:**
Kinematic viscosity (Blender, in $m^{2}/s$)
**Row 2**
**Column 1:**
Water (20 °C)
**Column 2:**
1.002×10\ <sup>0</sup> (1.002)
**Column 3:**
1.002×10\ <sup>-6</sup> (0.000001002)
**Row 3**
**Column 1:**
Oil SAE 50
**Column 2:**
5.0×10\ <sup>2</sup> (500)
**Column 3:**
5.0×10\ <sup>-5</sup> (0.00005)
**Row 4**
**Column 1:**
Honey (20 °C)
**Column 2:**
1.0×10\ <sup>4</sup> (10,000)
**Column 3:**
2.0×10\ <sup>-3</sup> (0.002)
**Row 5**
**Column 1:**
Chocolate Syrup
**Column 2:**
3.0×10\ <sup>4</sup> (30,000)
**Column 3:**
3.0×10\ <sup>-3</sup> (0.003)
**Row 6**
**Column 1:**
Ketchup
**Column 2:**
1.0×10\ <sup>5</sup> (100,000)
**Column 3:**
1.0×10\ <sup>-1</sup> (0.1)
**Row 7**
**Column 1:**
Melting Glass
**Column 2:**
1.0×10\ <sup>15</sup>
**Column 3:**
1.0×10\ <sup>0</sup> (1.0)

**Tip**
You can find the kinematic viscosity of more materials in the proper units by
asking Wolfram Alpha, e.g. ["kinematic viscosity of alcohol in m^2/s" ](https://www.wolframalpha.com/input?i=kinematic+viscosity+of+alcohol+in+m%5E2%2Fs).

To simplify the input of these numbers, the viscosity is changed by entering values
in scientific notation by entering a base value and the exponent of that number.

Reference anchor: `bpy.types.FluidDomainSettings.viscosity_base`. ^rst-ae02a9810e300a08

**Base**
The base of the viscosity value (e.g. 1.002 in the case of water (20 °C)).

Reference anchor: `bpy.types.FluidDomainSettings.viscosity_exponent`. ^rst-0c0f99b8efc172da

**Exponent**
The exponent of the viscosity value that will be multiplied by 10\ <sup>-1</sup>
(e.g. 6 in the case of water (20 °C)).

**Note: Viscosity Varies**
The default values in Blender are considered typical for those types of fluids and "look right" when animated.
However, actual viscosity of some fluids,
especially sugar-laden fluids like chocolate syrup and honey, depend highly on temperature and concentration.
Oil viscosity varies by SAE (Society of Automobile Engineers) rating.
Glass at room temperature is basically a solid, but glass at 1500 °C flows (nearly) like water.

**Warning**
The simulator is not suitable for non-fluids, such as materials that do not "flow".
Simply setting the viscosity to very large values will not result in rigid body behavior,
but might cause instabilities.

Reference anchor: `bpy.types.FluidDomainSettings.surface_tension`. ^rst-553e212d8d6bad04

**Surface Tension**
Surface tension in grid units. Higher value will produce liquids with greater surface tension.

Reference anchor: `bpy.types.FluidDomainSettings.use_viscosity`. ^rst-c2600473b5f94535

## High Viscosity Solver

Section anchor. ^rst-12fff024ad30cadc

The high viscosity liquid solver can be used to simulate fluids with increased viscosity,
replicating the behavior of substances like honey or molasses.
This specialized solver enhances the accuracy of slow-moving and thick liquid simulations.

**Tip**
A *Strength* value of 0 will still apply some viscosity.
Uncheck the *High Viscosity Solver* to disable the high viscosity liquid solver simulation step completely.

Reference anchor: `bpy.types.FluidDomainSettings.viscosity_value`. ^rst-7e2f9d0a06958020

**Strength**
The viscosity of the liquid. Higher values result in more viscous fluids.

**Table: Rotating liquid inflow with varying viscosities. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_viscosity_0-2.png).
Strength of 0.2 (at frame 65).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_liquid_viscosity_0-4.png).
Strength of 0.4 (at frame 200).

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/liquid/diffusion.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/fluid/type/domain/liquid/diffusion.html)
