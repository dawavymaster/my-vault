---
title: "Duplicate Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/generation/duplicate_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/generation/duplicate_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/generation/duplicate_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Duplicate Hair Curves
# Duplicate Hair Curves

Section anchor. ^rst-f70378b67d8e23ed

The *Duplicate Hair Curves* node creates additional copies of existing hair curves,
distributing them around the original guide curves within a specified radius.
This is useful for increasing hair density, creating secondary strands around guides,
or achieving fuller grooms without manually adding more guides.

[External video (not downloaded or viewed)](https://video.blender.org/w/es5bkTNvRwrvUFdjuK1UvB)
## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Geometry**
The input geometry containing the original hair curves to duplicate.

**Amount**
The number of duplicates generated for each original curve.
Higher values increase hair density.

**Viewport Amount**
Defines the percentage of *Amount* used for viewport display.
Reducing this value improves performance in the viewport while keeping render results unaffected.

**Radius**
The maximum distance around each guide curve within which duplicates are placed.
Larger values spread the duplicates further apart.

**Distribution Shape**
Controls how duplicates are distributed within the radius, from the center to the outer edge.
Different shapes can produce uniform, clustered, or edge-biased distributions.

**Tip Roundness**
Adjusts the rounding of duplicate curves near their tips.
Higher values make the distribution more circular and natural toward the ends.

**Even Thickness**
When enabled, keeps an even density across the radius of duplicates.
When disabled, density may vary depending on the distribution pattern.

**Seed**
Sets the random seed for duplicate placement.
Changing this value alters the random arrangement of duplicates while maintaining the same parameters.

## Outputs

Section anchor. ^rst-44e71bb7d40a89ed

**Geometry**
The resulting geometry with duplicated hair curves.

**Guide Index**
An integer attribute storing the index of the original guide curve for each duplicate.
This can be used for further operations such as matching colors or following guide motion.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/generation/duplicate_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/generation/duplicate_hair_curves.html)
