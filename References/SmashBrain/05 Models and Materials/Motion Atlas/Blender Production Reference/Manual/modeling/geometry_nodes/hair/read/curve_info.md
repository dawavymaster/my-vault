---
title: "Curve Info"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/read/curve_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/read/curve_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/read/curve_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Curve Info
# Curve Info

Section anchor. ^rst-b2dbb094067e5b9d

The *Curve Info* node provides per-curve attributes describing the identity,
geometry, and relationships of each curve in a hair or curve system.
It is often used in procedural grooming and deformation setups to drive
randomization, orientation, or effects that depend on each curve's properties.

[External video (not downloaded or viewed)](https://video.blender.org/w/2tqKoeqhj6dbwMzHeEd9yQ)
## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

This node has no inputs.

## Outputs

Section anchor. ^rst-8b4bc1719661caac

**Curve Index**
The index of each curve within the geometry component.
This can be used for deterministic indexing or pattern generation.

**Curve ID**
A stable unique ID for each curve.
Unlike *Curve Index*, this value remains consistent even if curves are added or removed.

**Length**
The total length of each curve, measured along its evaluated spline.
Useful for scaling effects or adjusting deformation strength based on hair length.

**Direction**
A normalized vector pointing from the root toward the tip of each curve.
This represents the overall direction of the curve and can be used for
orienting instances or driving direction-dependent effects.

**Random**
A random vector assigned per curve, based on the *Curve ID*.
It provides consistent randomization between evaluations, allowing for
reproducible but varied results across curves.

**Surface UV**
The UV coordinates on the surface mesh where each curve is attached.
This is typically used for sampling textures, transferring color data,
or controlling procedural effects based on surface location.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/read/curve_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/read/curve_info.html)
