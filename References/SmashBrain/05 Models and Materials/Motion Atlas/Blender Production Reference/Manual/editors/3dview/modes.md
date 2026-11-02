---
title: "Object Modes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/modes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/modes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/modes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.ops.object.mode_set`. ^rst-2c7859880f5fb217

# Object Modes

Section anchor. ^rst-c875b9af5dc54128

Reference anchor: `fig-view3d-mode-select`. ^rst-5943473c71750eb3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_modes_menu.png).
> Figure option: :align: right
The Mode select menu.

Modes allow editing different aspects of objects. While Object Mode allows
you to position/rotate/scale them, Edit Mode allows changing their geometry,
Pose Mode allows posing them, and so on.

You can change the current mode using the *Mode* selector in the 3D Viewport header.
Which modes are available depends on the object's type. The complete list
is shown below.

Apart from using the selector, you can also press **Ctrl-Tab** to bring up
a pie menu around the cursor for faster access. (If the selected object is an
[Armature](../../animation/armatures/introduction.md), this shortcut will instead
switch between Object Mode and Pose Mode.)

Pressing **Tab** will toggle Edit Mode for objects that support it.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/modes.rst#L31).

Modes can affect many things in Blender:

- Each mode changes the header and Toolbar to show its own unique set of menus and tools.
This also means it affects the available keyboard shortcuts.
- Modes can completely change the look of the viewport. For example, Weight Paint mode
will shade the object to show its vertex weights, which are not normally visible.
- Modes can affect other editors. For example, the [UV Editor](../uv/introduction.md)
can only be used if the 3D Viewport is in Edit Mode. In the
[Properties](../properties_editor.md) editor, too, certain buttons and panels
can only be used in certain modes.

## Object Mode List

Section anchor. ^rst-908f56ca43801273

Reference anchor: `tab-view3d-modes`. ^rst-e9ef2ac3e9d07d38

**Table: Blender's Modes — structured rows**
Table option: :header-rows: 1
Table option: :class: valign
Table option: :widths: 5 24 50
**Row 1**
**Column 1:**
Icon
**Column 2:**
Name
**Column 3:**
Details
**Row 2**
**Column 1:**
### [icon omitted: object_datamode]
**Column 2:**
[Object Mode](../../scene_layout/object/index.md)
**Column 3:**
The default mode, available for all object types.
Allows editing position, rotation and scale, duplicating objects, and so on.
**Row 3**
**Column 1:**
### [icon omitted: editmode_hlt]
**Column 2:**
[Edit Mode](../../modeling/index.md)
**Column 3:**
A mode for editing an object's shape
(vertices/edges/faces for meshes, control points for curves/surfaces,
points/strokes for Grease Pencil, etc.).
**Row 4**
**Column 1:**
### [icon omitted: sculptmode_hlt]
**Column 2:**
[Sculpt Mode](../../sculpt_paint/sculpting/index.md)
**Column 3:**
Provides an alternative toolset for editing an object's shape (only for meshes).
**Row 5**
**Column 1:**
### [icon omitted: vpaint_hlt]
**Column 2:**
[Vertex Paint Mode](../../sculpt_paint/vertex_paint/index.md)
**Column 3:**
A mesh-only mode that allows you to set your mesh's vertex colors (i.e. to "paint" them).
**Row 6**
**Column 1:**
### [icon omitted: wpaint_hlt]
**Column 2:**
[Weight Paint Mode](../../sculpt_paint/weight_paint/index.md)
**Column 3:**
A mesh-only mode, dedicated to vertex group weighting.
**Row 7**
**Column 1:**
### [icon omitted: tpaint_hlt]
**Column 2:**
[Texture Paint Mode](../../sculpt_paint/texture_paint/index.md)
**Column 3:**
A mesh-only mode that allows you to paint a texture directly on the model, in the 3D Viewport.
**Row 8**
**Column 1:**
### [icon omitted: particlemode]
**Column 2:**
[Particle Edit Mode](../../physics/particles/mode.md)
**Column 3:**
A mesh-only mode dedicated to particle systems, useful for editable systems (hair).
**Row 9**
**Column 1:**
### [icon omitted: pose_hlt]
**Column 2:**
[Pose Mode](../../animation/armatures/posing/index.md)
**Column 3:**
An armature-only mode, dedicated to posing.
**Row 10**
**Column 1:**
### [icon omitted: greasepencil]
**Column 2:**
[Draw Mode](../../grease_pencil/modes/draw/index.md)
**Column 3:**
A Grease Pencil-only mode, dedicated to creating Grease Pencil strokes.
**Row 11**
**Column 1:**
### [icon omitted: sculptmode_hlt]
**Column 2:**
[Sculpt Mode (Grease Pencil)](../../grease_pencil/modes/sculpting/index.md)
**Column 3:**
A Grease Pencil-only mode, used to deform and shape existing strokes more organically.
**Row 12**
**Column 1:**
### [icon omitted: editmode_hlt]
**Column 2:**
[Edit Mode (Grease Pencil)](../../grease_pencil/modes/edit/index.md)
**Column 3:**
A Grease Pencil-only mode, dedicated to modifying individual strokes and points of Grease Pencil objects.
**Row 13**
**Column 1:**
### [icon omitted: vpaint_hlt]
**Column 2:**
[Vertex Paint Mode (Grease Pencil)](../../grease_pencil/modes/vertex_paint/index.md)
**Column 3:**
A Grease Pencil-only mode, dedicated to adding color to the vertices of strokes directly.
**Row 14**
**Column 1:**
### [icon omitted: wpaint_hlt]
**Column 2:**
[Weight Paint Mode (Grease Pencil)](../../grease_pencil/modes/weight_paint/index.md)
**Column 3:**
A Grease Pencil-only mode, dedicated to assigning vertex weights to stroke.

