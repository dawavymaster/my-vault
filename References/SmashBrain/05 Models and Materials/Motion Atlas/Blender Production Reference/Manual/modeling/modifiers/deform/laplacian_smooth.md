---
title: "Smooth Laplacian Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/deform/laplacian_smooth.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/laplacian_smooth.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/laplacian_smooth.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Smooth Laplacian Modifier
Reference anchor: `bpy.types.LaplacianSmoothModifier`. ^rst-e7e803ccb5df58eb

# Smooth Laplacian Modifier

Section anchor. ^rst-f3c74e91a510c452

The *Smooth Laplacian* modifier allows you to reduce noise on a mesh's surface with minimal changes to its shape.

It can also exaggerate the shape using a negative *Factor*.

The *Smooth Laplacian* is useful for objects that have been reconstructed from
the real world and contain undesirable noise. It removes noise while still
preserving desirable geometry as well as the shape of the original model.

This modifier is based on a curvature flow *Laplace Beltrami* operator in a diffusion equation.

**Hint**
Meshes with a great number of vertices, more than ten thousand (10,000),
may take several minutes for processing. You can use small portions of the mesh for testing
before executing the modifier on the entire model.

## Options

Section anchor. ^rst-a9237cc17d1cd679

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Smooth Laplacian modifier.

**Repeat**
Repetitions allow you to run the smoothing operation multiple times.
Each repetition causes the flow curvature of the mesh to be recalculated again,
and as a result it removes more noise with every new iteration using a small *Factor* < 1.0.

When on 0, no smoothing is done.

**Note**
More repetitions will take longer to calculate.
So beware of doing so on meshes with a large number of vertices.

**Table: With a factor of 0.5. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_repeat0.jpg).
> Figure option: :width: 130px
Repeat: 0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_repeat1.jpg).
> Figure option: :width: 130px
Repeat: 1.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_repeat5.jpg).
> Figure option: :width: 130px
Repeat: 5.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_repeat10.jpg).
> Figure option: :width: 130px
Repeat: 10.

**Table: With a factor of 2.0. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-axis.png).
> Figure option: :width: 130px
Repeat: 0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-repeat1.png).
> Figure option: :width: 130px
Repeat: 1.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-repeat5.png).
> Figure option: :width: 130px
Repeat: 5.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-repeat10.png).
> Figure option: :width: 130px
Repeat: 10.

**Table: With a factor of -0.5. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_camel-repeat0.jpg).
> Figure option: :width: 130px
Repeat: 0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_camel-repeat1.jpg).
> Figure option: :width: 130px
Repeat: 1.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_camel-repeat5.jpg).
> Figure option: :width: 130px
Repeat: 5.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_camel-repeat10.jpg).
> Figure option: :width: 130px
Repeat: 10.

**Axis**
Toggle buttons to enable/disable deforming vertices in the X, Y and/or Z axes directions.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-axis.png).
> Figure option: :width: 130px
X, Y, Z: Unselected.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-axis-xyz.jpg).
> Figure option: :width: 130px
X, Y, Z: Selected.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-axis-xy.jpg).
> Figure option: :width: 130px
X, Z: Selected.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-axis-x.png).
> Figure option: :width: 130px
X: Selected.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_t-axis.png).
> Figure option: :width: 130px
X, Y, Z: Unselected.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_t-axis-xyz.jpg).
> Figure option: :width: 130px
X, Y, Z: Selected.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_t-axis-xy.jpg).
> Figure option: :width: 130px
X, Z: Selected.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_t-axis-x.png).
> Figure option: :width: 130px
X: Selected.

**Lambda Factor**
Controls the amount of displacement of every vertex along the flow curvature.

  - Using a small *Factor*, you can remove noise from the shape without affecting desirable geometry.
  - Using a large *Factor*, you get smoothed versions of the shape at the cost of fine geometry details.
  - Using a negative *Factor*, you can enhance the shape, preserving desirable geometry.
  - When the *Factor* is negative, multiple iterations can magnify the noise.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_repeat0.jpg).
> Figure option: :width: 130px
Factor: 0.0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_lambda0-5.jpg).
> Figure option: :width: 130px
Factor: 0.5.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_lambda.jpg).
> Figure option: :width: 130px
Factor: 2.5.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_lambda5-0.jpg).
> Figure option: :width: 130px
Factor: 5.0.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-lambda0-0.png).
> Figure option: :width: 130px
Factor: 0.0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-lambda1-0.jpg).
> Figure option: :width: 130px
Factor: 1.0.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-lambda10-0.jpg).
> Figure option: :width: 130px
Factor: 10.0.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-lambda50-0.jpg).
> Figure option: :width: 130px
Factor: 50.0.

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_camel-repeat0.jpg).
> Figure option: :width: 130px
Factor: 0.0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_camel-lambda20-0.jpg).
> Figure option: :width: 130px
Factor: -20.0.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_camel-lambda50-0.jpg).
> Figure option: :width: 130px
Factor: -50.0.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_camel-lambda300-0.jpg).
> Figure option: :width: 130px
Factor: -300.0.

