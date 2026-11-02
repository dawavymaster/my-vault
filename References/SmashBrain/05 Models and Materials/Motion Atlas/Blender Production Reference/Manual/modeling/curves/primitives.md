---
title: "Curve Primitives"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves/primitives.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/primitives.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/primitives.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.ops.curve.primitive*add`. ^rst-0c258f9ac3f7004e

# Curve Primitives

Section anchor. ^rst-f78ec620456b6e24

**UI reference**
:Mode:      Object Mode and Edit Mode
:Menu:      **Add → Curve**
:Shortcut:  **Shift-A**
**See also**
When adding curves there are some common options like other [Objects](../../scene_layout/object/types.md#^rst-8dbaad80df5c1a4c).

**Note**
Eventually all the primitive curves will be replaced to use the same curve system used for hair curves.
Until this is done, their features will diverge.

They can be converted interchangeably to access the full range of edit and sculpting functionalities.

In Object/Edit Mode, the *Add Curve* menu, provides a few different curve primitives:

## Bézier Curve

Section anchor. ^rst-8392f7ccd4ec8c4a

Adds an open 2D Bézier curve with two control points.

## Bézier Circle

Section anchor. ^rst-d2c4949f8e5b5a8c

Adds a closed, circle-shaped 2D Bézier curve (made of four control points).

## NURBS Curve

Section anchor. ^rst-dfe93d7e71805b7c

Adds an open 2D [NURBS](../../glossary/index.md#^rst-3e249c323c42a7b9) curve, with four control points, with *Uniform* knots.

## NURBS Circle

Section anchor. ^rst-89f9cc27a0c9582f

Adds a closed, circle-shaped 2D [NURBS](../../glossary/index.md#^rst-3e249c323c42a7b9) curve (made of eight control points).

## Path

Section anchor. ^rst-db94dd4394de2f75

Adds a [NURBS](../../glossary/index.md#^rst-3e249c323c42a7b9) open 3D curve made of five aligned control points,
with *Endpoint* knots and the *Curve Path* setting enabled.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/primitives.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves/primitives.html)
