---
title: "Empties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/empties.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/empties.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/empties.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `bpy.ops.object.empty`. ^rst-3e096df3fa791820

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/empties.rst#L2).

# Empties

Section anchor. ^rst-7b8b5c8e3510a813

The "empty" is a single coordinate point with no additional geometry.
Because an empty has no volume and surface, it cannot be rendered.
Still it can be used as a handle for many purposes.

## Primitives

Section anchor. ^rst-42b145d934528b4e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_empties_draw-types.png).
> Figure option: :align: right
Empty Display Types.

### Plain Axes

Section anchor. ^rst-fe8434a02d144aa5

Displays as six lines, initially with one pointing in each of the +X, -X, +Y, -Y, +Z, and -Z axis directions.

### Arrows

Section anchor. ^rst-f3fc4d17c36f8da7

Displays as arrows, initially pointing in the positive X, Y, and Z axis directions, each with a label.

### Single Arrow

Section anchor. ^rst-6539dca3d5b0b087

Displays as a single arrow, initially pointing in the +Z axis direction.

### Circle

Section anchor. ^rst-daad8f2d1dd49a66

Displays as a circle initially in the XZ plane.

### Cube

Section anchor. ^rst-f3b3fc09b610abf5

Displays as a cube, initially aligned to the XYZ axes.

### Sphere

Section anchor. ^rst-8e5cf30b6dccd84a

Displays as an implied sphere defined by three circles.
Initially, the circles are aligned, one each, to the X, Y, and Z axes.

### Cone

Section anchor. ^rst-896636a7acc07ac3

Displays as a cone, initially pointing in the +Y axis direction.

Reference anchor: `bpy.types.Object.empty_image`. ^rst-5150a5e57d62cc1d

### Image

Section anchor. ^rst-16bbc2b12facce8c

Empties can display images. This can be used to create reference images,
including blueprints or character sheets to model from.
The image is displayed regardless of the 3D display mode.

Empty Displays settings can be accessed from **Properties → Object Data → Empty** panel.

**Offset X, Y**
Offset the image origin
(where 1.0 represents the width/height of the image).

- :X=0.5, Y=0.5: Object origin at image center.
- :X=0.0, Y=0.0: Object origin at image bottom, left.
- :X=1.0, Y=1.0: Object origin at image top, right.

**Depth**
- :Default: Use normal depth behavior.
- :Front: Always display on top of other objects.
- :Back: Always display behind other objects.

**Tip**
When using the image as a reference for modeling,
it can be useful to set the depth to *Front*, with a low *Opacity*.

**Side**
- :Both: Display both the front and back of the empty.
- :Front: Only display the front of the image.
- :Back: Only display the back of the image.

**Tip**
This is useful if you are using an image as a reference where you have photos from
both the front and back,
so two empty images can be set only to show when viewed from the correct side.

**Show in**
**Orthographic**
Show in orthographic view.
**Perspective**
Show in perspective view.

**Hint**
It's often useful to disable this so reference images don't
*get in the way* when viewing a model.
**Only Axis Aligned**
Only displays the image contents when the view is aligned with the object's local axis.

Reference anchor: `bpy.types.Object.use_empty_image_alpha`. ^rst-bf6e733772afc09c

**Opacity**
Blends the image with the background. The value slider adjusts the opacity of the image,
changing how much of the image is blended with the background.

## Editing

Section anchor. ^rst-415754b658b76f76

An empty can only be edited in Object Mode, which includes its transformation and parenting properties.
For other tools see the [Object section](../scene_layout/object/index.md).

**Apply Scale **Ctrl-A****
While empties don't exactly have any object data attached to them which can be used for supporting
"true" apply scale (i.e. with non-uniform scaling), they do have *Display Size* which controls how
large the empties are displayed (before scaling). This works by taking the scale factor on the most-scaled axis,
and combines this with the existing empty *Display Size* to maintain the correct dimensions on that axis.

## Properties

Section anchor. ^rst-941cf5bc14e44d52

Reference anchor: `bpy.types.Object.empty_display_type`. ^rst-9d2334e72f8fbcea

**Display As**
The [Primitives](empties.md#^rst-42b145d934528b4e) empty type to display in the 3D Viewport.

Reference anchor: `bpy.types.Object.empty_display_size`. ^rst-5d6a986ffbea13ac

**Size**
Controls the size of the empties visualization. This does not change its scale, but functions as an offset.

## Usage

Section anchor. ^rst-5323b4ef61ff316f

Empties can serve as transform handles. Some examples of ways to use them include:

### Parent object for a group of objects
An empty can be parented to any number of other objects.
This gives the user the ability to control a group of objects easily, and without affecting a render.

### Target for constraints
An empty can also be used as a target for normal, or bone constraints.
This gives the user far more control; for instance,
a rig can easily be set up to enable a camera to point towards an empty using the *Track to* constraint.

### Array offset
An empty can be used to offset an Array Modifier,
meaning complex deformations can be achieved by only moving a single object.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_array_example-fractal-1.jpg).
> Figure option: :width: 320px
An example of an empty being used to control an array.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_empties_example-track-to-simple.png).
> Figure option: :width: 320px
An example of an empty being used to control the Track To constraint.

### Other common uses:
- Placeholders
- Rigging controls
- DOF distances
- Reference Images

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/empties.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/empties.html)
