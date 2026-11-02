---
title: "Curve Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/deform/curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Curve Modifier
Reference anchor: `bpy.types.CurveModifier`. ^rst-f796af9e82c703e7

# Curve Modifier

Section anchor. ^rst-f4b2430578d70a24

The *Curve* modifier provides a simple but efficient method of deforming a mesh along a curve object.

It works on a (global) dominant axis, X, Y, or Z.
This means that when you move your mesh in the dominant direction (by default, the X axis),
the mesh will traverse along the curve, as if it was a train following and deforming along rails.
Moving the mesh perpendicularly to this axis, the object will move closer or further away from the curve.

When you move the object beyond the curve's ends, the object will continue
to deform based on the direction vector at those ends.

**Note**
This modifier works in global space, in other words, the actual position of the geometry
relative to the curve is determinant to get a correct result.

Typically, you'll want your object's origin to be at the center of your geometry (not offset far away from it,
you can e.g. [Set Origin to Geometry](../../../scene_layout/object/origin.md#^rst-d71377cc5a722d12)).

And then you'll want to start with your object's origin at the same location as your curve object's origin
(you may use [snap tools](../../../scene_layout/object/editing/snap.md#^rst-8af830e2302713ba) for that...).

If the curve is 3D, the *Tilt* value of its control points will be used to twist the deformed object.
And the *Radius* property controls the size of the object as well.
Those options are in the *Shape* panel, under [Path/Curve-Deform](../../curves/properties/shape.md#^rst-4cb6cd470fb4b12d).

## Options

Section anchor. ^rst-9b9c67ba07710698

Reference anchor: `fig-modifier-curve-panel`. ^rst-9079e0a2aee17ced

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_curve_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Curve modifier.

**Curve Object**
The name of the curve object that will affect the deformed object.

**Deformation Axis**
This is the axis that the curve deforms along.

X/Y/Z/-X/-Y/-Z

**Vertex Group**
If set, restrict the effect to only the vertices in that vertex group.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be deformed by the modifier.

The setting reverses the weight values of the group.

## Example

Section anchor. ^rst-0c2134afaeaee99c

**Table — structured rows**
**Row 1**
**Column 1:**
Reference anchor: `fig-modifier-curve-edit`. ^rst-ff5774eb419300ef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_curve_example-edit-curve.png).
> Figure option: :width: 300px
Edit curve.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_curve_example-monkeyoncurve1.png).
> Figure option: :width: 300px
Monkey on a curve.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_curve_example-monkeyoncurve2.png).
> Figure option: :width: 300px
Monkey deformations.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/deform/curve.html)
