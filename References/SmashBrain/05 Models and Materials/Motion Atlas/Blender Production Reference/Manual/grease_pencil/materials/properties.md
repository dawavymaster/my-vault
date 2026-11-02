---
title: "Grease Pencil Material Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/materials/properties.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/materials/properties.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/materials/properties.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Grease Pencil Material Properties

Section anchor. ^rst-b5693b65923abe1a

Grease Pencil materials define how strokes and fills are rendered.
Each stroke references a single material, and that material contains
separate settings for its *Stroke* and *Fill* components.

The Material Properties panel provides tools to manage material slots,
control visibility and locking, and configure the appearance of stroke
and fill shading.

Reference anchor: `gp-material-slots`. ^rst-0e60d8c5ef8028fc

## Material Slots

Section anchor. ^rst-067c7a67a9db3d69

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_materials_introduction_slots-panel.png).
> Figure option: :align: right
Grease Pencil material slots panel.

Material slots assign materials to the Grease Pencil object.
Each stroke stores a reference to one of these material slots.

The active material is used for newly created strokes.
Existing strokes keep their assigned material unless changed manually.

Next to each material name are controls for common visibility and editing options:

Reference anchor: `bpy.types.MaterialGPencilStyle.ghost`. ^rst-d44f4bd47860adbc

**[icon omitted: onionskin_on] / [icon omitted: onionskin_off] (Show/Hide in Ghosts)**
Controls whether the material is visible in
[Onion Skinning](../properties/onion_skinning.md) previews.

Reference anchor: `bpy.types.MaterialGPencilStyle.hide`. ^rst-21fcb42c9fed9d45

**[icon omitted: hide_off] / [icon omitted: hide_on] (Hide/Show Material)**
Toggles the visibility of strokes using this material in the viewport.

Reference anchor: `bpy.types.MaterialGPencilStyle.lock`. ^rst-80c3328b4a5ee331

**[icon omitted: unlocked] / [icon omitted: locked] (Lock/Unlock Material)**
Prevents strokes using this material from being edited in Edit Mode.

### Specials

Section anchor. ^rst-c84c0a9875520adb

These operators provide bulk control over material visibility and locking:

Reference anchor: `bpy.ops.grease_pencil.material_reveal`. ^rst-e00c17035ea1ef85

**Show All**
Enable visibility for all materials.

Reference anchor: `bpy.ops.grease_pencil.material_hide`. ^rst-905994712ed5d357

**Hide Others**
Hide all materials except the active one.

Reference anchor: `bpy.ops.grease_pencil.material_lock_all`. ^rst-80f43fcbdd7cc2d0

**Lock All**
Lock all materials to prevent editing.

Reference anchor: `bpy.ops.grease_pencil.material_unlock_all`. ^rst-c949ed8e0da74027

**Unlock All**
Unlock all materials for editing.

Reference anchor: `bpy.ops.grease_pencil.material_lock_unselected`. ^rst-d893fb1debad4442

**Lock Unselected**
Lock materials not used by the currently selected strokes.

Reference anchor: `bpy.ops.grease_pencil.material_lock_unused`. ^rst-eb46be9297065ae4

**Lock Unused**
Lock and hide materials not assigned to any stroke.

Reference anchor: `bpy.ops.grease_pencil.material_copy_to_object`. ^rst-c9991d9fd0463f02

**Copy Material to Selected**
Copy the active material to selected Grease Pencil objects.

**Copy All Materials to Selected**
Copy all material slots to selected Grease Pencil objects.

**Remove Unused Slots**
Remove material slots that are not assigned to any strokes.

### Lock & Visibility Controls

Section anchor. ^rst-422f7f34f8a2731e

Reference anchor: `bpy.ops.grease_pencil.material_isolate`. ^rst-402929d9500b5400

**[icon omitted: locked] (Isolate Material)**
Lock all other materials so only the active material can be edited.

**[icon omitted: restrict_view_on] (Isolate Material)**
Hide all other materials so only the active material is visible.

Reference anchor: `gp-material-surface`. ^rst-4c5b00b0206049c2

## Surface

Section anchor. ^rst-6623501262183e57

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_materials_properties_panel.png).
> Figure option: :align: right
Shader panel with only Stroke component enabled.

The Surface panel defines the visual appearance of strokes and fills.
Each material contains two independent components:

- *Stroke* -- Controls the outline rendering.
- *Fill* -- Controls the interior rendering of closed strokes.

Each component can be enabled or disabled independently.

### Stroke

Section anchor. ^rst-aa9c00647f0048c9

