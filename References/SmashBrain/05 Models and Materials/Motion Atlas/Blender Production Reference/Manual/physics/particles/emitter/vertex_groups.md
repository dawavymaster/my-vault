---
title: "Vertex Groups"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/emitter/vertex_groups.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/vertex_groups.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/vertex_groups.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ParticleDupliWeight`. ^rst-0e390f1396f486ad

# Vertex Groups

Section anchor. ^rst-afefa4e719d355e7

**UI reference**
:Panel:     **Particle System → Vertex Groups**
The Vertex groups panel allows you to specify vertex groups to use for several child particle settings.
You can also negate the effect of each vertex group with the checkboxes.
You can affect the following attributes:

**Density**
Defines the density of the particle distribution.
**Length**
Defines the length of the hair.
**Clump**
Controls the amount of clumping.
The weight of 1.0 gives current *Clump* value, weight of 0.0 completely removes effect.
**Kink**
Controls the frequency of the children Kink.
**Roughness 1**
Adjusts the *Uniform* roughness parameter.
**Roughness 2**
Adjusts the *Random* roughness parameter.
**Roughness End**
Adjusts the *Endpoint* roughness parameter.
**Twist**
Vertex group to control the children's *Twist* effect.
Gives control over the direction of the twist, as well as the amount.
The weight of 0.5 is neutral, i.e. there is no twist effect.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/vertex_groups.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/emitter/vertex_groups.html)
