---
title: "Object Types"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/types.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/types.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/types.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `objects-types`. ^rst-9f60aa5e1de1deed

# Object Types

Section anchor. ^rst-58ed38cdb235856e

**UI reference**
:Mode:      Object Mode
:Menu:      **Add**
:Shortcut:  **Shift-A**
New objects can be created with the *Add* menu in the 3D Viewport's header.

**[Mesh](../../modeling/meshes/introduction.md)**
Objects composed of vertices, edges and polygonal faces
and can be edited extensively with Blender's mesh editing tools.
See [Mesh Primitives](../../modeling/meshes/primitives.md).
**[Curve](../../modeling/curves/introduction.md)**
Mathematically defined objects which can be manipulated with control handles
or control points (instead of vertices), to edit their length and curvature.
See [Curves Primitives](../../modeling/curves/primitives.md).
**[Surface](../../modeling/surfaces/introduction.md)**
Mathematically defined patches that are manipulated with control points.
These are useful for simple rounded forms and organic landscapes.
See [Surfaces Primitives](../../modeling/surfaces/primitives.md).
**[Metaball](../../modeling/metas/introduction.md)**
Objects formed by a mathematical function (with no vertices or control points)
defining the 3D volume in which the object exists. Meta objects have a liquid-like quality
where when two or more metaballs are brought together,
they merge by smoothly rounding out the connection, appearing as one unified object.
See [Meta Primitives](../../modeling/metas/primitives.md).
**[Text](../../modeling/texts/introduction.md)**
Create a two-dimensional representation of a text.
**[Volume](../../modeling/volumes/introduction.md)**
Container for OpenVDB files that is generated
by other software or Blender's [Fluid Simulator](../../physics/fluid/index.md).
**[Grease Pencil](../../grease_pencil/introduction.md)**
Objects created by drawing strokes.
See [Grease Pencil Primitives](../../grease_pencil/primitives.md)

Reference anchor: `bpy.ops.object.armature_add`. ^rst-afa7c6edea15011d

**[Armature](../../animation/armatures/index.md)**
Used for rigging 3D models to make them pose-able and animatable.
**[Lattice](../../animation/lattice.md)**
Non-renderable wireframes commonly used for the deformation of other objects
with help of the [Lattice Modifier](../../modeling/modifiers/deform/lattice.md).

**[Empty](../../modeling/empties.md)**
Null objects that are simple visual transform nodes that do not render.
They are useful for controlling the position or movement of other objects.
**[Image](../../modeling/empties.md#^rst-5150a5e57d62cc1d)**
Empty objects that display images in the 3D Viewport.
These images can be used to aid artists in modeling or animating.

**Image Plane**
Adds a [mesh plane](../../modeling/meshes/primitives.md#^rst-64b69a6cd74956e0) with materials and texture from an image file.
The dimensions of the plane are calculated to match the aspect of the image file.

**[Light](../../render/lights/light_object.md)**
Empty objects that emit light and are used for lighting the scene in renders.
**[Light Probe](../../render/eevee/light_probes/index.md)**
Used by the EEVEE render engine to record lighting information for indirect lighting.

**[Camera](../../render/cameras.md)**
This is the virtual camera that is used to determine what appears in the render.

**[Speaker](../../render/output/audio/speaker.md)**
Empty objects that bring a source of sound to the scene.

**[Force Field](../../physics/forces/force_fields/index.md)**
Empty objects that give simulations external forces, creating movement,
and are represented in the 3D Viewport as small control objects.

**[Collection Instance](properties/instancing/collection.md)**
Lets you select from a list of existing collections. Once selected, an empty object will be created,
with an instance of the selected collection (collection instancing active).

Reference anchor: `object-common-options`. ^rst-8dbaad80df5c1a4c

## Common Options

Section anchor. ^rst-73c8e396835b555d

You can change the options of the object in the [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel
just after creating it:

**Type**
You can change the type of some objects after their creation with a selector.
**Radius/Size**
Sets the starting size.
**Align**
Rotates the new object so that it is aligned in one of the following manners:

**:World:**
Aligns the object to the global space axes, i.e. the object's front faces the negative Y axis (default).
**:View:**
Aligns the object to the view space axes, i.e. the object's front faces the viewport's point of view.
**:3D Cursor:**
Aligns the object to match the rotation of the [3D Cursor](../../editors/3dview/3d_cursor.md).
**Location**
Objects are placed, by default, at the position of the 3D Cursor.
These values let you place the object in an other position.
**Rotation**
Values let you rotate the object so that default rotation is overridden.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/types.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/types.html)
