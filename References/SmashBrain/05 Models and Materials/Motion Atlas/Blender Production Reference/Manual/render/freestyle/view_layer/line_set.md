---
title: "Line Set"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/view_layer/line_set.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_set.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_set.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.Linesets`. ^rst-bd87e57e081b78b4

Reference anchor: `bpy.types.FreestyleLineSet`. ^rst-1cc662c529592e03

# Line Set

Section anchor. ^rst-cb69040af943621e

**UI reference**
:Panel:     **Properties → View Layer → Freestyle Line Set**
A line set selects, among the lines (edges) detected by Freestyle,
which ones will be rendered using its attached
[line style](line_style/index.md), through various methods.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_panel.png).
Freestyle Line Set panel.

Reference anchor: `bpy.types.FreestyleLineSet.select_by_image_border`. ^rst-424d9cf95400456d

**Select By**
**Image Border**
Causes Freestyle to only take geometry within the image border into consideration for line calculation.
This reduces render times but increases continuity problems when geometry is moved out of and
into camera view.

## Visibility

Section anchor. ^rst-53122a2f51cd4a5f

Reference anchor: `bpy.types.FreestyleLineSet.visibility`. ^rst-6a3bbe8c4355fb9b

**Type**
Determine how to use visibility for feature edge selection.

**:Visible:**
Only lines occluded by no surfaces are rendered.
**:Hidden:**
Lines occluded by at least one surface are rendered.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_visibility-hidden-edges.png).
> Figure option: :align: center
> Figure option: :width: 60%
Proof of concept of visible and hidden edges by LightBWK
([blend-file ](https://archive.blender.org/wiki/2015/index.php/File:HiddenCreaseEdgeMark.zip)).

**:Quantitative Invisibility:**
Lines occluded by a number of surfaces in the given range are rendered.

Reference anchor: `bpy.types.FreestyleLineSet.qi_start`. ^rst-4e4169158ff33273

Reference anchor: `bpy.types.FreestyleLineSet.qi_end`. ^rst-a0311322aa01fcdf

**Start, End**
Min/max number of occluding surfaces for a line to be rendered.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_visibility-qi-range.png).
> Figure option: :align: center
> Figure option: :width: 60%
QI Range proof of concept demo, Start: 3, End: 7, by LightBWK
([blend-file ](https://archive.blender.org/wiki/2015/index.php/File:QI-Range.zip)).

Reference anchor: `bpy.types.FreestyleLineSet.exclude`. ^rst-da06b2cf4aa6261e

Reference anchor: `bpy.types.FreestyleLineSet.select_by_edge_types`. ^rst-53ce2a619be1b66c

## Edge Types

Section anchor. ^rst-15f0d65fa06eec5b

Edge types are basic algorithms for the selection of lines from geometry.
When using the parameter editor you have to choose at least one edge type in order to get a render output,
but several edge types can be combined in one line set.
Edge types can also be excluded from calculation by pressing the *X* next to them.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_edge-types-basic.png).
> Figure option: :align: center
> Figure option: :width: 60%
Examples of some basic edge types:
Silhouette (green), Crease (black), Border (blue) and Edge Marks (red)
([blend-file ](https://archive.blender.org/wiki/2015/index.php/File:EdgeType.zip) by LightBWK).

Reference anchor: `bpy.types.FreestyleLineSet.select_silhouette`. ^rst-dafef1be625382db

**Type**
**Silhouette**
Draws silhouettes around your closed objects by rendering lines where the surface normal transitions between
pointing toward and away from the camera. It is often good for organic objects (like Suzanne & Sphere),
and bad for sharp edges, like a box. It cannot render open mesh objects like open cylinders and flat planes.

Reference anchor: `bpy.types.FreestyleLineSet.select_crease`. ^rst-bf1673904eb393ca

**Crease**
Shows only edges whose adjacent faces form an angle sharper than the defined view map's *Crease Angle*.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_edge-types-crease.png).
> Figure option: :align: center
> Figure option: :width: 60%
Crease Angle proof of concept for 121° by LightBWK
([blend-file ](https://archive.blender.org/wiki/2015/index.php/File:CreaseAngle.zip)).

Reference anchor: `bpy.types.FreestyleLineSet.select_border`. ^rst-47f5a57d33f1fe66

**Border**
Border shows open mesh edges, i.e. edges that belong to only one face. An open cylinder has open edges at
the top and bottom, and a plane is open all around. Suzanne's eye socket is an open edge.

Reference anchor: `bpy.types.FreestyleLineSet.select_edge_mark`. ^rst-bc9a119e28020141

**Edge Mark**
Renders marked edges. See [Edge Marks](line_set.md#^rst-c2b7acb42499e9f7) for details.

Reference anchor: `bpy.types.FreestyleLineSet.select_contour`. ^rst-5737f33acddc27a1

**Contour**
Draws lines around each object, separating it from other objects behind it, or the scene background.

Reference anchor: `bpy.types.FreestyleLineSet.select_external_contour`. ^rst-ee484222d6430aa4

**External Contour**
Draws lines around all objects, separating them from the scene background, but not each other.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_edge-types-contour.png).
> Figure option: :align: center
> Figure option: :width: 60%
Left pair: Contour; Right pair: External Contour.

Reference anchor: `bpy.types.FreestyleLineSet.select_material_boundary`. ^rst-ac9bae6e74fcb8f6

**Material Boundary**
Draws lines where two materials meet on the same object.

Reference anchor: `bpy.types.FreestyleLineSet.select_suggestive_contour`. ^rst-422993e43e5e0ed4

**Suggestive Contour**
Draws some lines which would form the *Silhouette* of the mesh if the view point was shifted.
Depends on your view map settings for *Kr Derivative Epsilon* and *Sphere Radius*
(further information: [File:Manual-2.6-Render-Freestyle-PrincetownLinestyle.pdf ](https://archive.blender.org/wiki/2015/index.php/File:Manual-2.6-Render-Freestyle-PrincetownLinestyle.pdf)).

Reference anchor: `bpy.types.FreestyleLineSet.select_ridge_valley`. ^rst-1faecdd1e7749079

**Ridge & Valley**
Draws lines marking crests of ridges and valleys, i.e. places where the surface curvature is at
its minimum or maximum. Depends on your *Sphere Radius* view map settings.

Reference anchor: `freestyle-edge-marks`. ^rst-5c5278d78e390db4

### Edge Marks

Section anchor. ^rst-c2b7acb42499e9f7

In Edit Mode you can mark "Freestyle Edges" in the same manner
you can mark "Seams" for UV unwrapping or "Sharp" for edge split.
These marked edges are available to render when you select *Edge Mark*.

Internally, edge marks are stored as the `freestyle_edge`
[attribute](../../../modeling/geometry_nodes/attributes_reference.md).

Marking edges is done as follows:

1. Select the mesh object and enter *Edit Mode*.
1. Select the edges you want to be marked.
1. Press **Ctrl-E** and select *Mark Freestyle Edge*.

Edge marks are useful when you want to draw lines along particular mesh edges.
The examples below explain the use of edge marks.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_edge-marks-mark-freestyle-edge.png).
> Figure option: :align: center
> Figure option: :width: 60%
Marking Freestyle Edges in Edit Mode; the edge marks are highlighted in green.

With *Edge Marks* enabled, the previously-marked lines are always rendered.
You can see the black contour lines and the blue lines that are made with edge marks.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_edge-marks-example-1.png).
Render without Edge Marks.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_edge-marks-example-2.png).
Render with Edge Marks enabled.

What are edge marks good for?

- When you need to render marks on an almost-flat plane, when other edge types cannot detect any line.
- When you want full control of edge rendering. Often used for edges of squarish shapes.
- Mark the whole base mesh to be rendered for base mesh preview.

What are edge marks not good for?

- Round outer edges (use instead *Contour/External Contour/Silhouette*).

Reference anchor: `bpy.types.FreestyleLineSet.select_by_face_marks`. ^rst-61219d1a0ca81d49

Reference anchor: `freestyle-face-marks`. ^rst-75ffa02076af297f

## Face Marks

Section anchor. ^rst-ee64ed9a71ed0a25

Face marks are useful for removing lines from certain areas of a mesh.

Internally, face marks are stored as the `freestyle_face`
[attribute](../../../modeling/geometry_nodes/attributes_reference.md).

Marking faces is done as follows:

1. Select a mesh object and enter *Edit Mode*.
1. Select the faces you want to be marked.
1. Press **Ctrl-F** and select **Face Data → Mark Freestyle Face**.

In this example, two faces of the default cube are marked like the image on the left.
On the right is a render without face marks activated.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_face-marks-example-1.png).
Marked faces (Edit Mode).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_face-marks-example-2.png).
Render output.

The line selection can be controlled via inclusion and faces options:

Reference anchor: `bpy.types.FreestyleLineSet.face_mark_negation`. ^rst-2765cd19826f7625

**Negation**
Whether to include or exclude edges matching defined face mark conditions from the line set.

Reference anchor: `bpy.types.FreestyleLineSet.face_mark_condition`. ^rst-e23230648e17ce76

**Condition**
**:One Face:**
(De)select all edges which have one or both neighbor faces marked.
**:Both Faces:**
(De)select all edges which have both of their neighbor faces marked.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_face-marks-example-3.png).
Inclusive, One Face.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_face-marks-example-4.png).
Inclusive, Both Faces.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_face-marks-example-5.png).
Exclusive, One Face.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-set_face-marks-example-6.png).
Exclusive, Both Faces.

Reference anchor: `bpy.types.FreestyleLineSet.select_by_collection`. ^rst-572efbe25a5dfc23

## Collection

Section anchor. ^rst-69e7489c2e763b67

Include or exclude objects for line calculation,
based on their belonging to a [Collection](../../../scene_layout/collections/index.md).

Reference anchor: `bpy.types.FreestyleLineSet.collection`. ^rst-4220e28462f7a028

**Line Set Collection**
The name of the object collection to use.

Reference anchor: `bpy.types.FreestyleLineSet.collection_negation`. ^rst-2589ff38834e8244

**Negation**
Whether to include or exclude lines from those objects in this line set.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_set.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/view_layer/line_set.html)