**Lambda Border**
Since there is no way to calculate the curvature flow on border edges, they must be controlled separately.
Border edges are smoothed using a much simpler method, using this property to control the influence.

Positive values will smooth the vertex positions,
while negative values will "enhance" them by transforming them in the opposite direction.

**Table: With a factor of 2.5. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_border0-0.jpg).
> Figure option: :width: 130px
Border: 0.0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_border1-0.jpg).
> Figure option: :width: 130px
Border: 1.0.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_border.jpg).
> Figure option: :width: 130px
Border: 2.5.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_border10-0.jpg).
> Figure option: :width: 130px
Border: 10.0.

**Table: With a factor of 20.0. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-border0-0.jpg).
> Figure option: :width: 130px
Border: 0.0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-border1-0.jpg).
> Figure option: :width: 130px
Border: 1.0.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-border5-0.jpg).
> Figure option: :width: 130px
Border: 5.0.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-border20-0.jpg).
> Figure option: :width: 130px
Border: 20.0.

**Table: With a factor of -30.0. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cup-0-0.jpg).
> Figure option: :width: 130px
Border: 0.0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cup-20-0.jpg).
> Figure option: :width: 130px
Border: -20.0.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cup-50-0.jpg).
> Figure option: :width: 130px
Border: -50.0.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cup-200-0.jpg).
> Figure option: :width: 130px
Border: -200.0.

**Preserve Volume**
The smoothing process can produce shrinkage.
That is significant for large *Factor* or large *Repeat* values.
You can use that option to reduce that effect.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-volume-false.png).
> Figure option: :width: 130px
Off.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-volume-true.jpg).
> Figure option: :width: 130px
On.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-volume2-false.jpg).
> Figure option: :width: 130px
Off.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_cube-volume2-true.jpg).
> Figure option: :width: 130px
On.

**Normalized**
When enabled, the results will depend on face sizes. When disabled, geometry spikes may occur.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_monkey-normalized0.jpg).
> Figure option: :width: 130px
Original Geometry.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_monkey-normalized1.jpg).
> Figure option: :width: 130px
On.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_monkey-normalized2.jpg).
> Figure option: :width: 130px
Off.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_monkey-normalized3.jpg).
> Figure option: :width: 130px
Off, High Factor.

**Vertex Group**
A vertex group name, to constrain the effect to a group of vertices only.
Allows for selective, real-time smoothing or enhancing, by painting vertex weights.

**Table — structured rows**
Table option: :header-rows: 1
**Row 1**
**Column 1:**
Original Geometry
**Column 2:**
No Group Chosen
**Column 3:**
Vertex Weights
**Column 4:**
Result
**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_repeat0.jpg).
> Figure option: :width: 130px
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_lambda.jpg).
> Figure option: :width: 130px
**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_femme-paint.jpg).
> Figure option: :width: 130px
**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_femme-wgroup.jpg).
> Figure option: :width: 130px
**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_t-axis.png).
> Figure option: :width: 130px
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_t-axis-xyz.jpg).
> Figure option: :width: 130px
**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_t-paint.jpg).
> Figure option: :width: 130px
**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_t-wgroup.png).
> Figure option: :width: 130px
**Row 4**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_camel-repeat0.jpg).
> Figure option: :width: 130px
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_camel-vertex1.jpg).
> Figure option: :width: 130px
**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_camel-vertex2.jpg).
> Figure option: :width: 130px
**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_camel-vertex3.jpg).
> Figure option: :width: 130px
**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be deformed by the modifier.

The setting reverses the weight values of the group.

## Examples

Section anchor. ^rst-fd68b9c3310411b5

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_repeat0.jpg).
> Figure option: :width: 200px
Femme front view
[blend-file ](https://archive.blender.org/wiki/2015/uploads/8/8f/Apinzonf_GSOC_2012_Media_femme_front.blend).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_border0-0.jpg).
> Figure option: :width: 200px
Femme side view
[blend-file ](https://archive.blender.org/wiki/2015/uploads/4/47/Apinzonf_GSOC_2012_Media_femme_side.blend).

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_t-wgroup.png).
> Figure option: :width: 200px
Cube smooth
[blend-file ](https://archive.blender.org/wiki/2015/uploads/5/54/Apinzonf_GSOC_2012_Media_cube_smooth.blend).

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-smooth_camel-repeat0.jpg).
> Figure option: :width: 200px
Shape enhanced
[blend-file ](https://archive.blender.org/wiki/2015/uploads/4/44/Apinzonf_Shape_Enhanced_camel.blend).

**See also**
[Smooth Modifier](smooth.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/laplacian_smooth.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/deform/laplacian_smooth.html)
