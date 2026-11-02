---
title: "Particle System Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/physics/particle_system.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/physics/particle_system.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/physics/particle_system.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Particle System Modifier
# Particle System Modifier

Section anchor. ^rst-ce1db43568250ccf

The Particle System modifier is a container for [Particle Systems](../../../physics/particles/index.md).

**Note**
By default the Particle System modifier does not take into account the [modifier stack](../introduction.md#^rst-24542c819fd65d05).
Make sure to enable [Use Modifier Stack](../../../physics/particles/emitter/emission.md#^rst-9c45761479c9d2e4)
in the Particle properties if you want Particle System modifier to take other modifiers into account.

## Options

Section anchor. ^rst-aa9d41cc8179030d

As the modifier is only a container its actual options are configured in the *Particle Properties* tab.
See the [Particle Systems Properties](../../../physics/particles/index.md) for more information.

## Converting Particle Systems

Section anchor. ^rst-a2adc340c378f9eb

**Make Instances Real**
Creates a new object of each instanced [object](../../../physics/particles/emitter/render.md#^rst-b320465e86e70950) or [collection](../../../physics/particles/emitter/render.md#^rst-de2c7c5cdf224d0b).
See [bpy.ops.object.duplicates_make_real](../../../scene_layout/object/editing/apply.md#^rst-55e536f5631b870a) for more information.

**Convert to Mesh**
Converts [path](../../../physics/particles/emitter/render.md#^rst-6b0eb97a9b72e41c) particles to mesh objects.
See [bpy.ops.object.convert](../../../scene_layout/object/editing/convert.md#^rst-07ba710ad4f4fd8f) for more information.

## Example

Section anchor. ^rst-91acab9a849685fb

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_introduction_fur-example.jpg).
Fur made from particles.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/physics/particle_system.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/physics/particle_system.html)