**Note**
The cursor becomes a [brush](../../sculpt_paint/brush/introduction.md)
in [Paint and Sculpt Modes](../../sculpt_paint/index.md).

We will not go into any more detail on mode usages here,
because they are dealt with in their own sections.

**Hint**
If you are reading this manual and some button or menu option is referenced
that does not appear on your screen, it may be that you are not in the proper
mode for that option to be valid.

Reference anchor: `bpy.ops.object.transfer_mode`. ^rst-bb3b5337fb00e0f5

## Switching Objects

Section anchor. ^rst-d88788f5d9cf9258

**UI reference**
:Mode:      All Modes
:Shortcut:  **Alt-Q**
If you enter a mode such as Weight Paint for an object and then select another
object, Blender will typically switch back to Object Mode.
This means that, if you want to weight paint the other object too,
you have to enter the mode a second time.

There is a way of avoiding this, however. Once you enter a mode, the
[Outliner](../outliner/introduction.md) will show a dot next
to other objects that also support it. By clicking such a dot, you can
switch over to another object without leaving the mode.

Alternatively, you can hover over the other object in the 3D Viewport
and press **Alt-Q**.

**See also**
[Lock Object Modes](../../interface/window_system/topbar.md#^rst-33e31e7ea2846b68) for
preventing *accidental* mode changes.

Reference anchor: `3dview-multi-object-mode`. ^rst-0ddcfe7539cf1302

## Multi-Object Editing

Section anchor. ^rst-1e346440f9139a85

Edit Mode and Pose Mode let you work with multiple objects even more
easily than described above, as they can have multiple objects in the mode
at the same time.

There are two ways of accomplishing this:

- If you're not yet in the mode, you can simply select all the objects
and enter it.
- If you're already in the mode, you can bring other objects into it
by clicking **Ctrl-LMB** on the dot in the
[Outliner](../outliner/introduction.md).
Removing objects from the mode works in the same way.

Some points of note:

- The [Properties Editor](../properties_editor.md) editor will only ever show the details
(shape keys, UV maps...) of the active object, not of all the selected ones.
- Selecting any element from an object will make it the active one.
- There are limits to the edits you can make.
For example, you can't create an edge that connects vertices from
different objects.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/modes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/modes.html)
