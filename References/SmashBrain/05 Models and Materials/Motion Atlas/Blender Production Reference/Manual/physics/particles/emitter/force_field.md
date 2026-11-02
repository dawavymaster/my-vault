---
title: "Force Fields"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/emitter/force_field.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/force_field.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/force_field.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Force Fields

Section anchor. ^rst-ff3ef9b42b79c121

## Field Weights

Section anchor. ^rst-34dc75484a2e694a

**UI reference**
:Panel:     **Particle System → Field Weights**
The Field Weight panel allows you to control how much influence each type of external force field, or effector,
has on the particle system. Force fields are external forces that give dynamic system's motion.
The force fields types are detailed on the [Force Field Page](../../forces/force_fields/index.md).

**Effector Group**
Limit effectors to a specified group. Only effectors in this group will have an effect on the current system.
**Gravity**
Control how much the Global Gravity has an effect on the system.
**All**
Scale all of the effector weights.

## Force Fields Settings

Section anchor. ^rst-91b13fdf93716274

**UI reference**
:Panel:     **Particle System → Force Fields Settings**
The Force Field Settings panel allows you to make each individual particle act as a force field,
allowing them to affect other dynamic systems, or even, each other.

**Self Effect**
Causes the particle force fields to have an effect on other particles within the same system.
**Effector Amount**
Set how many of the particles act as force fields. 0 means all of them are effectors.

You can give particle systems up to two force fields. By default they do not have any.
Choose an effector type from the selector to enable them.
Settings are described in the [Common Settings section](../../forces/force_fields/introduction.md#^rst-eaac5df04099ea6e).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/force_field.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/emitter/force_field.html)
