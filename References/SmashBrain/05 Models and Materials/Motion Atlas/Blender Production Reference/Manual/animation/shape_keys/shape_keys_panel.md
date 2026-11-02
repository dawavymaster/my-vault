---
title: "Shape Keys Panel"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/shape_keys/shape_keys_panel.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/shape_keys_panel.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/shape_keys_panel.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Shape Keys Panel

Section anchor. ^rst-1b69544d79210da3

**UI reference**
:Editor:    Properties
:Mode:      All modes
:Panel:     **Object Data → Shape Keys**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_shape-keys_shape-keys-panel_basis.png).
> Figure option: :align: right
> Figure option: :width: 296px
Shape Keys panel.

The *Shape Keys* panel is used to create, organize, and manage shape keys.
It presents a [ui-tree-view](../../interface/controls/templates/tree_view.md#^rst-b663a8f3cd5bcbb1) where shape keys can be reordered by click-dragging.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/shape_keys_panel.rst#L24).

Reference anchor: `bpy.types.Object.active_shape_key_index`. ^rst-59214d9904cd5ac9

Shape Key element

Reference anchor: `bpy.types.ShapeKey.frame`. ^rst-7f7337658936ea21

**Value/Frame (number)**
In Relative mode: Value is the current influence of the shape key used for blending between
the shape (value=1.0) and its reference key (value=0.0). The reference key is usually the Basis shape.
The weight of the blend can be extrapolated above 1.0 and below 0.0.

In Absolute mode: Value is the *Evaluation Time* at which the shape will have maximum influence.

Reference anchor: `bpy.types.ShapeKey.mute`. ^rst-76698485f85f3b53

**[icon omitted: checkbox_hlt] / [icon omitted: checkbox_dehlt] Mute**
If unchecked, the shape key will not be taken into consideration when
mixing the shape key stack into the result visible in the 3D Viewport.

Reference anchor: `bpy.types.ShapeKey.lock_shape`. ^rst-55befffff232ea3a

**[icon omitted: unlocked] / [icon omitted: locked] Lock Shape**
Shape keys can be locked to protect them from accidental modification due to inadvertently
selecting the wrong key for editing in the list. Most common sculpt and edit mode operators
and tools that move vertices abort with an error if the active shape key is locked.

**Note**
Operators that always modify all shape keys in exactly the same way, like
[Apply Object Transforms](../../scene_layout/object/editing/apply.md#^rst-ea468725f30de0fb), don't check shape key locks.
Neither currently do most edit mode operators that modify topology, because the topology is
expected to usually be finalized before shape keys are created.

**Shape Key Specials**
Reference anchor: `bpy.ops.object.shape_key_add`. ^rst-f3a1e24aaf50b114

**New Combined**
Add a new shape key with the current deformed shape of the object.
This differs from the [icon omitted: add] button of the list, as that one always copies
the Basis shape independently of the current mix.

Reference anchor: `bpy.ops.object.shape_key_copy`. ^rst-87bc3e7005b7fba6

**Duplicate**
Creates a copy of the active shape key.

Reference anchor: `bpy.ops.object.join_shapes`. ^rst-2378bf8a8b5bbaea

**New from Objects**
Add the vertex positions of selected objects as new shape keys,
or update existing shape keys with matching names.

To use, select the object(s) to copy shape data *from*,
then the target object to copy shape data *to*, and perform the operation.

**New from Objects Flipped**
Creates new shape keys from selected objects while mirroring the vertex positions
across the local X axis. This is typically used when creating symmetrical shape keys
(for example, generating a *Left Smile* from a *Right Smile* shape).

The operation requires the topology of all involved meshes to match.

Reference anchor: `bpy.ops.object.update_shapes`. ^rst-c679509d5a79f183

**Update from Objects**
Updates existing shape keys of the active object with the vertex positions of
selected objects that have shape keys with matching names.

To use, select the object(s) to update shape data *from*, then the target object to
update *into*, and perform the operation.

**Update from Objects Flipped**
Similar to *Update from Objects*, but applies a mirrored update across the local X axis.
This is useful for updating symmetrical shape keys when working with mirrored geometry
or pose-corrective shapes.

Reference anchor: `bpy.ops.object.shape_key_mirror`. ^rst-5ab4f354edc22b3a

**Flip**
If your mesh is symmetrical, in *Object Mode*, you can mirror the shape keys on the X axis.

This will not work unless the mesh vertices are perfectly symmetrical.
Use the **Mesh → Symmetrize** tool in *Edit Mode*.

**Flip (Topology)**
Same as *Mirror Shape Key* though it detects the mirrored vertices based on the topology of the mesh.
The mesh vertices do not have to be perfectly symmetrical for this action to work.

Reference anchor: `bpy.ops.object.shape_key_make_basis`. ^rst-a0d7d07c5aed2cbe

**Make Basis**
Makes the selected shape key the new *Basis* shape key. The vertex positions of the
active shape key are applied to the base mesh, and all other shape keys are adjusted
relative to this new basis.

This operation is useful when a corrective or edited shape key should become the
default shape of the mesh instead of the original basis.

Reference anchor: `bpy.ops.object.shape_key_apply_to_basis`. ^rst-33862b4145b65aa3

**Apply to Basis**
Applies the deformation of the selected shape key to the *Basis* shape key.
The selected shape key is then removed.

The result becomes part of the base mesh shape, and remaining shape keys are
recalculated relative to the updated basis.

Reference anchor: `bpy.ops.object.shape_key_remove_all`. ^rst-65507cab01a7754b

**Apply All**
Applies the currently evaluated (visible) shape to the mesh data and removes all shape keys.

Reference anchor: `bpy.ops.object.shape_key_remove`. ^rst-08fc5918e4ac1401

**Delete All**
Removes all Shape Keys and any effect that they had on the mesh.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/shape_keys_panel.rst#L143).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/shape_keys_panel.rst#L145).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/shape_keys_panel.rst#L146).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/shape_keys_panel.rst#L148).

Reference anchor: `bpy.types.Key.use_relative`. ^rst-1aac821c44a0f3b8

**Relative**
Set the shape keys to *Relative* or *Absolute*.
See [animation-shapekeys-relative-vs-absolute](introduction.md#^rst-01814b3a4228786c).

Reference anchor: `bpy.types.Object.show_only_shape_key`. ^rst-0ff34e45ce5d8bc9

**Shape Key Lock (pin icon)**
Show the active shape in the 3D Viewport without blending.
*Shape Key Lock* gets automatically enabled while the object is in *Edit Mode*.

Reference anchor: `bpy.types.Object.use_shape_key_edit_mode`. ^rst-a420a3b9e7245921

**Shape Key Edit Mode (edit mode icon)**
If enabled, when entering *Edit Mode* the active shape key will **not** take maximum influence as is default.
Instead, the current blend of shape keys will be visible and can be edited from that state.

Reference anchor: `bpy.types.Object.add_rest_position_attribute`. ^rst-dd870a541ade5387

**Add Rest Position**
Creates an [Attribute](../../modeling/geometry_nodes/attributes_reference.md) in the vertex domain called
`rest_position` which is a copy of the `position` attribute before shape keys and modifiers are evaluated.
Only mesh objects support this option.

## Relative Shape Keys

Section anchor. ^rst-5761592305a72ee4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_shape-keys_shape-keys-panel_relative.png).
> Figure option: :align: right
> Figure option: :width: 296px
Relative Shape Keys options.

See [animation-shapekeys-relative-vs-absolute](introduction.md#^rst-01814b3a4228786c).

With relative shape keys, the value shown for each shape in the list represents
the current weight or influence of that shape in the current *Mix*.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/shape_keys_panel.rst#L192).

Reference anchor: `bpy.ops.object.shape_key_clear`. ^rst-118951e3c5d9e7f9

**[icon omitted: x] (Clear Shape Keys)**
Set all influence values, or weights, to zero.
Useful to quickly guarantee that the result shown in the 3D Viewport is not affected by shapes.

Reference anchor: `bpy.types.ShapeKey.value`. ^rst-1e9fa3ca9a467524

**Value**
The weight of the blend between the shape key and its reference key (usually the Basis shape).

A value of 0.0 denotes 100% influence of the reference key and 1.0 of the shape key.

Reference anchor: `bpy.types.ShapeKey.slider_min`. ^rst-a150152a95ac2f69

Reference anchor: `bpy.types.ShapeKey.slider_max`. ^rst-fe14bb92c518bbf4

**Range**
Minimum and maximum range for the influence value of the active shape key.
Blender can extrapolate results when the *Value* goes lower than 0.0 or above 1.0.

Reference anchor: `bpy.types.ShapeKey.vertex_group`. ^rst-0d58029e169f2ba2

**Vertex Group**
Limit the active shape key deformation to a vertex group.
Useful to break down a complex shape into components by assigning temporary vertex groups
to the complex shape and copying the result into new simpler shapes.

Reference anchor: `bpy.types.ShapeKey.relative_key`. ^rst-29ebfd4fa2b1b510

**Relative To**
Select the shape key to deform from. This is called the *Reference Key* for that shape.

**Note**
Rather than storing offsets directly, internally relative keys are stored as snapshots of the mesh shape.
The relative deformation offsets are computed by subtracting *Reference Key* from that snapshot.

Therefore, replacing the *Reference Key* has the effect of subtracting the difference between the new
and old reference from the relative deformation of the current key.

## Absolute Shape Keys

Section anchor. ^rst-acba25915b0e33ed

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_shape-keys_shape-keys-panel_absolute.png).
> Figure option: :align: right
> Figure option: :width: 296px
Absolute Shape Keys options.

See [animation-shapekeys-relative-vs-absolute](introduction.md#^rst-01814b3a4228786c).

With absolute shape keys, the value shown for each shape in the list represents
the *Evaluation Time* at which that shape key will be active.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/shape_keys_panel.rst#L250).

Reference anchor: `bpy.ops.object.shape_key_retime`. ^rst-c074b5c39a116af2

**Re-Time Shape Keys (clock icon)**
Absolute shape keys are timed, by order in the list, at a constant interval.
This button resets the timing for the keys. Useful if keys were removed or re-ordered.

Reference anchor: `bpy.types.ShapeKey.interpolation`. ^rst-2f1936b6d280e3e1

**Interpolation**
Controls the interpolation between shape keys.

Linear, Cardinal, Catmull-Rom, B-Spline

Reference anchor: `fig-interpolation-type`. ^rst-b874fd7d1e74c599

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_shape-keys_shape-keys-panel_interpolation-types.png).
Different types of interpolation.

The red line represents interpolated values between keys (black dots).

Reference anchor: `bpy.types.Key.eval_time`. ^rst-227f35155cbe52c9

**Evaluation Time**
Controls the shape key influence. Scrub to see the effect of the current configuration.
Typically, this property is keyed for animation or rigged with a driver.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/shape_keys/shape_keys_panel.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/shape_keys/shape_keys_panel.html)
