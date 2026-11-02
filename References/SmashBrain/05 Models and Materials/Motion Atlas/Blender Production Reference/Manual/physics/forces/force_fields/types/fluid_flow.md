---
title: "Fluid Flow"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/forces/force_fields/types/fluid_flow.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/forces/force_fields/types/fluid_flow.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/forces/force_fields/types/fluid_flow.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Force Fields; Fluid Force
# Fluid Flow

Section anchor. ^rst-9e5304240095d49d

**UI reference**
:Panel:     **Physics → Force Fields**
:Type:      Fluid Flow
The *Fluid Flow* force field creates a force based on a [Fluid simulation](../../../fluid/index.md) air flow.
It applies the smoke simulation air flow velocity as a force to other simulations that use force fields.
To use it you need to add a *Fluid Flow* force field and select a domain object for it.
For example fire sparkles can realistically flow along the air turbulence near the simulated fire.

## Options

Section anchor. ^rst-9372599de9e8c14d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_forces_force-fields_types_fluid-flow_panel.png).
UI for a Fluid Flow force field.

**Domain Object**
An object that is used as a domain for the smoke simulation.
**Apply Density**
Adjust the force strength based on the smoke density.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/forces/force_fields/types/fluid_flow.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/forces/force_fields/types/fluid_flow.html)
