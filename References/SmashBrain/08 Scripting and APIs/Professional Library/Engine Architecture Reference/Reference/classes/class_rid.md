---
title: "Godot 4.7 - RID"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_rid.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_rid.rst) · [Unmodified local source](../../Source%20Files/classes/class_rid.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RID


A handle for a [Resource](class_resource.md)'s unique identifier.



## Description


The RID [Variant](class_variant.md) type is used to access a low-level resource by its unique ID. RIDs are opaque, which means they do not grant access to the resource by themselves. They are used by the low-level server classes, such as [DisplayServer](class_displayserver.md), [RenderingServer](class_renderingserver.md), [TextServer](class_textserver.md), etc.

A low-level resource may correspond to a high-level [Resource](class_resource.md), such as [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) or [Mesh](class_mesh.md).

**Note:** RIDs are only useful during the current session. It won't correspond to a similar resource if sent over a network, or loaded from a file at a later time.

**Note:** In a boolean context, an RID will evaluate to `false` if it has the invalid ID `0`. Otherwise, an RID will always evaluate to `true`. This is equivalent to calling `is_valid()`.


**Note:** 


	There are notable differences when using this API with C#. See [doc_c_sharp_differences](../tutorials/scripting/c_sharp/c_sharp_differences.md) for more information.



## Constructors




```text
+-----------------------+---------------------------------------------------------------------------+
| :ref:`RID<class_RID>` | :ref:`RID<class_RID_constructor_RID>`\ (\ )                               |
+-----------------------+---------------------------------------------------------------------------+
| :ref:`RID<class_RID>` | :ref:`RID<class_RID_constructor_RID>`\ (\ from\: :ref:`RID<class_RID>`\ ) |
+-----------------------+---------------------------------------------------------------------------+
```




## Methods




```text
+-------------------------+----------------------------------------------------------+
| :ref:`int<class_int>`   | :ref:`get_id<class_RID_method_get_id>`\ (\ ) |const|     |
+-------------------------+----------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_valid<class_RID_method_is_valid>`\ (\ ) |const| |
+-------------------------+----------------------------------------------------------+
```




## Operators




```text
+-------------------------+--------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`operator !=<class_RID_operator_neq_RID>`\ (\ right\: :ref:`RID<class_RID>`\ )  |
+-------------------------+--------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`operator \<<class_RID_operator_lt_RID>`\ (\ right\: :ref:`RID<class_RID>`\ )   |
+-------------------------+--------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`operator \<=<class_RID_operator_lte_RID>`\ (\ right\: :ref:`RID<class_RID>`\ ) |
+-------------------------+--------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`operator ==<class_RID_operator_eq_RID>`\ (\ right\: :ref:`RID<class_RID>`\ )   |
+-------------------------+--------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`operator ><class_RID_operator_gt_RID>`\ (\ right\: :ref:`RID<class_RID>`\ )    |
+-------------------------+--------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`operator >=<class_RID_operator_gte_RID>`\ (\ right\: :ref:`RID<class_RID>`\ )  |
+-------------------------+--------------------------------------------------------------------------------------+
```



----



## Constructor Descriptions





Constructs an empty **RID** with the invalid ID `0`.


----



Constructs an **RID** as a copy of the given **RID**.


----



## Method Descriptions





Returns the ID of the referenced low-level resource.


----




Returns `true` if the **RID** is not `0`.


----



## Operator Descriptions





Returns `true` if the **RID**\ s are not equal.


----




Returns `true` if the **RID**'s ID is less than `right`'s ID.


----




Returns `true` if the **RID**'s ID is less than or equal to `right`'s ID.


----




Returns `true` if both **RID**\ s are equal, which means they both refer to the same low-level resource.


----




Returns `true` if the **RID**'s ID is greater than `right`'s ID.


----




Returns `true` if the **RID**'s ID is greater than or equal to `right`'s ID.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [Variant](class_variant.md) · [DisplayServer](class_displayserver.md) · [RenderingServer](class_renderingserver.md) · [TextServer](class_textserver.md) · [Mesh](class_mesh.md) · [C# API differences to GDScript](../tutorials/scripting/c_sharp/c_sharp_differences.md) · [int](class_int.md) · [bool](class_bool.md)
