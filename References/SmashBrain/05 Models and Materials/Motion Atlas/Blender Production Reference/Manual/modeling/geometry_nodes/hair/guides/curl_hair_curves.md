---
title: "Curl Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/guides/curl_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/guides/curl_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/guides/curl_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Curl Hair Curves
# Curl Hair Curves

Section anchor. ^rst-67763498a41b135b

The *Curl Hair Curves* node deforms existing hair curves into curls by wrapping them
around nearby guide curves.
It is useful for creating coiled, spiral, or wavy hair patterns and for adding stylized
variation or realism to a groom.
The curls can vary in radius, frequency, and start position, with optional random offsets
for natural variation.

[External video (not downloaded or viewed)](https://video.blender.org/w/3AcYeH2nqMzjEXFUNqTbj7)
## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Geometry**
The input geometry containing the hair curves to deform into curls.

**Factor**
Controls the overall strength of the curling effect.
A value of 0.0 disables the effect, while 1.0 applies the full curl deformation.

**Subdivision**
The number of subdivisions applied to curves before deformation.
Higher values produce smoother curls but increase processing time.

**Curl Start**
Defines the percentage along each curve (from root to tip) at which the curl effect begins.
This allows keeping part of the strand straight before the curl starts.

**Radius**
The overall radius of the curls.
Larger values produce looser curls, while smaller values create tighter spirals.

**Factor Start**
Multiplies the curl radius near the start of the curl region, allowing tapering or
gradual buildup of curl tightness.

**Factor End**
Multiplies the curl radius near the end of the curve, controlling how curls taper off
or unwind toward the tip.

**Frequency**
Controls how many full rotations occur along the length of the curve.
Higher values produce more frequent curls.
This input can vary per point along the curve, allowing complex wave patterns.

**Random Offset**
Adds random variation to the curl phase or starting angle per curve, creating a
more natural, less uniform look.

**Seed**
Sets the random seed used for generating the random offsets.
Changing this value produces different curl variations while maintaining the same parameters.

### Guide Map

Section anchor. ^rst-9c76dcd88f47f65e

**Guide Index**
A map that specifies which curve should act as the guide or central reference
for each group of curled curves.
If provided, this overrides any existing `guide_curve_index` attribute,
and the *Guide Distance* and *Guide Mask* inputs are ignored.

**Guide Distance**
The minimum spacing between selected guides when generating a new guide map.
Larger values result in fewer guide curves and broader curl groups.

**Guide Mask**
A mask that determines which curves are eligible to be used as guides.

**Existing Guide Map**
When enabled, uses the existing guide map attribute if one is already present.
If disabled and *Guide Index* is not provided, a new
[guide map](create_guide_index_map.md)
is created using *Guide Distance* and *Guide Mask*.
Creating the guide map separately allows for more control and consistency
across multiple grooming operations.

## Outputs

Section anchor. ^rst-559c6f99951598bc

**Geometry**
The resulting geometry with curled hair curves.

### Guide Map

Section anchor. ^rst-a571f5400b1c6879

**Guide Index**
The guide index map used for the operation.
If this node created a new guide map, it is stored and output here
for use in subsequent nodes.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/guides/curl_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/guides/curl_hair_curves.html)
