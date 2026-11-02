---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/shape_keys/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Shape keys are used to deform objects into new shapes for animation.
In other terminology, shape keys may be called *morph targets* or *blend shapes*.

The most common use cases for shape keys are in character facial animation
(e.g. mouth positions, expressions, phonemes) and in refining a skeletal rig.
They are particularly useful for modeling organic, soft body parts and muscles,
where additional control over the resulting shape is needed beyond what can be achieved
with transformations such as rotation or scale.

Shape keys can be applied to object types with vertices, such as meshes, curves, surfaces, and lattices.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_shape-keys_introduction_example.png).
Example of a mesh with different shape keys applied.

Reference anchor: `animation-shapekeys-relative-vs-absolute`. ^rst-01814b3a4228786c

## Relative or Absolute Shape Keys

Section anchor. ^rst-69800ff9eb2f1a0a

Every object with shape keys maintains a stack of keys.
This stack may be of *Relative* or *Absolute* type.

**Tip**
- Use **Relative Shape Keys** for animation scenarios where shapes need to be blended together,
such as facial expressions or corrective poses.
- Use **Absolute Shape Keys** for shape changes that progress in a sequence over time,
such as morphing an object smoothly into different states.

### Relative

Section anchor. ^rst-0b7e8cc7913a672d

Relative shape keys are mainly used for muscles, limb joints, and facial animation.
Each shape is defined relative to the *Basis* or to another specified shape key.

The final result visible in the 3D Viewport, also called the *Mix*,
is the cumulative effect of each shape key with its current value.
Starting from the *Basis* shape, Blender applies each shape’s weighted offset
relative to its reference key.

**Value**
Controls the blend between a shape key and its reference key.

  - `0.0` = 100% influence of the reference key
  - `1.0` = 100% influence of the shape key

Blender can extrapolate blends above 1.0 and below 0.0,
which may amplify or invert the deformation.

**Basis**
The *Basis* is the first (top-most) key in the stack.

  - Represents the object's vertices in their original positions.
  - Has no weight value and cannot be keyed.
  - Serves as the default *Reference Key* when creating new shape keys.

### Absolute

Section anchor. ^rst-7f4242df865dd4d9

Absolute shape keys are mainly used to deform an object into different shapes *over time*.
Instead of being blended together, each key corresponds to a specific *Evaluation Time*.

The resulting shape, or *Mix*, is computed by interpolating between the previous and next keys
according to the current *Evaluation Time*.

**Value**
Represents the *Evaluation Time* (in frames) at which the shape key will be active.

**Basis**
The *Basis* is the first (top-most) key in the stack.

  - Represents the object's vertices in their original positions.
  - Defines the starting shape for the absolute sequence.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/shape_keys/introduction.html)
