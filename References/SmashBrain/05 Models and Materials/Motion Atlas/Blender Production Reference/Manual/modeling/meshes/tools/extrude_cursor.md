---
title: "Extrude to Cursor"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/tools/extrude_cursor.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/extrude_cursor.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/extrude_cursor.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `tool-mesh-extrude_cursor`. ^rst-2e58b6dc6adfed70

# Extrude to Cursor

Section anchor. ^rst-ab3caba8a570d350

**UI reference**
:Mode:      Edit Mode
:Shortcut:  **Ctrl-RMB**
Interactively places new vertices with **Ctrl-RMB** at the mouse cursor position.

The most basic element, a vertex, can be added with a **Ctrl-RMB** click
when no other vertices are selected.
Because the camera space (computer screen) is two-dimensional,
Blender cannot determine all three vertex coordinates from a single mouse click,
so the new vertex is placed at the depth of the 3D cursor.

To create interconnected vertices, you can add a vertex and continuously make subsequent **Ctrl-RMB**
operations with the last vertex selected.
This will link the last selected vertex with the vertex created at the mouse position with an edge
(see Fig. [fig-mesh-basics-add-one-tool](extrude_cursor.md#^rst-b608b8831c9f538a)),
and will continuously create and connect new vertices if you continue repeating this operation.

Reference anchor: `fig-mesh-basics-add-one-tool`. ^rst-b608b8831c9f538a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_extrude-cursor_vertex.png).
Adding vertices one by one.

## Creating Faces

Section anchor. ^rst-f32db0ee18c6b909

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_extrude-cursor_quad.png).
Quad from an Edge with source automatically rotated.

If you have two vertices selected and already connected with an edge, **Ctrl-RMB** click
will create a planar face, also known as a quad. Blender will follow your mouse cursor
and will use the planar view from your viewport to create those quads.

For **Ctrl-RMB**, Blender will automatically rotate the last selected Edge (the source)
for the subsequent operations if you have at least one face created, dividing the angles created between
the newly created edge and the last two edges, creating a smooth angle between them. Blender will calculate
this angle using the last positive and negative position of the last X and Y coordinates
and the last connected unselected edge. If this angle exceeds a negative limit (following a quadrant rule)
between the recently created edge and the last two, Blender will wrap the faces.
But if you do not want Blender to rotate and smooth edges automatically when extruding from **Ctrl-RMB**,
you can also inhibit Blender from rotating sources using the shortcut **Shift-Ctrl-RMB**.
In this case, Blender will not rotate the source dividing the angle between those edges when creating a face.

If you have three or more vertices selected, and **Ctrl-RMB** click,
you will also create planar faces, but along the vertices selected, following the direction of the cursor.
This operation is similar to an extrude operation.

**Tip**
When adding objects with **Ctrl-RMB**, the extrusions of the selected elements,
being vertices, edges and faces with the **Ctrl-RMB**, are viewport dependent.
This means, once you change your viewport, for example, from top to left, bottom or right,
the extrusion direction will also follow your viewport and align the extrusions with your planar view.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/extrude_cursor.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/tools/extrude_cursor.html)
