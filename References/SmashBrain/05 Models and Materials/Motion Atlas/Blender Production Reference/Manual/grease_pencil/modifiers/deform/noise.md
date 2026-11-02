---
title: "Noise Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/deform/noise.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/noise.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/noise.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Noise Modifier
Reference anchor: `bpy.types.GreasePencilNoiseModifier`. ^rst-bdcc89fcc45269be

# Noise Modifier

Section anchor. ^rst-e2742afdda84bcbf

The *Noise* Modifier changes the value of one or more stroke/points properties like:
location, strength, thickness or UV texture position
by adding varied values that make the line unstable and noisy.

Random values can be used for the noise factor for more vivid effects.

## Options

Section anchor. ^rst-c49407a0e5fe10be

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_deform_noise_panel.png).
> Figure option: :align: right
Noise Modifier.

**Position**
Strength of the noise effect over the point location.

**Strength**
Strength of the noise effect over the point strength (opacity).

**Thickness**
Strength of the noise effect over the point thickness.

**UV**
Strength of the noise effect over the point UV rotation.

**Noise Scale**
Control the noise frequency scale.

**Noise Offset**
Moves the noise along the strokes.

**Seed**
[Seed](../../../glossary/index.md#^rst-02891a3c4b9eeaf5) used by the pseudo-random number generator.

### Randomize

Section anchor. ^rst-8f9e4e08fc6a72de

When enabled, the noise uses a random value over time.

**Mode**
**:Steps:**
New random value at defined steps.

**Step**
Number of frames before using a new random value.
**:Keyframes:**
New random value only on keyframes.

### Influence

Section anchor. ^rst-825f50c1e04dde18

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/noise.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/deform/noise.html)
