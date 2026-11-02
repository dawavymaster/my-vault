---
title: "Extrude"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/editing/extrude.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/extrude.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/extrude.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.armature.extrude_move`. ^rst-be8b40c21b13553e

Reference anchor: `bpy.ops.armature.extrude_forked`. ^rst-eda5cd98d3c0841d

# Extrude

Section anchor. ^rst-560a9c66fe86c95d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Armature → Extrude**
:Shortcut:  **E**, **Shift-E**
When you press **E**, for each selected tip
(either explicitly or implicitly), a new bone is created.
This bone will be the child of "its" tip owner, and connected to it. As usual,
once extrusion is done, only the new bones' tips are selected, and in select mode,
so you can place them to your liking. See Fig. [fig-rig-bones-extrusion](extrude.md#^rst-7f4f37834ea2e9d5).

Reference anchor: `fig-rig-bones-extrusion`. ^rst-7f4f37834ea2e9d5

**Table: Extrusion example. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_extrude_example-1.png).
An armature with three selected tips.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_extrude_example-2.png).
The three extruded bones.

You also can use the rotating/scaling extrusions,
as with meshes, by pressing respectively **E R** and **E S** --
as well as [locked](../../../../scene_layout/object/editing/transform/control/axis_locking.md)
extrusion along a global or local axis.

Reference anchor: `fig-rig-bone-mirror`. ^rst-cb54a848f829ee60

**Table: Mirror extrusion example. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_extrude_mirror-1.png).
A single selected bone's tip.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_extrude_mirror-2.png).
The two mirror-extruded bones.

Bones have an extra "mirror extruding" tool, called by pressing **Shift-E**.
By default, it behaves exactly like the standard extrusion.
But once you have enabled [bpy.types.Armature.use_mirror_x](../tools/tool_settings.md#^rst-7606f9c880120eb4) editing option,
each extruded tip will produce *two new bones*, having the same name except for the "_L"/ "_R" suffix
(for left/right, see the [naming conventions](naming.md#^rst-42b7e2b2dcd06d0c)).
The "_L" bone behaves like the single one produced by the default extrusion --
you can move, rotate or scale it exactly the same way.
The "_R" bone is its mirror counterpart (along the armature's local X axis),
see Fig. [fig-rig-bone-mirror](extrude.md#^rst-cb54a848f829ee60).

**Important**
Canceling the extrude action causes the newly created bones to snap back to the source position,
(creating zero length bones). These will be removed when exiting Edit Mode,
however, they can cause confusion and it's unlikely you want to keep them.
If you realize the problem immediately, undo the extrude action.

In case you are wondering, you cannot just press **X** to solve this as you would in mesh editing,
because extrusion selects the newly created tips, and as explained below the Delete tool ignores bones' joints.
To get rid of these extruded bones without undoing, you would have to move the tips,
then select the bones and [delete](delete.md#^rst-9fd53fdf1f9a8572) them.

Reference anchor: `bpy.ops.armature.click_extrude`. ^rst-5d08f5b11d2466a4

## Mouse Clicks

Section anchor. ^rst-1e730ee135f986ed

**UI reference**
:Mode:      Edit Mode
:Shortcut:  **Ctrl-RMB**
If at least one bone is selected, **Ctrl-RMB**-clicking adds a new bone.

About the new bone's tip:

After you **Ctrl-RMB**-clicked it becomes the active element in the armature,
it appears to be right where you clicked, but (as in mesh editing)
it will be on the plane parallel to the view and passing through the 3D cursor.

The position of the root and the parenting of the new bone depends on the active element:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_extrude_mouse-clicks-1.png).
> Figure option: :width: 300px
> Figure option: **Ctrl**\ -clicking when the active element is a bone.
If the active element is a *bone*:

- The new bone's root is placed on the active bone's tip.
- The new bone is parented and connected to the active bone
(check the Outliner in Fig. [fig-rig-bone-active-tip](extrude.md#^rst-9f7381e269239ba1)).

Reference anchor: `fig-rig-bone-active-tip`. ^rst-9f7381e269239ba1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_extrude_mouse-clicks-2.png).
> Figure option: :width: 300px
> Figure option: **Ctrl**\ -clicking when the active element is a tip.
If the active element is a *tip*:

- The new bone's root is placed on the active tip.
- The new bone is parented and connected to the bone owning the active tip
(check the Outliner in Fig. [fig-rig-bone-active-tip](extrude.md#^rst-9f7381e269239ba1)).

**Todo: This doesn't seem to work as documented:**
Reference anchor: `fig-rig-bone-disconnected-tip`. ^rst-f9f3b3275698c7af

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_extrude_mouse-clicks-3.png).
> Figure option: :width: 300px
> Figure option: **Ctrl**\ -clicking when the active element is a disconnected root.
If the active element is a *disconnected root*:

- The new bone's root is placed on the active root.
- The new bone is **not** parented to the bone owning the active root
(check the Outliner in Fig. [fig-rig-bone-disconnected-tip](extrude.md#^rst-f9f3b3275698c7af)).

And hence the new bone will **not** be connected to any bone.

Reference anchor: `fig-rig-bone-connected-root`. ^rst-fa04fd8771adbe04

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_editing_extrude_mouse-clicks-4.png).
> Figure option: :width: 300px
> Figure option: **Ctrl**\ -clicking when the active element is a connected root.
If the active element is a *connected root*:

- The new bone's root is placed on the active root.
- The new bone **is** parented and connected to the parent of the bone owning the active root
(check the Outliner in Fig. [fig-rig-bone-connected-root](extrude.md#^rst-fa04fd8771adbe04)).

This should be obvious because if the active element is a connected root
then the active element will be also the tip of the parent bone,
so it is the same as the second case.

As the tip of the new bone becomes the active element,
you can repeat these **Ctrl-RMB** clicks several times,
to consecutively add several bones to the end of the same chain.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/extrude.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/editing/extrude.html)
