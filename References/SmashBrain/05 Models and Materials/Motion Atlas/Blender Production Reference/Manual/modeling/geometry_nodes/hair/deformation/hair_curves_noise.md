---
title: "Hair Curves Noise"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/deformation/hair_curves_noise.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/hair_curves_noise.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/hair_curves_noise.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Hair Curves Noise
# Hair Curves Noise

Section anchor. ^rst-4c5a223d4f1b2d48

The *Hair Curves Noise* node adds procedural noise-based deformation to hair curves,
creating natural-looking randomness or turbulence.
This can be used to simulate effects such as wind disturbance, curly or wavy hair,
or subtle irregularities in a groom.

[External video (not downloaded or viewed)](https://video.blender.org/w/eWCeePgTsA75Q8QhKQ6Qh9)
## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Geometry**
The input geometry containing the hair curves to deform.

**Cumulative Offset**
When enabled, each point's offset is influenced by the displacement of the preceding points
along the curve.
This produces smoother and more continuous bending rather than independent point motion.

**Factor**
Controls the overall intensity of the noise deformation.
A value of 0.0 disables the effect, while 1.0 applies the full displacement.

**Distance**
Multiplies the amplitude of the noise displacement.
Higher values increase how far the hair is moved from its original shape.

**Shape**
Defines the variation of the effect along the curve length.
A value of 0.0 applies a constant deformation, while 0.5 produces a linear falloff from root to tip.

**Scale**
Adjusts the scale of the noise texture based on the root position of each curve.
Smaller values create larger, smoother waves, while higher values produce finer detail.

**Scale along Curve**
Defines the frequency of the noise along each individual curve.
Higher values create tighter, more frequent variations along the hair strands.

**Offset per Curve**
Adds a random offset to the noise pattern for each curve.
This ensures that each hair receives a unique noise variation.

**Seed**
Sets the random seed used to initialize the noise pattern.
Changing this value produces different random results while maintaining the same parameters.

**Preserve Length**
When enabled, maintains the original length of each curve segment during deformation.
When disabled, noise deformation may stretch or compress the curve slightly.

## Outputs

Section anchor. ^rst-17883f0f15f40024

**Geometry**
The resulting geometry with the noise deformation applied to the hair curves.

**Offset Vector**
The vector field indicating the displacement applied to each point along the curves.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/hair_curves_noise.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/deformation/hair_curves_noise.html)
