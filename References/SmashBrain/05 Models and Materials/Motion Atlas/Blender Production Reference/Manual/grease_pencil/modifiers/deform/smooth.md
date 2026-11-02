---
title: "Smooth Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/deform/smooth.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/smooth.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/smooth.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Smooth Modifier
Reference anchor: `bpy.types.GreasePencilSmoothModifier`. ^rst-df6a8b5f16650f43

# Smooth Modifier

Section anchor. ^rst-cd24fb08146ab389

The *Smooth* Modifier changes the value of one or more stroke/points properties like:
location, strength, thickness or UV texture position
trying to maintain similar values that make the line fluid and smoother.

## Options

Section anchor. ^rst-55abe5d995302860

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_deform_smooth_panel.png).
> Figure option: :align: right
Smooth Modifier.

**Affect**
Combination of stroke/points properties that will be affected by the smooth factor.

**:Position:**
Smooth affect the point location.
**:Strength:**
Smooth affect the point strength (opacity).
**:Thickness:**
Smooth affect the point thickness.
**:UV:**
Smooth affect the point UV rotation.

**Factor**
Strength of the smooth effect.

**Repeat**
The number of smoothing iterations, equivalent to executing the Smooth tool multiple times.
High values can reduce the animation performance (FPS).

**Keep Shape**
When enabled, the smoothing algorithm will try to maintain as close as possible the overall
shape of the original stroke.

**Smooth Ends**
Smooth the ends of the strokes.

### Influence

Section anchor. ^rst-a7c6139bd8cbc4d7

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/smooth.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/deform/smooth.html)
