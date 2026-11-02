---
title: "Selection & Visibility"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/selection_visibility.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/selection_visibility.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/selection_visibility.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Selection & Visibility

Section anchor. ^rst-a1ce35f90ccafd29

## Selection Masking

Section anchor. ^rst-2105838d1e8750ae

If you have a complex mesh, it is sometimes not easy to paint on the intended vertices.
Suppose you only want to paint on a small area of the Mesh and keep the rest untouched.
This is where "selection masking" comes into play. When this mode is enabled,
a brush will only paint on the selected vertices or faces.
The option is available from the header of the 3D Viewport
(see icons surrounded by the yellow frame):

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_introduction_select.webp).
You can choose between *Face Selection masking* (left button), *Vertex
selection masking* (middle button), and *Bone selection* (right button). The
latter is only available when the mesh has an Armature modifier.

Selection masking has some advantages over the default paint mode:

- The original mesh edges are shown, even when modifiers are active.
- You can select and deselect faces instead without the need to switch to Edit Mode.

Reference anchor: `bpy._paint.vert_select_loop`. ^rst-168463178994a568

### Details About Selecting

Section anchor. ^rst-08e1dc24da6ad166

The following standard selection operations are supported:

- **Alt-LMB** -- Single faces
- **Shift-Alt-LMB** -- Select more or remove them from the selection.
- **A** -- All faces, **A A** to deselect.
- **B** -- Box selection.
- **C** -- Circle select with brush.
- **Ctrl-I** -- Invert selection.
- **L** -- Pick linked (under the mouse cursor).
- **Ctrl-L** -- Select linked.
- **Ctrl-NumpadPlus** -- Extend Selection
- **Ctrl-NumpadMinus** -- Shrink Selection
- **Alt-LMB** -- Vertex Loop Select

### Vertex Selection Masking

Section anchor. ^rst-1759a539d7b216e3

**UI reference**
:Mode:      Vertex and Weight Paint Modes
:Header:    **Vertex Selection**
:Shortcut:  **2**
In this mode you can select one or more vertices and then paint only on the selection.
All unselected vertices are protected from unintentional changes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_introduction_vertex-select.png).
Vertex Selection masking.

Reference anchor: `bpy.types.Mesh.use_paint_mask`. ^rst-f542b1f15020aa28

### Face Selection Masking

Section anchor. ^rst-03a6431e2b42d553

**UI reference**
:Mode:      Texture, Vertex, and Weight Paint Modes
:Header:    **Paint Mask**
:Shortcut:  **1**
The *Face Selection Masking* allows you to select faces and limit the paint
tool to those faces, very similar to Vertex selection masking.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_introduction_face-select.png).
Face Selection masking.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/selection_visibility.rst#L83).

Reference anchor: `bpy.ops.paint.face_vert_reveal`. ^rst-b61767ceb78b3a00

Reference anchor: `bpy.ops.paint.face_select_hide`. ^rst-3a8a6d695f5c5fcf

### Hide/Unhide Faces

Section anchor. ^rst-8bf79ac200e0ff75

**UI reference**
:Mode:      Texture, Vertex Paint, and Weight Paint Modes
:Menu:      **Select → Reveal Hidden**,
**Select → Hide Selected**,
**Select → Hide Unselected**
- :Shortcut:  **Alt-H**, **H**, **Shift-H**

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_introduction_face-select-hidden.png).
Hidden faces.

Faces can be temporarily hidden to limit painting to only the visible parts of the mesh.
Hidden faces cannot be painted or selected until they are revealed again.
This can be useful for isolating specific regions of a mesh while painting.

- **H** -- Hide the currently selected faces.
- **Shift-H** -- Hide all unselected faces, isolating the current selection.
- **Alt-H** -- Reveal all hidden faces.

### Hide/Unhide Vertices

Section anchor. ^rst-6b1c69a1b0e5433d

You cannot specifically hide only selected faces in vertex mask selection mode.
However, the selection is converted when switching selection modes.
So a common trick is to:

1. Switch to Face selection mask mode to have the selection converted to faces.
1. Refine your selection next or just hide the faces.
1. Switch back to Vertex Selection mask mode.

Hiding faces will make sure that vertices that belong to visible faces remain visible.

Reference anchor: `clipping_region`. ^rst-290599a5ada8e645

### The Clipping Region

Section anchor. ^rst-cf49e1992b49856e

To constrain the paint area further you can use the *Clipping Region*.
Press **Alt-B** and **LMB**-drag a rectangular area.
The selected area will be "cut out" as the area of interest.
The rest of the 3D Viewport gets hidden.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_introduction_border-select.png).
The Clipping Region is used to select interesting parts for local painting.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/selection_visibility.rst#L141).

You make the entire mesh visible again by pressing **Alt-B** a second time.

All paint tools that use the view respect this clipping, including box select, and of course brush strokes.

There are two helpful reminders that a Clipping Region is used:

1. The clipping region is drawn as a gray box in the 3D Viewport
1. The Text Info overlay will state that the perspective is "Clipped"

Reference anchor: `bpy.ops.paint.vert_select_linked`. ^rst-3e4465dade2da3da

## Select Linked

Section anchor. ^rst-28804c0d8398331a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Linked → Linked**
:Shortcut:  **Ctrl-L**, **Shift-L**
Select geometry connected to already selected elements.
This is often useful when a mesh has disconnected, overlapping parts,
where isolating it any other way would be tedious.
Pressing **Shift-L** will deselect linked any linked elements.

With **L** you can also select connected geometry directly under the cursor.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/selection_visibility.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/selection_visibility.html)
