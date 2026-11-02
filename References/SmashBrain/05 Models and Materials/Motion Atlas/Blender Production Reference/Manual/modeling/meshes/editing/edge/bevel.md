---
title: "Bevel"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/edge/bevel.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/bevel.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/bevel.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.bevel`. ^rst-dfcdea36c682e6af

Reference anchor: `tool-mesh-bevel`. ^rst-d04b35e9f0f23697

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/bevel.rst#L3).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/bevel.rst#L4).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/bevel.rst#L5).

# Bevel

Section anchor. ^rst-9cd900f4d725d337

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Bevel Vertices**, **Edge → Bevel Edges**
:Shortcut:  **Shift-Ctrl-B** (Bevel Vertices), **Ctrl-B** (Bevel Edges)
The *Bevel* tool smooths out corners and edges. This helps make objects look more realistic --
after all, nothing in real life is infinitely sharp.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_cubes.png).
Cubes without and with bevel.

**See also**
The [Bevel Modifier](../../../modifiers/generate/bevel.md) does this non-destructively.

## Usage

Section anchor. ^rst-89c5d118d8e9e082

Select one or more vertices, edges, or faces, then press either **Ctrl-B** to smooth both edges and
corners or **Shift-Ctrl-B** to smooth only corners. Move the mouse to increase the bevel radius
and roll the **Wheel** to set the density of the new geometry.
Finally, press **LMB**/**Return** to confirm or **RMB**/**Esc** to cancel.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_example-1.png).
Before beveling.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_example-2.png).
Increased bevel width.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_example-3.png).
Increased bevel segments.

## Options

Section anchor. ^rst-d8d8cce302d8c673

While the tool is active, the current settings are shown at the top of the 3D Viewport. Use the keyboard shortcuts
(also shown in the [status bar](../../../../interface/window_system/status_bar.md)) to select a setting, then move the
mouse or type a number to change it. When moving the mouse, hold **Shift** to change the value more slowly
for better precision, or **Ctrl** to snap to coarse increments.

After confirming with **LMB**, the settings can still be changed in the [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

**Affect **V****
**Vertices**
Bevel the selected vertices, leaving the edges unchanged.
**Edges**
Bevel the selected edges, as well as the vertices where three or more edges meet.

**Width Type **M****
The meaning of the *Width* setting. In the examples below, the *Width* is set to 50% for the
"Percent" *Width Type* and to 1.0 for the other types.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_width-type-original.png).
Before beveling

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_width-type-offset.png).
Offset

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_width-type-width.png).
Width

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_width-type-depth.png).
Depth

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_width-type-percent.png).
Percent

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_width-type-absolute.png).
Absolute

**Width **A****
The size/radius of the bevel. The precise meaning depends on the *Width Type*.

**Note**
When multiple edges are beveled at the same time,
it is sometimes impossible to make the width match the above definition on all edges simultaneously.
Bevel tries to compromise in such cases.
Sometimes turning off *Loop Slide* (see below) can make it easier for Bevel to make the widths as specified.

**Segments **S****
The density of the new geometry. Higher values will give a smoother result.

While the tool is active, this setting can be changed with **Wheel** even if it is not selected.

**Profile Shape **P****
A number between 0 and 1 that controls the shape of the profile (side view of each beveled edge).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_profile-shape.png).
If *Miter Outer* or *Miter Inner* is set to *Arc*, this also controls the shape of the miters.

**Material Index**
The 0-based index of the [material slot](../../../../render/materials/assignment.md#^rst-4e7d3faf2c55032c) to assign to the newly created faces.
If set to -1, the new faces inherit the materials of their neighbors.

**Harden Normals **H****
When enabled, assigns [custom split normals](../../structure.md#^rst-16b24155fe7ed35b) to the newly created
faces to make them appear [smoothly shaded](../../../../scene_layout/object/editing/shading.md#^rst-00db34d9826fe1c6) without affecting the
rest of the mesh.

**Clamp Overlap **C****
Prevents beveled edges from overshooting past the end of their neighboring faces.

**Loop Slide**
Whether the new inner edges should be perpendicular to the beveled edge or match the direction
of the existing inner edges.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_loop-slide-before.png).
Before beveling.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_loop-slide-off.png).
Loop Slide off.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_loop-slide-on.png).
Loop Slide on.

**Mark**
**Seams **U****
When beveling three or more edges that share a vertex, and two of those edges
are marked as [UV Seams](../../uv/unwrapping/seams.md),
the new edges between them will also be marked as Seams.
**Sharp **K****
Same as *Mark Seams*, but for [Sharp](edge_data.md#^rst-c489de310315e868) edges.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_mark-seams-before.png).
Before beveling.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_mark-seams-off.png).
Mark Seams off.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_mark-seams-on.png).
Mark Seams on.

**Miter Outer **O****
When beveling three or more edges connected to the same vertex, and two of those edges
form a corner of more than 180° on the side where there are faces, the *Outer Miter*
determines if any extra geometry is created in that corner to avoid pinching.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_miter-2.png).
Sharp outer miter (no extra geometry).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_miter-3.png).
Patch outer miter.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_miter-4.png).
Arc outer miter.

**(Miter) Inner **I****
When beveling two or more edges connected to the same vertex, and there are edges that form a
corner of less than 180° on the side where there are faces, the *Inner Miter* determines if
any extra geometry is created in those corners.

**Table — structured rows**
Table option: :widths: 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_miter-5.png).
Sharp inner miter (no extra geometry).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_miter-6.png).
Arc inner miter.

**Spread**
The size of the *Inner Miter* when set to *Arc*. This also affects the *Outer Miter*.

**Intersection Type **N****
The type of geometry to generate at points where three or more beveled edges meet.

**:Grid Fill:**
Fill the space between the edges with geometry that smoothly connects them.
**:Cutoff:**
Cap off each edge with a flat face.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_vmesh-1.png).
Grid fill.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_vmesh-2.png).
Cutoff.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bevel_vmesh-3.png).
Cutoff with a center face.

**Face Strength**
Whether to apply a *Face Strength* to the faces involved in the bevel.
This can be used in conjunction with
a [Weight Normals Modifier](../../../modifiers/normals/weighted_normal.md)
(with the *Face Influence* option checked).

**:None:**
Do not set face strength.
**:New:**
Set the face strength of new faces along edges to *Medium*,
and the face strength of new faces at vertices to *Weak*.
**:Affected:**
In addition to those set for the *New* case,
also set the faces adjacent to new faces to have strength *Strong*.
**:All:**
In addition to those set for the *Affected* option,
also set all the rest of the faces of the model to have strength *Strong*.

**Profile Type **Z****
Determines the flow of the edges that are generated along each beveled edge.

**Superellipse**
Use an auto-generated profile based on the *Profile Shape* setting.

**Custom**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_bevel_profile-widget.png).
> Figure option: :align: right
> Figure option: :width: 300px
The custom profile widget.

Use a custom profile as defined in the [ui-curve-widget](../../../../interface/controls/templates/curve.md#^rst-ead66f21540f0584) in the Adjust Last Operation
panel. The curve is a side view of a bevel between two faces that meet at a right angle;
the darkened area represents the inside of the mesh.

**Presets**
The *Support Loops* and *Steps* presets are built dynamically depending on
the number of bevel *Segments*. If the number of segments is changed,
the preset will have to be re-applied.

**Sample Straight Edges**
Whether to sample the profile in the middle of perfectly straight curve segments
(lines between two control points with the *Vector* [handle type](../../../../interface/controls/templates/curve.md#^rst-5dcd57f6d6f5d843)).
This is disabled by default, as it's normally enough to sample the profile at the control
points themselves.

**Sample Even Lengths**
By default, each profile segment (piece between two control points) receives the
same number of sample points. By enabling this option, the sample points are instead
distributed evenly along the whole length of the profile.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/bevel.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/edge/bevel.html)
