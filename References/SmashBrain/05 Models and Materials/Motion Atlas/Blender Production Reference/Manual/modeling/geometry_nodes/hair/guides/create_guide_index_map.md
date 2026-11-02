---
title: "Create Guide Index Map"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/guides/create_guide_index_map.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/guides/create_guide_index_map.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/guides/create_guide_index_map.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Create Guide Index Map
# Create Guide Index Map

Section anchor. ^rst-5b3c589f187e5e47

The *Create Guide Index Map* node generates an integer attribute named
`guide_curve_index` that maps every hair curve to its nearest *guide* curve.
Each non-guide curve is assigned the index of the guide curve it should follow.

This guide map is used by other hair grooming nodes (for example,
[Braid Hair Curves](braid_hair_curves.md),
[Clump Hair Curves](clump_hair_curves.md))
to organize curves into logical groups around shared guides and apply
effects consistently.

Other nodes in the [Hair Guides Nodes](index.md)
category can generate a guide map internally for convenience, but the
resulting attribute is equivalent to what this node produces.

[External video (not downloaded or viewed)](https://video.blender.org/w/cPLeMHSnPYidQmJezdhcyL)
## Inputs

Section anchor. ^rst-da0f922a9edd5595

**Geometry**
The input geometry containing the hair curves to be grouped and,
optionally, existing guide curves.

**Guides**
The curves or points that can act as guides.
These are the candidates that other curves will be assigned to.

**Guide Distance**
The minimum spacing between chosen guides.
This prevents guides from being selected too close together and helps control
how large each guide's influence region will be.

**Guide Mask**
A mask that restricts which curves are allowed to become guides.
Curves with a mask value of 0 cannot be selected as guides.

**Group ID**
An ID used to divide the curves into independent groups for guide assignment.
A curve will only select a guide that has the same *Group ID* value.
This is useful for ensuring that different regions (for example, left vs. right side of a groom)
do not mix.

## Outputs

Section anchor. ^rst-2a97b16e1a7dd610

**Geometry**
The input geometry with two additions:

  - A `guide_curve_index` attribute that stores, for every curve,
the index of its assigned guide curve.
  - A [anonymous attribute](../../attributes_reference.md#^rst-608b0d6fbba84fee) representing the guide
selection.
The resulting geometry still contains both normal curves and the chosen guide curves.

**Guide Curves**
A geometry output that includes only the curves selected as guides.

**Guide Index**
An integer attribute giving, for each curve, the index of the closest guide curve
with the same *Group ID*.

**Guide Selection**
A boolean selection attribute that is true only for curves that were chosen
as guides.
This can be used to isolate, visualize, or further process the guide curves.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/guides/create_guide_index_map.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/guides/create_guide_index_map.html)
