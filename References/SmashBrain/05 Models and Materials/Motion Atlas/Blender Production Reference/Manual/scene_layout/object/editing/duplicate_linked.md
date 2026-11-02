---
title: "Duplicate Linked"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/duplicate_linked.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/duplicate_linked.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/duplicate_linked.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.object.duplicate_move_linked`. ^rst-73d84619da1f437b

# Duplicate Linked

Section anchor. ^rst-3552378219c08fb8

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Duplicate Linked**
:Shortcut:  **Alt-D**
You also have the choice of creating a *Linked Duplicate* rather than a *Duplicate*;
this is called a deep link. This will create a new object with **all** of its data linked to
the original object. If you modify one of the linked objects in *Edit Mode*,
all linked copies are modified. Transform properties (object data-blocks) still remain copies,
not links, so you still can rotate, scale, and move freely without affecting the other copies.
Reference the [Examples](duplicate_linked.md#^rst-eb49089f4ea6b157) for the discussions below.

If the original object was animated, the duplicate will link to the same [Action](../../../animation/actions.md#^rst-e6a27c71615afc5c).
This means that, even though each object has separate transform properties,
they will be set to the same values by the animation system.
If this is not desired, make the action a single-user copy in the
[Action](../../../editors/dope_sheet/modes/action.md) or
[NLA Editor](../../../editors/nla/introduction.md).

**Linked**
In the *Duplicate Objects* [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel the *Linked* checkbox is checked
unlike with *Duplicate*.

**Hint**
If you want to make changes to an object in the new linked duplicate independently of
the original object, you will have to manually make the object a "single-user" copy
by **LMB** the number in the *Object Data* panel of the Properties. (See [ui-data-block](../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a).)

**See also**
[bpy.ops.object.make_single_user](relations/make_single_user.md#^rst-6d71e661e6034ea4) for unlinking data-blocks.
## Examples

Section anchor. ^rst-eb49089f4ea6b157

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_duplicate-linked_example.png).
The Cube object was linked duplicated.

The object `Cube` was linked duplicated, using **Alt-D**.
Though both these cubes are separate objects with unique names:
`Cube` and `Cube.001`, the single mesh named `Cube`, is shared by both.

- As a mesh is edited in *Edit Mode* in one object, the same occurs in
the other cube as well. The mesh data are links, not copies.
- In contrast, if one of these two cubes is rotated or scaled in *Object Mode*,
the other remains unchanged. The transform properties are copied, not linked.
- As in the previous example, the newly created cube has inherited
the material of the original cube. The material properties are linked, not copied.

A common table has a top and four legs. Model one leg, and then make linked duplicates
three times for each of the remaining legs. If you later make a change to the mesh,
all the legs will still match. Linked duplicates also apply to a set of drinking glasses,
wheels on a car... anywhere there is repetition or symmetry.

**See also: Linked Library Duplication**
[Linked Libraries](../../../files/linked_libraries/index.md) are also a form of duplication.
Any object or data-block in other blend-files can be reused in the current file.

**Hint**
If you want transform properties (i.e. object data-blocks) to be "linked",
see the page on [parenting](parent.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/duplicate_linked.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/duplicate_linked.html)
