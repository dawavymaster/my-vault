---
title: "Workflow"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/shape_keys/workflow.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/workflow.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/workflow.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Workflow

Section anchor. ^rst-e834f631d079a99a

Shape keys are created and managed in the [Shape Keys panel](shape_keys_panel.md),
found in the *Object Data* tab of the Properties editor
(for example, the *Mesh* tab for mesh objects).

A shape key is edited by selecting it in the panel and then moving the object's vertices
to new positions in the 3D Viewport.

The panel also contains controls to adjust the *Value* (influence or weight) of each shape key.
This allows you to view a shape in isolation, or see how it combines with other active shape keys.

## Adding and Removing Vertices

Section anchor. ^rst-4150dbf4c23816f9

It is not possible to add or remove vertices in a shape key.
The number of vertices and their connectivity is defined by the object's topology (mesh, curve, surface, or lattice).
A shape key only stores the positions of existing vertices, so all shape keys always include every vertex.

When new vertices are added, all existing shape keys will record them at their creation position.
Although it is technically possible to add or delete vertices after creating shape keys,
it is best practice to finalize the mesh topology before creating shape keys.

## Adding Shape Keys

Section anchor. ^rst-f9d490a574323728

When adding a new shape key with the [icon omitted: add] button next to the list,
the new shape will be a copy of the *Basis* shape,
regardless of the current visible result in the 3D Viewport.

When adding a new shape key via **Specials → New Shape from Mix**,
the new shape is created from the currently visible vertex configuration
(including the influence of other shape keys).

For facial animation with relative shape keys, a common technique is to first create
a shape key with a complex extreme pose (e.g. *anger* or *surprise*).
You can then break it down into smaller components by applying a temporary vertex group
to the complex shape and creating a copy with *New Shape from Mix*.
This helps reduce conflicts between shape keys that would otherwise produce double effects.

### Relative Shape Keys

Section anchor. ^rst-1d70b12033df4073

1. In *Object Mode*, add a new shape key in the *Shape Key* panel ([icon omitted: add]).
1. *Basis* is the rest shape. "Key 1", "Key 2", etc. will be the new shapes.
1. Switch to *Edit Mode*, select "Key 1" in the panel.
1. Modify the mesh as desired (do not add or remove vertices).
1. Select "Key 2". The mesh resets to the *Basis* shape.
1. Modify "Key 2" as desired, then repeat for additional shape keys.
1. Switch back to *Object Mode*.
1. Adjust the *Value* sliders for "Key 1", "Key 2", etc. to blend between shapes.

The example below shows, from left to right: *Basis*, "Key 1", "Key 2",
and a mix of "Key 1" (`1.0`) and "Key 2" (`0.8`) in *Object Mode*.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_shape-keys_workflow_relative.png).
Relative shape keys example.

For practical examples, see
[Combining Shape Keys and Drivers](../drivers/workflow_examples.md#^rst-b6c9b99c54a59231).

### Absolute Shape Keys

Section anchor. ^rst-fe55ff0a63682feb

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_shape-keys_workflow_absolute.png).
> Figure option: :align: right
Absolute shape keys workflow.

1. Add a sequence of shape keys as described above.
1. Disable the *Relative* checkbox.
1. Click the *Reset Timing* button.
1. Switch to *Object Mode*.
1. Drag *Evaluation Time* to scrub through the sequence of shapes.

**Tip**
By animating the *Evaluation Time* with a [driver](../drivers/index.md)
or [keyframes](../keyframes/introduction.md), you can create shape key animations.

**See also**
Shape key operators are available in Edit Mode
which provide additional modeling tools for controlling shape keys:

- [bpy.ops.mesh.blend_from_shape](../../modeling/meshes/editing/vertex/blend_shape.md#^rst-e8d176113c876bc8)
- [bpy.ops.mesh.shape_propagate_to_all](../../modeling/meshes/editing/vertex/propagate_shapes.md#^rst-114a6ca94487db53)

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/workflow.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/shape_keys/workflow.html)