The *Stroke* component defines how the line itself is drawn.

Reference anchor: `bpy.types.MaterialGPencilStyle.mode`. ^rst-f5d5f7af10207fa7

**Line Type**
Defines how the stroke geometry is rendered.

**:Line:**
Renders a continuous line connecting stroke points.
**:Dots:**
Draws a circular shape at each stroke point.
Points are not connected.
**:Squares:**
Draws a square shape at each stroke point.
Points are not connected.

Reference anchor: `bpy.types.MaterialGPencilStyle.stroke_style`. ^rst-5b1a824ca9bfdd41

**Style**
Determines how the stroke is shaded.

**:Solid:**
Uses a uniform base color.
**:Texture:**
Uses an image texture mapped along the stroke.

**Image**
Image data-block used as the texture source.

**Blend**
Mix factor between the texture and the Base Color.

**UV Factor**
Controls texture scaling along the stroke length.

Reference anchor: `bpy.types.MaterialGPencilStyle.placement_mode`. ^rst-69f5624c1321f845

**Placement **Dots** **Squares****
Defines how dots or squares are distributed along strokes.

**:Count:**
Places a fixed number of dots on each stroke segment.

This mode keeps the number of generated shapes consistent regardless
of the stroke length or thickness.

Reference anchor: `bpy.types.MaterialGPencilStyle.placement_count`. ^rst-e9c3a3ac1c393251

**Count**
Number of dots to place on each stroke segment.

**:Radius:**
Places dots based on the stroke radius, adapting the spacing to the stroke thickness.

Larger stroke radii produce wider spacing between dots, while smaller
radii place them closer together.

Reference anchor: `bpy.types.MaterialGPencilStyle.placement_radius_spacing`. ^rst-775c1fa01342b26b

**Spacing**
Distance between dots as a percentage of their diameter.

Lower values create overlapping or tightly packed dots,
while higher values increase the gap between each generated shape.

**:Density:**
Places dots based on the stroke length.

Longer strokes generate more dots while shorter strokes generate fewer,
maintaining a more uniform visual density along the stroke.

Reference anchor: `bpy.types.MaterialGPencilStyle.placement_density`. ^rst-06c13cb17c7104e4

**Density**
Number of dots generated along the stroke length.

Higher values create more densely packed dots.

Reference anchor: `bpy.types.MaterialGPencilStyle.color`. ^rst-36fa06035e3996d8

**Base Color**
The primary color of the stroke.

Reference anchor: `bpy.types.MaterialGPencilStyle.use_stroke_holdout`. ^rst-6231c514936ce80b

**Holdout**
Makes the stroke act as a mask,
removing color from underlying strokes and fills.

Reference anchor: `bpy.types.MaterialGPencilStyle.alignment_mode`. ^rst-e4d17354e9affc6f

**Alignment**
Controls orientation of *Dots* and *Squares*.

- :Path: Aligns to the drawing direction and object rotation.
- :Object: Aligns only to the object's rotation.
- :Fixed: Aligns to screen space.

Reference anchor: `bpy.types.MaterialGPencilStyle.alignment_rotation`. ^rst-bb89e7f84b85233a

**Rotation**
Rotates the *Dots* or *Squares* shapes.
Limited to -90° to 90°.

Reference anchor: `bpy.types.MaterialGPencilStyle.use_overlap_strokes`. ^rst-0a32ab1212c4e809

**Self Overlap**
Controls how overlapping parts of the same stroke blend,
particularly with semi-transparent materials.

**Table: Stroke examples — structured rows**
Table option: :widths: 1 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_materials_properties_stroke-solid-line.png).
Line / Solid
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_materials_properties_stroke-texture-line.png).
Line / Texture
**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_materials_properties_stroke-solid-dot.png).
Dot / Solid
**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_materials_properties_stroke-texture-dot.png).
Dot / Texture

#### Randomize

Section anchor. ^rst-c943935e687700cd

Adds random variation to generated dots or squares to create a less uniform appearance.

Reference anchor: `bpy.types.MaterialGPencilStyle.random_size_factor`. ^rst-9a0e7ea6be429475

**Size**
Randomly varies the size of generated shapes.

Higher values increase the variation between larger and smaller dots.

Reference anchor: `bpy.types.MaterialGPencilStyle.random_strength_factor`. ^rst-ff1a480031aa77a5

**Strength**
Randomly varies the opacity of generated shapes.

This can create a more natural or textured appearance.

Reference anchor: `bpy.types.MaterialGPencilStyle.random_rotation_factor`. ^rst-c232a89b5dab079e

