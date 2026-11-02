---
title: "Simplify Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/generate/simplify.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/simplify.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/simplify.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Simplify Modifier
Reference anchor: `bpy.types.GreasePencilSimplifyModifier`. ^rst-5a50b8070c139ac7

# Simplify Modifier

Section anchor. ^rst-6c8e16a81053ab00

The *Simplify* modifier allows you to reduce the amount of points in the strokes.
The goal of this modifier is reduce points while maintaining the lines shape.

Apply the modifier can help to obtain a better performance (more FPS) while animating.

## Options

Section anchor. ^rst-3704ad8064961456

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_simplify_panel.png).
> Figure option: :align: center
The Simplify modifier.

**Mode**
Determines how to reduce points in the strokes.

**:Fixed:**
Deletes alternated points in the strokes, except the start and end points.

**Iterations**
Number of times to repeat the procedure.

**:Adaptive:**
Uses the RDP algorithm (Ramer-Douglas-Peucker algorithm) for points deletion.
The algorithm try to obtain a similar line shape with fewer points.

**Factor**
Controls the amount of recursively simplifications applied by the algorithm.

**:Sample:**
Recreates the stroke geometry with a predefined length between points.

**Length**
The distance between points on the recreated stroke.
Smaller values will require more points to recreate the stroke,
while larger values will result in fewer points needed to recreate the curve.

**Sharp Threshold**
Preserve corners that have sharper angle than this threshold.

**:Merge:**
Simplifies the strokes by merging points that are closer than a specified distance to each other.

**Distance**
Sets the distance threshold for merging points.

### Influence

Section anchor. ^rst-fd347383624d12d1

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

## Example

Section anchor. ^rst-45f792aa40521741

**Table: Fixed Mode sample. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_simplify_fixed-iterations-0.png).
> Figure option: :width: 130px
Original Model.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_simplify_fixed-iterations-1.png).
> Figure option: :width: 130px
Iteration: 1.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_simplify_fixed-iterations-2.png).
> Figure option: :width: 130px
Iteration: 2.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_simplify_fixed-iterations-3.png).
> Figure option: :width: 130px
Iteration: 3.

**Table: Adaptive Mode sample. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_simplify_adaptive-factor-0.png).
> Figure option: :width: 130px
Original Model.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_simplify_adaptive-factor-01.png).
> Figure option: :width: 130px
Factor: 0.1.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_simplify_adaptive-factor-02.png).
> Figure option: :width: 130px
Factor: 0.5.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_simplify_adaptive-factor-05.png).
> Figure option: :width: 130px
Factor: 1.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/simplify.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/generate/simplify.html)
