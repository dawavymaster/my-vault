---
title: "Braid Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/guides/braid_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/guides/braid_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/guides/braid_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Braid Hair Curves
# Braid Hair Curves

Section anchor. ^rst-9f7725065c7ad776

The *Braid Hair Curves* node deforms existing hair curves into braided strands by
grouping nearby curves around guide curves. The deformation creates a multi-strand
braid pattern, with options for radius, twist frequency, strand thickness, and an
optional flare or tied ending.

This node is designed for grooming workflows where a few curves act as braid guides,
and surrounding curves are wrapped around them to form a structured braid.

[External video (not downloaded or viewed)](https://video.blender.org/w/wqJoqfqsWvT6msnD75RV2Q)
## Inputs

Section anchor. ^rst-91a080332db7fa43

**Geometry**
The input geometry containing the hair curves to deform into braids.

**Factor**
Controls how strongly the braiding effect is applied.
A value of 0.0 leaves the hair unchanged, while 1.0 applies the full braid deformation.

**Subdivision**
The number of subdivisions applied to curves before deformation.
Higher values allow smoother braids at the cost of performance.

**Braid Start**
Controls where along each curve the braid effect begins, measured from the root.
Lower values start the braid closer to the root, higher values leave more unbraided length.

**Radius**
The overall radius of the braid.
Larger values create a thicker braid by moving the strands farther from the braid center.

**Shape**
Adjusts the radius profile along each curve.
This can be used to taper or vary the braid width from root to tip.

**Frequency**
Controls how quickly the curves twist around the center of the braid.
Higher values create tighter, more frequent wrapping.
This input can vary per point along a curve, allowing twists to tighten or loosen along the length.

### Shape Parameters

Section anchor. ^rst-d73149a221738c21

**Factor Min**
Minimum radius factor for the braid cross-section.
This determines how close strands can get to the braid center.

**Factor Max**
Maximum radius factor for the braid cross-section.
This determines how far strands can move outward from the center.

**Thickness**
The thickness of each strand of hair within the braid.

**Thickness Shape**
Adjusts how strand thickness changes along the length of the braid.

**Shape Asymmetry**
Introduces asymmetry in the strand shaping.
This breaks perfect radial uniformity, helping the braid feel more organic.

**Flare Length**
The length of the flare at the end of the braid, where the strands loosen or fan out.

**Flare Opening**
The radius of that flare at the tip of the braid.
Higher values create a wider, more open flare.

### Hair Tie

Section anchor. ^rst-2d9e989d0cf77805

**Hair Tie Input Type**
Defines how the hair tie object (e.g. a band or wrap) is provided for instancing.

**:Object:**
Use an object reference for the hair tie instance.
**:Geometry:**
Use a geometry input directly.

**Hair Tie**
The object or geometry used as the hair tie to cap or bind the end of the braid.

**Scale**
The scale of the hair tie instance.

### Guide Map

Section anchor. ^rst-5846472fb728d886

**Guide Index**
A map that specifies which curve should act as the central "guide" for each braid group.
If provided, this overrides any existing `guide_curve_index` attribute,
and the *Guide Distance* and *Guide Mask* inputs are ignored.

**Guide Distance**
The minimum spacing between selected guides when automatically generating a guide map.
Larger values result in fewer guides, forming larger braid groups.

**Guide Mask**
A mask that determines which curves are allowed to be considered as guides.

**Existing Guide Map**
When enabled, use an existing guide map attribute (for example,
`guide_curve_index`) if it is already present.
If this is disabled and *Guide Index* is not provided, a new
[guide map](create_guide_index_map.md)
is generated using *Guide Distance* and *Guide Mask*.
Creating the guide map ahead of time, in a separate node or modifier,
gives more precise control over which curves act as braid guides.

## Outputs

Section anchor. ^rst-f22afe8da2738f4f

**Geometry**
The resulting geometry with braided deformation applied.

**Flare Parameter**
A value from 0 to 1 indicating the position along the braid flare region.
This can be used for shading or for adding effects (such as tying, binding, or loosening
near the braid tip).

**Strand Index**
An index identifying which strand of the braid each curve belongs to within its braid group.

### Guide Map

Section anchor. ^rst-3c7a622116fa92ac

**Guide Index**
The guide index map actually used to generate the braid.
If a new guide map was created by this node, it is provided here for reuse downstream.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/guides/braid_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/guides/braid_hair_curves.html)
