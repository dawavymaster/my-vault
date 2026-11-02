---
title: "Adaptive Domain"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/fluid/type/domain/gas/adaptive_domain.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/gas/adaptive_domain.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/gas/adaptive_domain.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.FluidDomainSettings.use_adaptive_domain`. ^rst-45e5497f174ed375

# Adaptive Domain

Section anchor. ^rst-4d27ba80a3a5b20d

**UI reference**
:Type:      Domain
:Panel:     **Physics → Fluid → Adaptive Domain**
When enabled, the domain will adaptively shrink to best fit the gas,
saving computation time by leaving voxels without gas out of the simulation.
Unless the *Add Resolution* is used, the adaptive domain will not exceed the bounds of the original domain.

Reference anchor: `bpy.types.FluidDomainSettings.additional_res`. ^rst-1899227cd3081ac5

**Add Resolution**
Number of voxels to add around the outside of the domain.

Reference anchor: `bpy.types.FluidDomainSettings.adapt_margin`. ^rst-13244cf70627dd5a

**Margin**
Amount of extra space to leave around gas, measured in voxels.
With very fast-moving gas larger margins may be required to prevent the gas from being cut off
by the adaptive boundary, but note this will increase the number of voxels which need to be computed.

Reference anchor: `bpy.types.FluidDomainSettings.adapt_threshold`. ^rst-c6c6a05aeaf909c8

**Threshold**
Smallest amount of gas a voxel can contain before it is considered empty
and the adaptive domain is allowed to cut it out of the simulation.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/gas/adaptive_domain.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/fluid/type/domain/gas/adaptive_domain.html)