**Rotation**
Randomly rotates generated shapes around their center.

This is most noticeable when using square shapes.

Reference anchor: `bpy.types.MaterialGPencilStyle.random_hue_factor`. ^rst-32a472ac9d1dea23

**Hue**
Randomly varies the hue of generated shapes.

Reference anchor: `bpy.types.MaterialGPencilStyle.random_saturation_factor`. ^rst-85fcd523b14a3114

**Saturation**
Randomly varies the saturation of generated shapes.

Reference anchor: `bpy.types.MaterialGPencilStyle.random_value_factor`. ^rst-9fc8c03a0104703a

**Value**
Randomly varies the brightness of generated shapes.

Reference anchor: `bpy.types.MaterialGPencilStyle.random_noise_scale`. ^rst-7f6c11c5ba1bc9aa

**Noise Scale**
Controls the scale of the random noise pattern.

Lower values create smoother variation across the stroke, while higher
values produce more rapidly changing randomization.

### Fill

Section anchor. ^rst-f86985369fa42c66

The *Fill* component controls rendering of closed stroke regions.

Reference anchor: `bpy.types.MaterialGPencilStyle.fill_style`. ^rst-cdb5e18086f24f20

**Style**
Defines how the fill is shaded.

**:Solid:**
Uses a single base color.
**:Gradient:**
Blends between two colors.

Reference anchor: `bpy.types.MaterialGPencilStyle.gradient_type`. ^rst-d254f706a11d89a2

**Gradient Type**
- :Linear: Blends along one axis.
- :Radial: Blends outward from a center point.

**:Texture:**
Uses an image texture.

Reference anchor: `bpy.types.MaterialGPencilStyle.fill_image`. ^rst-6433ae547ade67aa

**Image**
Image data-block used for the fill texture.

**Table: Fill examples — structured rows**
Table option: :widths: 25 25 25 25
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_materials_properties_fill-solid.png).
> Figure option: :width: 120px
Solid
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_materials_properties_fill-gradient.png).
> Figure option: :width: 120px
Gradient (Linear)
**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_materials_properties_fill-gradient-radial.png).
> Figure option: :width: 120px
Gradient (Radial)
**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_materials_properties_fill-texture.png).
> Figure option: :width: 120px
Texture

Reference anchor: `bpy.types.MaterialGPencilStyle.fill_color`. ^rst-57af46cd8ba71116

**Base Color**
Primary fill color.

Reference anchor: `bpy.types.MaterialGPencilStyle.mix_color`. ^rst-c414113b8aa6d96e

**Secondary Color **Gradient****
Secondary color used for gradients.

Reference anchor: `bpy.types.MaterialGPencilStyle.use_fill_holdout`. ^rst-a810eeead3d274ec

**Holdout**
Makes the fill act as a mask,
removing color from strokes underneath.

Reference anchor: `bpy.types.MaterialGPencilStyle.mix_factor`. ^rst-7c151592d0187490

**Blend **Gradient / Texture****
Controls mixing between Base Color and the gradient or texture.

Reference anchor: `bpy.types.MaterialGPencilStyle.flip`. ^rst-8cc15b03922ceb20

**Flip Colors **Gradient****
Swaps Base and Secondary colors.

Reference anchor: `bpy.types.MaterialGPencilStyle.texture_offset`. ^rst-fe47756b14efb1f1

**Location X, Y **Gradient / Texture****
Offsets gradient or texture coordinates.

Reference anchor: `bpy.types.MaterialGPencilStyle.texture_angle`. ^rst-9bb9fe32629e0de0

**Rotation **Gradient / Texture****
Rotates the gradient or texture mapping.

Reference anchor: `bpy.types.MaterialGPencilStyle.texture_scale`. ^rst-62fc7fc9574298ff

**Scale X, Y **Gradient / Texture****
Scales the gradient or texture mapping.

Reference anchor: `bpy.types.MaterialGPencilStyle.texture_clamp`. ^rst-6d3e82de6f815d2b

**Clip Image **Texture****
Prevents texture tiling when enabled.

Reference anchor: `gp-material-settings`. ^rst-42c0ef6ffc9b7df2

## Settings

Section anchor. ^rst-b4158788dbbb6769

Reference anchor: `bpy.types.MaterialGPencilStyle.pass_index`. ^rst-dcae39143a242971

**Pass Index**
Custom integer identifier for use in modifiers and compositing.
Can be used to target specific materials in
[Grease Pencil Modifiers](../modifiers/introduction.md).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/materials/properties.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/materials/properties.html)
