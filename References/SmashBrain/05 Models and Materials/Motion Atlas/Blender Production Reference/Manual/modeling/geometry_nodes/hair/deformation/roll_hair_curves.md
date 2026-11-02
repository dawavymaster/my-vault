---
title: "Roll Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/deformation/roll_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/roll_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/roll_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Roll Hair Curves
# Roll Hair Curves

Section anchor. ^rst-70e0ef387978f178

The *Roll Hair Curves* node coils or curls the tips of hair curves, rolling them inward or outward
based on configurable geometric parameters.
This node can be used to create spiral or curled hairstyles, simulate rolled fur, or stylize hair motion.

[External video (not downloaded or viewed)](https://video.blender.org/w/5jrgEkcWH88fmL1MEsqQN2)
## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Geometry**
The input geometry containing the hair curves to be deformed.

**Factor**
Controls the overall strength of the rolling effect.
A value of 0.0 disables the effect, while 1.0 applies the full roll.

**Subdivision**
Defines how finely each curve is subdivided before deformation.
Higher values produce smoother and more detailed rolls but increase computational cost.

**Variation Level**
Introduces variation along the roll path by smoothing or distorting its shape.
Higher values produce more natural and uneven rolls.

**Roll Length**
Specifies the portion of each curve (measured from the tip) that is rolled.
Increasing this value extends the length of the coiled section.

**Roll Radius**
Determines the radius of the roll, controlling how tightly each curve is coiled.

**Roll Depth**
Adds an offset along the roll axis, producing a stretched or compressed spiral shape.

**Roll Taper**
Controls how the roll radius decreases toward the tip, tapering the spiral.

**Retain Overall Shape**
When enabled, offsets the roll along the curve's original path to better preserve the initial flow and shape
of the hair.

**Roll Direction**
Defines the axis around which the roll is performed (e.g., X, Y, or Z).
This determines the orientation of the curls.

**Random Orientation**
Introduces randomization to the direction of the roll, helping to avoid uniform patterns
and adding a more natural appearance.

**Seed**
Sets the random seed for the orientation randomization.
Changing the value alters the distribution of curl directions while keeping the same parameters.

**Preserve Length**
When enabled, maintains the total length of each curve after deformation.
When disabled, the curves may stretch or compress slightly as a result of rolling.

## Outputs

Section anchor. ^rst-d01e6d22f2c32488

**Geometry**
The resulting geometry with the rolled hair curves applied.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/roll_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/deformation/roll_hair_curves.html)
