---
title: "Layers"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/properties/layers.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/layers.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/layers.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.GreasePencilLayer`. ^rst-22e55b3b85b4eb28

# Layers

Section anchor. ^rst-16f85b911fe27950

**UI reference**
:Mode:      All Modes
:Panel:     **Object Data tab → Layers**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_properties_layers_panel.png).
> Figure option: :align: right
Grease Pencil Layers panel.

Grease Pencil objects can be organized into a tree known as the layer tree for grouping and arranging strokes.

Any stroke can only belong to a single 2D layer. The selected layer is the active layer. Only one layer or group can
be active at a time. When you draw, the new strokes are added to the active layer. By default the view order of the
layers in the viewport is top to bottom.

Layers can be grouped using Layer Groups. A layer can only be in one group at a time. Layers can be moved into groups
using drag-and-drop. Groups can be color coded with a color tag.

Every layer corresponds to a channel in the Dope Sheet editor (in Grease Pencil mode).
See [Dope Sheet](../../editors/dope_sheet/modes/grease_pencil.md) for more information.

Layers can also be used together with Modifiers to only affect part of your drawing.
See [Modifiers](../modifiers/introduction.md) for more information.

Layers can mask other layers by clicking [icon omitted: clipuv_hlt] (*Use Mask*)
or using the checkbox in the Masks panel header.
See [bpy.types.GreasePencilTreeNode.use_masks](layers.md#^rst-10523867745cf7cb) for more information.

**Tip**
Sometimes the layers you are not working on can be a distraction in the 3D Viewport.
Activate the [Fade Inactive Layers](../../editors/3dview/display/overlays.md#^rst-e6c8a7012b4619b3)
overlay to control the opacity of the non-active layers.

**Layer Tree**
[ui-tree-view](../../interface/controls/templates/tree_view.md#^rst-b663a8f3cd5bcbb1) of all layers and groups for the Grease Pencil object.

Next to the layer name there are four icons buttons that control common properties of the layer:

**[icon omitted: clipuv_hlt] / [icon omitted: clipuv_dehlt] Use Mask**
Toggle the affect of [Masks](layers.md#^rst-10523867745cf7cb) on the layer.

Reference anchor: `bpy.types.GreasePencilTreeNode.use_onion_skinning`. ^rst-0b309399431bfc34

**[icon omitted: onionskin_on] / [icon omitted: onionskin_off] Onion Skinning**
Toggle using the layer for [Onion Skinning](onion_skinning.md).

Reference anchor: `bpy.types.GreasePencilTreeNode.hide`. ^rst-bad0864287588a55

**[icon omitted: hide_off] / [icon omitted: hide_on] Hide**
Toggle layer visibility in the viewport and in render.

Reference anchor: `bpy.types.GreasePencilLayer.lock`. ^rst-6cbebc1052bd910d

**[icon omitted: unlocked] / [icon omitted: locked] Lock**
Toggle layer from being editable.

Reference anchor: `bpy.ops.grease_pencil.layer_add`. ^rst-3fac4b65a65e56f9

**Add New Layer**
Adds a new layer to the active object.

Reference anchor: `bpy.ops.grease_pencil.layer_group_add`. ^rst-5671cdd683ffce87

**Add New Layer Group**
Adds a new layer group to the active object.
Note, layer groups cannot be added from the Dopesheet; they must be added from the Properties editor.

Reference anchor: `bpy.ops.grease_pencil.layer_remove`. ^rst-6fd4e339985c8225

Reference anchor: `bpy.ops.grease_pencil.layer_group_remove`. ^rst-6d4c89e4d5edf9dc

**Remove Layer/Group**
Removes the active layer or layer group.

**Layer Specials**
Operators for working with layers.

Reference anchor: `bpy.ops.grease_pencil.layer_duplicate`. ^rst-c0b0fd59dceb6646

**Duplicate**
Makes an exact copy of the selected layer appending a number to differentiate its name.
**Duplicate Empty Keyframes**
Makes a copy of the selected layer but with empty keyframes. Useful to easily have empty keyframes preset to
work on the cleanup or filling process.

Reference anchor: `bpy.ops.grease_pencil.layer_reveal`. ^rst-5a1d08c61ea27655

**Show All**
Turns on the visibility of every layer in the list.
**Hide Others**
Turns off the visibility of every layer in the list except the active one.

Reference anchor: `bpy.ops.grease_pencil.layer_lock_all`. ^rst-0432f93c137482ba

**Lock All**
Locks editing of all the layers in the list.
**Unlock All**
Unlocks editing of all the layers in the list.

Reference anchor: `bpy.types.GreasePencil.use_autolock_layers`. ^rst-cdda5516db8b6915

**Autolock Inactive Layer**
Automatically locks the editing of every layer in the list except the active one. This way you avoid making
unwanted changes in other layers without the need to lock them every time.

Reference anchor: `bpy.types.GreasePencilLayer.ignore_locked_materials`. ^rst-8a238d1d1d82d939

**Ignore Material Locking**
Allow editing strokes even if they use locked materials.

Reference anchor: `bpy.ops.grease_pencil.layer_merge`. ^rst-c439e5e445eb0d3b

**Merge Down **Shift-Ctrl-M****
Combine the selected layer with the layer below, the new layer keeps the name of the lower layer.
**Merge Group**
Combine layers in the active layer group into a single layer.
**Merge All**
Combine all layers into the active layer.

Reference anchor: `bpy.ops.grease_pencil.relative_layer_mask_add`. ^rst-d0017cbe90e53f10

**Mask with Layer Above/Below**
Adds a mask to the active layer with layer above or below.

**Copy Layer to Selected**
Copy the active layer to the selected Grease Pencil object.

**Copy All Layers to Selected**
Copy all layers to the selected Grease Pencil object.

Reference anchor: `bpy.ops.grease_pencil.layer_move`. ^rst-f36cb11d05c5d909

**Reorder Layer**
Moves the active layer or layer group up/down in the tree.

Below the layers list there are additional settings:

Reference anchor: `bpy.types.GreasePencilLayer.blend_mode`. ^rst-7f2605be411f249d

**Blend Mode**
The layer blending operation to perform. See [Color Blend Modes](../../glossary/index.md#^rst-7db04645b0aabb8d).

Reference anchor: `bpy.types.GreasePencilLayer.opacity`. ^rst-d86de6fe88003abe

**Opacity**
Used to set the opacity of the layer.

Reference anchor: `bpy.types.GreasePencilLayer.use_lights`. ^rst-a63fb2ee30b66366

**Lights**
When enabled, the layer is affected by lights.

Reference anchor: `bpy.types.GreasePencilTreeNode.use_masks`. ^rst-10523867745cf7cb

## Masks

Section anchor. ^rst-be70c78bf2c3b7f4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_properties_masks_panel.png).
> Figure option: :align: right
Masks panel.

In Grease Pencil there are no special mask layers, any layer can act as a mask for other layers.
The mask system is flexible enough to allow top-bottom and bottom-top masking.

Layers used as masks can use all the blend modes and different opacity values like any other layer.

**Tip**
If you want to make a full transparent masking
you will have to set the mask layer's opacity to 0.

The layer/s that will act as mask of the current layer could be added
to the Mask [list view](../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66).

In the Masks list next to the layers name there are two icons buttons that control
common properties of the layer mask:

**[icon omitted: select_intersect] / [icon omitted: select_difference] Invert**
Inverts the mask.

**[icon omitted: hide_off] / [icon omitted: hide_on] Hide**
Toggle layer visibility in the viewport and in render.

**Table: Mask (green circle) samples. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_properties_masks_example-01.png).
> Figure option: :width: 200px
Original image (Blend: Regular, Opacity: 1).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_properties_masks_example-02.png).
> Figure option: :width: 200px
Blend: Hard Light, Opacity: 1.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_properties_masks_example-03.png).
> Figure option: :width: 200px
Blend: Regular, Opacity: 1.

Reference anchor: `bpy.types.GreasePencilLayer.translation`. ^rst-2b130f031694cab1

Reference anchor: `bpy.types.GreasePencilLayer.rotation`. ^rst-8364ea1fc2d1e0f9

Reference anchor: `bpy.types.GreasePencilLayer.scale`. ^rst-7595ed8cb2fd9ed2

## Transform

Section anchor. ^rst-c8845b12c834f750

Allows per-layer location, rotation and scale transformations.

Reference anchor: `layer-adjustments`. ^rst-ed5eb1439ace4f4e

## Adjustments

Section anchor. ^rst-ef197e6e326eb950

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_properties_layers_adjustment.png).
> Figure option: :align: right
Layers adjustment panel.

Reference anchor: `bpy.types.GreasePencilLayer.tint_color`. ^rst-156e1adc036abe6b

**Tint Color**
Color that tint any material colors used in the layer.

Reference anchor: `bpy.types.GreasePencilLayer.tint_factor`. ^rst-d60287ead2691c25

**Factor**
Controls the amount of tint color to apply.

Reference anchor: `bpy.types.GreasePencilLayer.radius_offset`. ^rst-85d5a62446e96353

**Stroke Thickness**
Thickness value that override the strokes thickness in the layer.

## Relations

Section anchor. ^rst-33ea035eb6402c19

Reference anchor: `bpy.types.GreasePencilLayer.parent`. ^rst-148f122376db5107

**Parent**
Select a Parent object to manipulate the layer.
The layer will inherit the transformations of the parent,
this is especially useful when rigging for cut-out animation.

Reference anchor: `bpy.types.GreasePencilLayer.pass_index`. ^rst-775953f4d045dc08

**Pass Index**
The layer index number can be used with some modifiers to restrict changes to only certain areas.

See [Modifiers](../modifiers/introduction.md) for more information.

Reference anchor: `bpy.types.GreasePencilLayer.viewlayer_render`. ^rst-adc51c9191bb23e8

**View Layer**
Defines the View Layer to use for the Grease Pencil layer.
If empty, the layer will be included in all View Layers.
This is useful to separate drawings parts for [compositing](../../compositing/introduction.md).

Reference anchor: `bpy.types.GreasePencilLayer.use_viewlayer_masks`. ^rst-8d5797a3c4915a41

**Use Masks in Render**
If disabled, no masks on the layer are included in the view layer render.

## Display

Section anchor. ^rst-aeadbfb058a41bc6

Reference anchor: `bpy.types.GreasePencilTreeNode.channel_color`. ^rst-95519c6b0b152ed6

**Channel Color**
Sets the color to use in the channel region of the [Dope Sheet](../../editors/dope_sheet/modes/grease_pencil.md).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/layers.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/properties/layers.html)
