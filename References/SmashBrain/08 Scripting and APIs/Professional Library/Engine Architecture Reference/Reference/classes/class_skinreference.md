---
title: "Godot 4.7 - SkinReference"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_skinreference.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_skinreference.rst) · [Unmodified local source](../../Source%20Files/classes/class_skinreference.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SkinReference


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A reference-counted holder object for a skeleton RID used in the [RenderingServer](class_renderingserver.md).



## Description


An internal object containing a mapping from a [Skin](class_skin.md) used within the context of a particular [MeshInstance3D](class_meshinstance3d.md) to refer to the skeleton's [RID](class_rid.md) in the RenderingServer.

See also [MeshInstance3D.get_skin_reference()](class_meshinstance3d.md) and [RenderingServer.instance_attach_skeleton()](class_renderingserver.md).

Note that despite the similar naming, the skeleton RID used in the [RenderingServer](class_renderingserver.md) does not have a direct one-to-one correspondence to a [Skeleton3D](class_skeleton3d.md) node.

In particular, a [Skeleton3D](class_skeleton3d.md) node with no [MeshInstance3D](class_meshinstance3d.md) children may be unknown to the [RenderingServer](class_renderingserver.md).

On the other hand, a [Skeleton3D](class_skeleton3d.md) with multiple [MeshInstance3D](class_meshinstance3d.md) nodes which each have different [MeshInstance3D.skin](class_meshinstance3d.md) objects may have multiple SkinReference instances (and hence, multiple skeleton [RID](class_rid.md)\ s).



## Methods




```text
+-------------------------+----------------------------------------------------------------------------+
| :ref:`RID<class_RID>`   | :ref:`get_skeleton<class_SkinReference_method_get_skeleton>`\ (\ ) |const| |
+-------------------------+----------------------------------------------------------------------------+
| :ref:`Skin<class_Skin>` | :ref:`get_skin<class_SkinReference_method_get_skin>`\ (\ ) |const|         |
+-------------------------+----------------------------------------------------------------------------+
```



----



## Method Descriptions





Returns the [RID](class_rid.md) owned by this SkinReference, as returned by [RenderingServer.skeleton_create()](class_renderingserver.md).


----




Returns the [Skin](class_skin.md) connected to this SkinReference. In the case of [MeshInstance3D](class_meshinstance3d.md) with no [MeshInstance3D.skin](class_meshinstance3d.md) assigned, this will reference an internal default [Skin](class_skin.md) owned by that [MeshInstance3D](class_meshinstance3d.md).

Note that a single [Skin](class_skin.md) may have more than one **SkinReference** in the case that it is shared by meshes across multiple [Skeleton3D](class_skeleton3d.md) nodes.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [RenderingServer](class_renderingserver.md) · [Skin](class_skin.md) · [MeshInstance3D](class_meshinstance3d.md) · [RID](class_rid.md) · [Skeleton3D](class_skeleton3d.md)
