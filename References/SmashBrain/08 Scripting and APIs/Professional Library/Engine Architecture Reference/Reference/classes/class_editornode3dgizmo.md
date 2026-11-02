---
title: "Godot 4.7 - EditorNode3DGizmo"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editornode3dgizmo.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editornode3dgizmo.rst) · [Unmodified local source](../../Source%20Files/classes/class_editornode3dgizmo.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorNode3DGizmo


**Inherits:** [Node3DGizmo](https://docs.godotengine.org/en/4.7/classes/class_node3dgizmo.html) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Gizmo for editing [Node3D](class_node3d.md) objects.



## Description


Gizmo that is used for providing custom visualization and editing (handles and subgizmos) for [Node3D](class_node3d.md) objects. Can be overridden to create custom gizmos, but for simple gizmos creating an [EditorNode3DGizmoPlugin](class_editornode3dgizmoplugin.md) is usually recommended.



## Methods




```text
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`_begin_handle_action<class_EditorNode3DGizmo_private_method__begin_handle_action>`\ (\ id\: :ref:`int<class_int>`, secondary\: :ref:`bool<class_bool>`\ ) |virtual|                                                                                                                                                        |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`_commit_handle<class_EditorNode3DGizmo_private_method__commit_handle>`\ (\ id\: :ref:`int<class_int>`, secondary\: :ref:`bool<class_bool>`, restore\: :ref:`Variant<class_Variant>`, cancel\: :ref:`bool<class_bool>`\ ) |virtual|                                                                                         |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`_commit_subgizmos<class_EditorNode3DGizmo_private_method__commit_subgizmos>`\ (\ ids\: :ref:`PackedInt32Array<class_PackedInt32Array>`, restores\: :ref:`Array<class_Array>`\[:ref:`Transform3D<class_Transform3D>`\], cancel\: :ref:`bool<class_bool>`\ ) |virtual|                                                       |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                   | :ref:`_get_handle_name<class_EditorNode3DGizmo_private_method__get_handle_name>`\ (\ id\: :ref:`int<class_int>`, secondary\: :ref:`bool<class_bool>`\ ) |virtual| |const|                                                                                                                                                        |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                                 | :ref:`_get_handle_value<class_EditorNode3DGizmo_private_method__get_handle_value>`\ (\ id\: :ref:`int<class_int>`, secondary\: :ref:`bool<class_bool>`\ ) |virtual| |const|                                                                                                                                                      |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`                         | :ref:`_get_subgizmo_transform<class_EditorNode3DGizmo_private_method__get_subgizmo_transform>`\ (\ id\: :ref:`int<class_int>`\ ) |virtual| |const|                                                                                                                                                                               |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                       | :ref:`_is_handle_highlighted<class_EditorNode3DGizmo_private_method__is_handle_highlighted>`\ (\ id\: :ref:`int<class_int>`, secondary\: :ref:`bool<class_bool>`\ ) |virtual| |const|                                                                                                                                            |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`_redraw<class_EditorNode3DGizmo_private_method__redraw>`\ (\ ) |virtual|                                                                                                                                                                                                                                                   |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`_set_handle<class_EditorNode3DGizmo_private_method__set_handle>`\ (\ id\: :ref:`int<class_int>`, secondary\: :ref:`bool<class_bool>`, camera\: :ref:`Camera3D<class_Camera3D>`, point\: :ref:`Vector2<class_Vector2>`\ ) |virtual|                                                                                         |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`_set_subgizmo_transform<class_EditorNode3DGizmo_private_method__set_subgizmo_transform>`\ (\ id\: :ref:`int<class_int>`, transform\: :ref:`Transform3D<class_Transform3D>`\ ) |virtual|                                                                                                                                    |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`               | :ref:`_subgizmos_intersect_frustum<class_EditorNode3DGizmo_private_method__subgizmos_intersect_frustum>`\ (\ camera\: :ref:`Camera3D<class_Camera3D>`, frustum\: :ref:`Array<class_Array>`\[:ref:`Plane<class_Plane>`\]\ ) |virtual| |const|                                                                                     |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                         | :ref:`_subgizmos_intersect_ray<class_EditorNode3DGizmo_private_method__subgizmos_intersect_ray>`\ (\ camera\: :ref:`Camera3D<class_Camera3D>`, point\: :ref:`Vector2<class_Vector2>`\ ) |virtual| |const|                                                                                                                        |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`add_collision_segments<class_EditorNode3DGizmo_method_add_collision_segments>`\ (\ segments\: :ref:`PackedVector3Array<class_PackedVector3Array>`\ )                                                                                                                                                                       |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`add_collision_triangles<class_EditorNode3DGizmo_method_add_collision_triangles>`\ (\ triangles\: :ref:`TriangleMesh<class_TriangleMesh>`\ )                                                                                                                                                                                |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`add_handles<class_EditorNode3DGizmo_method_add_handles>`\ (\ handles\: :ref:`PackedVector3Array<class_PackedVector3Array>`, material\: :ref:`Material<class_Material>`, ids\: :ref:`PackedInt32Array<class_PackedInt32Array>`, billboard\: :ref:`bool<class_bool>` = false, secondary\: :ref:`bool<class_bool>` = false\ ) |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`add_lines<class_EditorNode3DGizmo_method_add_lines>`\ (\ lines\: :ref:`PackedVector3Array<class_PackedVector3Array>`, material\: :ref:`Material<class_Material>`, billboard\: :ref:`bool<class_bool>` = false, modulate\: :ref:`Color<class_Color>` = Color(1, 1, 1, 1)\ )                                                 |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`add_mesh<class_EditorNode3DGizmo_method_add_mesh>`\ (\ mesh\: :ref:`Mesh<class_Mesh>`, material\: :ref:`Material<class_Material>` = null, transform\: :ref:`Transform3D<class_Transform3D>` = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0), skeleton\: :ref:`SkinReference<class_SkinReference>` = null\ )              |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`add_unscaled_billboard<class_EditorNode3DGizmo_method_add_unscaled_billboard>`\ (\ material\: :ref:`Material<class_Material>`, default_scale\: :ref:`float<class_float>` = 1, modulate\: :ref:`Color<class_Color>` = Color(1, 1, 1, 1)\ )                                                                                  |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`clear<class_EditorNode3DGizmo_method_clear>`\ (\ )                                                                                                                                                                                                                                                                         |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Node3D<class_Node3D>`                                   | :ref:`get_node_3d<class_EditorNode3DGizmo_method_get_node_3d>`\ (\ ) |const|                                                                                                                                                                                                                                                     |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`EditorNode3DGizmoPlugin<class_EditorNode3DGizmoPlugin>` | :ref:`get_plugin<class_EditorNode3DGizmo_method_get_plugin>`\ (\ ) |const|                                                                                                                                                                                                                                                       |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`               | :ref:`get_subgizmo_selection<class_EditorNode3DGizmo_method_get_subgizmo_selection>`\ (\ ) |const|                                                                                                                                                                                                                               |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                       | :ref:`is_subgizmo_selected<class_EditorNode3DGizmo_method_is_subgizmo_selected>`\ (\ id\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                       |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`set_hidden<class_EditorNode3DGizmo_method_set_hidden>`\ (\ hidden\: :ref:`bool<class_bool>`\ )                                                                                                                                                                                                                             |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`set_node_3d<class_EditorNode3DGizmo_method_set_node_3d>`\ (\ node\: :ref:`Node<class_Node>`\ )                                                                                                                                                                                                                             |
+---------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **_begin_handle_action**\ (\ id\: [int](class_int.md), secondary\: [bool](class_bool.md)\ ) |virtual| `🔗`


	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **_commit_handle**\ (\ id\: [int](class_int.md), secondary\: [bool](class_bool.md), restore\: [Variant](class_variant.md), cancel\: [bool](class_bool.md)\ ) |virtual| `🔗`

Override this method to commit a handle being edited (handles must have been previously added by `add_handles()`). This usually means creating an [UndoRedo](class_undoredo.md) action for the change, using the current handle value as "do" and the `restore` argument as "undo".

If the `cancel` argument is `true`, the `restore` value should be directly set, without any [UndoRedo](class_undoredo.md) action.

The `secondary` argument is `true` when the committed handle is secondary (see `add_handles()` for more information).


----



|void| **_commit_subgizmos**\ (\ ids\: [PackedInt32Array](class_packedint32array.md), restores\: [Array](class_array.md)\[[Transform3D](class_transform3d.md)\], cancel\: [bool](class_bool.md)\ ) |virtual| `🔗`

Override this method to commit a group of subgizmos being edited (see `_subgizmos_intersect_ray()` and `_subgizmos_intersect_frustum()`). This usually means creating an [UndoRedo](class_undoredo.md) action for the change, using the current transforms as "do" and the `restores` transforms as "undo".

If the `cancel` argument is `true`, the `restores` transforms should be directly set, without any [UndoRedo](class_undoredo.md) action.


----




Override this method to return the name of an edited handle (handles must have been previously added by `add_handles()`). Handles can be named for reference to the user when editing.

The `secondary` argument is `true` when the requested handle is secondary (see `add_handles()` for more information).


----




Override this method to return the current value of a handle. This value will be requested at the start of an edit and used as the `restore` argument in `_commit_handle()`.

The `secondary` argument is `true` when the requested handle is secondary (see `add_handles()` for more information).


----




Override this method to return the current transform of a subgizmo. This transform will be requested at the start of an edit and used as the `restore` argument in `_commit_subgizmos()`.


----




Override this method to return `true` whenever the given handle should be highlighted in the editor.

The `secondary` argument is `true` when the requested handle is secondary (see `add_handles()` for more information).


----



|void| **_redraw**\ (\ ) |virtual| `🔗`

Override this method to add all the gizmo elements whenever a gizmo update is requested. It's common to call `clear()` at the beginning of this method and then add visual elements depending on the node's properties.


----



|void| **_set_handle**\ (\ id\: [int](class_int.md), secondary\: [bool](class_bool.md), camera\: [Camera3D](class_camera3d.md), point\: [Vector2](class_vector2.md)\ ) |virtual| `🔗`

Override this method to update the node properties when the user drags a gizmo handle (previously added with `add_handles()`). The provided `point` is the mouse position in screen coordinates and the `camera` can be used to convert it to raycasts.

The `secondary` argument is `true` when the edited handle is secondary (see `add_handles()` for more information).


----



|void| **_set_subgizmo_transform**\ (\ id\: [int](class_int.md), transform\: [Transform3D](class_transform3d.md)\ ) |virtual| `🔗`

Override this method to update the node properties during subgizmo editing (see `_subgizmos_intersect_ray()` and `_subgizmos_intersect_frustum()`). The `transform` is given in the [Node3D](class_node3d.md)'s local coordinate system.


----




Override this method to allow selecting subgizmos using mouse drag box selection. Given a `camera` and a `frustum`, this method should return which subgizmos are contained within the frustum. The `frustum` argument consists of an array with all the [Plane](class_plane.md)\ s that make up the selection frustum. The returned value should contain a list of unique subgizmo identifiers, which can have any non-negative value and will be used in other virtual methods like `_get_subgizmo_transform()` or `_commit_subgizmos()`.


----




Override this method to allow selecting subgizmos using mouse clicks. Given a `camera` and a `point` in screen coordinates, this method should return which subgizmo should be selected. The returned value should be a unique subgizmo identifier, which can have any non-negative value and will be used in other virtual methods like `_get_subgizmo_transform()` or `_commit_subgizmos()`.


----



|void| **add_collision_segments**\ (\ segments\: [PackedVector3Array](class_packedvector3array.md)\ ) `🔗`

Adds the specified `segments` to the gizmo's collision shape for picking. Call this method during `_redraw()`.


----



|void| **add_collision_triangles**\ (\ triangles\: [TriangleMesh](class_trianglemesh.md)\ ) `🔗`

Adds collision triangles to the gizmo for picking. A [TriangleMesh](class_trianglemesh.md) can be generated from a regular [Mesh](class_mesh.md) too. Call this method during `_redraw()`.


----



|void| **add_handles**\ (\ handles\: [PackedVector3Array](class_packedvector3array.md), material\: [Material](class_material.md), ids\: [PackedInt32Array](class_packedint32array.md), billboard\: [bool](class_bool.md) = false, secondary\: [bool](class_bool.md) = false\ ) `🔗`

Adds a list of handles (points) which can be used to edit the properties of the gizmo's [Node3D](class_node3d.md). The `ids` argument can be used to specify a custom identifier for each handle, if an empty array is passed, the ids will be assigned automatically from the `handles` argument order.

The `secondary` argument marks the added handles as secondary, meaning they will normally have lower selection priority than regular handles. When the user is holding the shift key secondary handles will switch to have higher priority than regular handles. This change in priority can be used to place multiple handles at the same point while still giving the user control on their selection.

There are virtual methods which will be called upon editing of these handles. Call this method during `_redraw()`.


----



|void| **add_lines**\ (\ lines\: [PackedVector3Array](class_packedvector3array.md), material\: [Material](class_material.md), billboard\: [bool](class_bool.md) = false, modulate\: [Color](class_color.md) = Color(1, 1, 1, 1)\ ) `🔗`

Adds lines to the gizmo (as sets of 2 points), with a given material. The lines are used for visualizing the gizmo. Call this method during `_redraw()`.


----



|void| **add_mesh**\ (\ mesh\: [Mesh](class_mesh.md), material\: [Material](class_material.md) = null, transform\: [Transform3D](class_transform3d.md) = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0), skeleton\: [SkinReference](class_skinreference.md) = null\ ) `🔗`

Adds a mesh to the gizmo with the specified `material`, local `transform` and `skeleton`. Call this method during `_redraw()`.


----



|void| **add_unscaled_billboard**\ (\ material\: [Material](class_material.md), default_scale\: [float](class_float.md) = 1, modulate\: [Color](class_color.md) = Color(1, 1, 1, 1)\ ) `🔗`

Adds an unscaled billboard for visualization and selection. Call this method during `_redraw()`.


----



|void| **clear**\ (\ ) `🔗`

Removes everything in the gizmo including meshes, collisions and handles.


----




Returns the [Node3D](class_node3d.md) node associated with this gizmo.


----




Returns the [EditorNode3DGizmoPlugin](class_editornode3dgizmoplugin.md) that owns this gizmo. It's useful to retrieve materials using [EditorNode3DGizmoPlugin.get_material()](class_editornode3dgizmoplugin.md).


----




Returns a list of the currently selected subgizmos. Can be used to highlight selected elements during `_redraw()`.


----




Returns `true` if the given subgizmo is currently selected. Can be used to highlight selected elements during `_redraw()`.


----



|void| **set_hidden**\ (\ hidden\: [bool](class_bool.md)\ ) `🔗`

Sets the gizmo's hidden state. If `true`, the gizmo will be hidden. If `false`, it will be shown.


----



|void| **set_node_3d**\ (\ node\: [Node](class_node.md)\ ) `🔗`

Sets the reference [Node3D](class_node3d.md) node for the gizmo. `node` must inherit from [Node3D](class_node3d.md).

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Node3D](class_node3d.md) · [EditorNode3DGizmoPlugin](class_editornode3dgizmoplugin.md) · [int](class_int.md) · [bool](class_bool.md) · [Variant](class_variant.md) · [PackedInt32Array](class_packedint32array.md) · [Array](class_array.md) · [Transform3D](class_transform3d.md) · [String](class_string.md) · [Camera3D](class_camera3d.md) · [Vector2](class_vector2.md) · [Plane](class_plane.md) · [PackedVector3Array](class_packedvector3array.md) · [TriangleMesh](class_trianglemesh.md) · [Material](class_material.md) · [Color](class_color.md) · [Mesh](class_mesh.md) · [SkinReference](class_skinreference.md) · [float](class_float.md) · [Node](class_node.md) · [UndoRedo](class_undoredo.md)
