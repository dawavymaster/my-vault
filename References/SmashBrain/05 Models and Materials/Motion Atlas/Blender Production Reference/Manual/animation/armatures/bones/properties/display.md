---
title: "Viewport Display"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/properties/display.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/display.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/display.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.Bone.color`. ^rst-39ab28306eec9e50

Reference anchor: `bpy.types.EditBone.color`. ^rst-89dfacfe761615d1

Reference anchor: `bpy.types.PoseBone.color`. ^rst-a67bad17cdcdee5b

# Viewport Display

Section anchor. ^rst-f3de32d614c25bb4

**UI reference**
:Mode:      Object, Pose, and Edit Mode
:Panel:     **Bone → Viewport Display**
This panel lets you customize the look of your bones.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_display.png).
Viewport Display panel in Object/Pose mode.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_display_editmode.png).
Viewport Display panel in Edit mode.

## General

Section anchor. ^rst-c2b9176e4dba2a3b

Reference anchor: `bpy.types.Bone.hide`. ^rst-e85ac5aea387ad50

**Hide**
Hides the bone in the 3D Viewport. When this is unchecked, the bone's
visibility is determined by the visibility of its [bone collections](relations.md#^rst-10e983106888e084).

Reference anchor: `bpy.types.Bone.display_type`. ^rst-b2633f68305420be

**Display As**
This controls the way the selected bones appear in the 3D Viewport.
This overrides the [Display Type](../../properties/display.md#^rst-723a50b0b93eb2dc) of the armature.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_display_octahedral.png).
> Figure option: :width: 320px
Octahedral bone display.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_display_stick.png).
> Figure option: :width: 320px
Stick bone display.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_display_b-bone.png).
> Figure option: :width: 320px
B-Bone bone display.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_display_envelope.png).
> Figure option: :width: 320px
Envelope bone display.

- :Armature Defined: Use display mode from armature.
- :Octahedral: Display bones as octahedral shape.
- :Stick: Display bones as simple 2D lines with dots.
- :B-Bone: Display bones as boxes, showing subdivision and B-Splines.
- :Envelope: Display bones as extruded spheres, showing deformation influence volume.
- :Wire: Display bones as thin wires, showing subdivision and B-Splines.

Reference anchor: `bpy.types.BoneColor.palette`. ^rst-0d60eba4a20fc173

Reference anchor: `bpy.types.BoneColor`. ^rst-9103b0317d478880

Reference anchor: `bpy.types.ThemeBoneColorSet`. ^rst-1ae2c2b26c3e020d

## Bone Colors

Section anchor. ^rst-7b36da91921c2589

Bones can be individually colored. You can either choose a color set from the predefined
[theme](../../../../editors/preferences/themes.md#^rst-e40028ebf35cea13) list or define a custom one.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_display_custom_colors.png).
When selecting *Custom Color Set*, you need to define three colors:
Regular (for when the bone is not selected), Selected, and Active.

You can temporarily disable all the color assignments by unchecking
[Bone Colors](../../properties/display.md#^rst-26200d18492874d7) in the armature's Viewport Display panel.

**Bone Color**
The bone's primary color, affecting both Edit Mode and Pose Mode.

This color is stored on the armature data-block, so that if you have
multiple armature objects that share this data-block, they will all use
the same color.

Reference anchor: `bpy.ops.armature.copy_bone_color_to_selected`. ^rst-e8ea54722908e742

**Copy Bone Color to Selected**
Copy the bone color of the [Active](../../../../glossary/index.md#^rst-ba5d4c21c3e5957a) bone to all selected bones.

**Pose Bone Color **Pose Mode****
Lets you optionally override the above *Bone Color* in Pose Mode
(by setting it to something else than *Default Colors*).

This color is stored on the [Pose Bone](../../../../glossary/index.md#^rst-a8e613ff5306bdc2), meaning it can be different
in every armature object -- even ones that reference the same data-block.

**Copy Bone Color to Selected**
Copy the bone color of the [Active](../../../../glossary/index.md#^rst-ba5d4c21c3e5957a) bone to all selected bones.

Reference anchor: `bpy.types.PoseBone.custom_shape`. ^rst-23b3f94a9af63f79

## Custom Shape

Section anchor. ^rst-075297bf2d8885ea

Apart from custom colors, bones can also have custom shapes (in *Object Mode*
and *Pose Mode*), using another object as a "template."

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_display_custom-shape-example.png).
A bone referencing a cone as its Custom Shape.

You can temporarily disable these shapes by unchecking
*Shapes* in the armature's Viewport Display panel.

**Custom Object**
Object that defines the custom shape of the selected bone.

**Translation X, Y, Z**
Additional translation to apply to the custom shape.

**Rotation X, Y, Z**
Additional rotation to apply to the custom shape.

**Scale X, Y, Z**
Additional scaling factor to apply to the custom shape.

**Override Transform**
A bone that defines the display transform of the custom shape.
The shape defined in *Custom Object* will be placed at the location and orientation of that bone.
This is only visual and does not affect the transform values of this bone.

**Affect Gizmo**
The location and orientation of the *Override Transform* bone will be used for transform
gizmos and for other transform operators in the 3D Viewport.

**Use As Pivot**
Transform the bone as if it was a child of the *Override Transform* bone.
This is useful in special cases, where the mesh is deformed away from the bind pose by
a separate mechanism, for example [Shape Keys](../../../shape_keys/index.md#^rst-9334f796539d131a).

**Note**
While this affects gizmo interaction, it does not change the transform values
of the bone, or how they are interpolated. As such the interpolation may not
work as expected.

Reference anchor: `bpy.types.PoseBone.use_custom_shape_bone_size`. ^rst-72a38fcc9b5416ae

**Scale to Bone Length**
Whether the custom shape should be scaled by a factor
equal to the [bone's length](transform.md#^rst-f087d44671a09172).

Reference anchor: `bpy.types.Bone.show_wire`. ^rst-7386a673b0c142cf

**Wireframe**
When enabled, the bone is displayed in wireframe mode regardless of the viewport's shading mode.

Reference anchor: `bpy.types.PoseBone.custom_shape_wire_width`. ^rst-0e883dd8641b84a0

**Wire Width**
The line thickness of the wireframe for the custom shape.

**Note**
- Custom shapes will never be rendered. Like regular bones, they are only visible in the 3D Viewport.
- The transforms of the template object are ignored. Moving, rotating, or scaling it will have no
effect on its appearance in the armature.
- The origin of each instanced shape object is at the [root](../structure.md)
of the bone.
- The rotation of each shape object is such that its Y axis lies along the direction of the bone.
- For best results when [Scale to Bone Length](display.md#^rst-72a38fcc9b5416ae) is enabled,
make sure the template object is 1 unit in size along its Y axis.
This will make it perfectly match the size of each bone.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/display.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/properties/display.html)
