---
title: "Usage"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/outliner/usage.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/outliner/usage.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/outliner/usage.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Usage

Section anchor. ^rst-efc886711c4617fa

## Relations Management

Section anchor. ^rst-97629b45a8e64e1e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_outliner_usage_relations.png).
> Figure option: :align: right
Linking objects to a collection.

Objects and collections can be reorganized, linked, or parented directly in the *Outliner* using drag-and-drop
operations. This provides an intuitive way to manage scene hierarchies and relationships.

### Moving and Linking

Section anchor. ^rst-821077e687b8174c

- **Move:**
Drag an object or collection onto another collection to move it there.

- **Link:**
Drag an object (or collection) while holding **Ctrl** and drop it onto a collection
to link it instead of moving it.
This allows the same object or collection to be part of multiple parent collections at once.

### Parenting

Section anchor. ^rst-6fee6c83919c9e8f

- **Parent to Object:**
Drag an object onto another object to make it a child of that object.
Hold **Alt** while dropping to *not* keep the transform relationship (i.e. the child retains its world position).

- **Clear Parent:**
Drag the child object out of its parent hierarchy to remove the parent relationship.
Hold **Alt** while dropping to clear the parent while preserving the parent's transform on the child.

- **Parent Across Collections:**
To parent an object that resides in a different collection, hold **Shift** while dragging.

See [bpy.types.Object.parent](../../scene_layout/object/editing/parent.md#^rst-840bb54c8895dce6) for more information on parenting and transformation inheritance.

**Note**
Drag-and-drop operations apply to the entire current selection.
If some selected data-blocks are incompatible with the operation, they are left unchanged.

## Modifiers, Constraints, and Visual Effects

Section anchor. ^rst-9b63fcf68671e477

You can manage [Modifiers](../../modeling/modifiers/index.md), [Constraints](../../animation/constraints/index.md), and
[Visual Effects](../../grease_pencil/visual_effects/index.md) from the Outliner in a couple of ways:

- You can drag and drop individual items to change their order within the [stack](../../modeling/modifiers/introduction.md#^rst-24542c819fd65d05) or to copy
them to another object.
- You can drag and drop the group item (e.g. *Modifiers*) to copy the whole stack to another object.
The target object's existing stack will be replaced.
- You can apply and delete items using the context menu.

## Drag & Dropping to 3D Viewport

Section anchor. ^rst-6765a348bea8667b

Dragging an object from the Outliner to the [3D Viewport](../3dview/index.md)
creates a [duplicate](../../scene_layout/object/editing/duplicate.md) -- a new object with its own copy
of the underlying object data.

Dragging object data from the Outliner to the 3D Viewport creates a
[linked duplicate](../../scene_layout/object/editing/duplicate_linked.md) -- a new object that references
the same underlying object data.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/outliner/usage.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/outliner/usage.html)
