---
title: "Laplacian Deform Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/deform/laplacian_deform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/laplacian_deform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/laplacian_deform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Laplacian Deform Modifier
Reference anchor: `bpy.types.LaplacianDeformModifier`. ^rst-f54301258b43a338

# Laplacian Deform Modifier

Section anchor. ^rst-e5d21b42db151582

The *Laplacian Deform* modifier allows you to pose a mesh while preserving
geometric details of the surface.

The user defines a set of "anchor" vertices, and then moves some of them around.
The modifier keeps the rest of the anchor vertices in fixed positions and
calculates the optimal locations of all the remaining vertices to preserve the original geometric details.

This modifier captures the geometric details with the use of differential coordinates.
The differential coordinates capture the local geometric information, the curvature and
direction of a vertex based on its neighbors.

**Note**
You must define an *Anchors Vertex Group*. Without it the modifier does nothing.

## Options

Section anchor. ^rst-37dbefecc55f34b2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-deform_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Laplacian Deform modifier.

**Repeat**
How many iterations to do to improve the found solution.
The objective is to find the rotation of the differential coordinates
preserving the best possible geometric details.
Details are retained better if more iterations are used,
however, it will take longer to calculate.

**Table: Deform horse example — structured rows**
**Row 1**
**Column 1:**
[blend-file ](https://archive.blender.org/wiki/2015/uploads/a/a2/Apinzonf_Deform_Horse_example1.blend).

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-deform_cactus09.png).
> Figure option: :width: 130px
Original Model.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-deform_cactus-repeat1.png).
> Figure option: :width: 130px
Repeat: 1.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-deform_cactus-repeat2.png).
> Figure option: :width: 130px
Repeat: 2.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-deform_cactus-repeat5.png).
> Figure option: :width: 130px
Repeat: 5.

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-deform_horse-repeat0.jpg).
> Figure option: :width: 130px
Original Model.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-deform_horse-repeat1.jpg).
> Figure option: :width: 130px
Repeat: 1.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-deform_horse-repeat2.jpg).
> Figure option: :width: 130px
Repeat: 2.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-deform_horse-repeat10.jpg).
> Figure option: :width: 130px
Repeat: 10.

**Anchor Weights**
The group of vertices that the user will use to transform the model.
The weight of each vertex does not affect the behavior of the modifier,
the method only takes into account vertices with weight greater than 0.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be deformed by the modifier.

The setting reverses the weight values of the group.

**Bind**
The *Bind* button is what tells the *Laplacian Deform* modifier to actually capture the geometry details
of the object, so that altering the anchor vertices actually alters the shape of the deformed object.

**Unbind**
After binding the modifier, you may later decide to make changes to the *Anchors Vertex Group*.
To do so you will first need to *Unbind* the modifier before binding it again.

## Error Messages

Section anchor. ^rst-a1c6686836f4af9b

**Vertex group *group_name* is not valid**
This message is displayed when a user deletes the vertex group or changes its name.
**Vertices changed from X to Y**
This message is displayed when a user adds or deletes vertices to/from the mesh.
**Edges changed from X to Y**
This message is displayed when a user adds or deletes edges to/from the mesh.
**The system did not find a solution**
This message is displayed if the solver could not find a solution for the linear system.

**Note**
If the mesh is dense, with a number of vertices greater than 100,000,
then it is possible that the nonlinear optimization system will fail.

## History

Section anchor. ^rst-ba18391d28dcc85b

[Laplacian Surface Editing ](https://igl.ethz.ch/projects/Laplacian-mesh-processing/Laplacian-mesh-editing/laplacian-mesh-editing.pdf)
is a method developed by Olga Sorkine and others in 2004.
This method preserves geometric details as much as possible while the user makes editing operations.
This method uses [differential coordinates ](https://igl.ethz.ch/projects/Laplacian-mesh-processing/Laplacian-mesh-editing/diffcoords-editing.pdf)
corresponding to the difference between a vector and the weighted average
of its neighbors to represent the local geometric detail of the mesh.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_laplacian-deform_diagram-differential-coordinate.png).
> Figure option: :width: 369px
Differential Coordinate.

**See also**
- [Laplacian Surface Editing (Original paper) ](https://igl.ethz.ch/projects/Laplacian-mesh-processing/Laplacian-mesh-editing/laplacian-mesh-editing.pdf)
- [Differential Coordinates for Interactive Mesh Editing ](https://igl.ethz.ch/projects/Laplacian-mesh-processing/Laplacian-mesh-editing/diffcoords-editing.pdf)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/laplacian_deform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/deform/laplacian_deform.html)
