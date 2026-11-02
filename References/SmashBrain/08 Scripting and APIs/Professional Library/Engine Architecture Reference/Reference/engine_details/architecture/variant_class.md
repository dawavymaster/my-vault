---
title: "Godot 4.7 - Variant class"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "architecture"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/architecture/variant_class.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/architecture/variant_class.rst) · [Unmodified local source](../../../Source%20Files/engine_details/architecture/variant_class.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Variant class



## About


Variant is the most important datatype in Godot. A Variant takes up only 24
bytes on 64-bit platforms (20 bytes on 32-bit platforms) and can store almost
any engine datatype inside of it. Variants are rarely used to hold information
for long periods of time, instead they are used mainly for communication,
editing, serialization and generally moving data around.

A Variant can:

-  Store almost any datatype.
-  Perform operations between many variants (GDScript uses Variant as
   its atomic/native datatype).
-  Be hashed, so it can be compared quickly to other variants.
-  Be used to convert safely between datatypes.
-  Be used to abstract calling methods and their arguments (Godot
   exports all its functions through variants).
-  Be used to defer calls or move data between threads.
-  Be serialized as binary and stored to disk, or transferred via
   network.
-  Be serialized to text and use it for printing values and editable
   settings.
-  Work as an exported property, so the editor can edit it universally.
-  Be used for dictionaries, arrays, parsers, etc.

Basically, thanks to the Variant class, writing Godot itself was a much,
much easier task, as it allows for highly dynamic constructs not common
of C++ with little effort. Become a friend of Variant today.


**Note:** 


    All types within Variant except Nil and Object **cannot** be `null` and
    must always store a valid value. These types within Variant are therefore
    called *non-nullable* types.

    One of the Variant types is *Nil* which can only store the value `null`.
    Therefore, it is possible for a Variant to contain the value `null`, even
    though all Variant types excluding Nil and Object are non-nullable.


### References


-  [core/variant/variant.h](https://github.com/godotengine/godot/blob/master/core/variant/variant.h)


## List of variant types


These types are available in Variant:


```text
+---------------------------------+---------------------------+
| Type                            | Notes                     |
+=================================+===========================+
| Nil (can only store ``null``)   | Nullable type             |
+---------------------------------+---------------------------+
| :ref:`class_bool`               |                           |
+---------------------------------+---------------------------+
| :ref:`class_int`                |                           |
+---------------------------------+---------------------------+
| :ref:`class_float`              |                           |
+---------------------------------+---------------------------+
| :ref:`class_string`             |                           |
+---------------------------------+---------------------------+
| :ref:`class_vector2`            |                           |
+---------------------------------+---------------------------+
| :ref:`class_vector2i`           |                           |
+---------------------------------+---------------------------+
| :ref:`class_rect2`              | 2D counterpart of AABB    |
+---------------------------------+---------------------------+
| :ref:`class_rect2i`             |                           |
+---------------------------------+---------------------------+
| :ref:`class_vector3`            |                           |
+---------------------------------+---------------------------+
| :ref:`class_vector3i`           |                           |
+---------------------------------+---------------------------+
| :ref:`class_transform2d`        |                           |
+---------------------------------+---------------------------+
| :ref:`class_vector4`            |                           |
+---------------------------------+---------------------------+
| :ref:`class_vector4i`           |                           |
+---------------------------------+---------------------------+
| :ref:`class_plane`              |                           |
+---------------------------------+---------------------------+
| :ref:`class_quaternion`         |                           |
+---------------------------------+---------------------------+
| :ref:`class_aabb`               | 3D counterpart of Rect2   |
+---------------------------------+---------------------------+
| :ref:`class_basis`              |                           |
+---------------------------------+---------------------------+
| :ref:`class_transform3d`        |                           |
+---------------------------------+---------------------------+
| :ref:`class_projection`         |                           |
+---------------------------------+---------------------------+
| :ref:`class_color`              |                           |
+---------------------------------+---------------------------+
| :ref:`class_stringname`         |                           |
+---------------------------------+---------------------------+
| :ref:`class_nodepath`           |                           |
+---------------------------------+---------------------------+
| :ref:`class_rid`                |                           |
+---------------------------------+---------------------------+
| :ref:`class_object`             | Nullable type             |
+---------------------------------+---------------------------+
| :ref:`class_callable`           |                           |
+---------------------------------+---------------------------+
| :ref:`class_signal`             |                           |
+---------------------------------+---------------------------+
| :ref:`class_dictionary`         |                           |
+---------------------------------+---------------------------+
| :ref:`class_array`              |                           |
+---------------------------------+---------------------------+
| :ref:`class_packedbytearray`    |                           |
+---------------------------------+---------------------------+
| :ref:`class_packedint32array`   |                           |
+---------------------------------+---------------------------+
| :ref:`class_packedint64array`   |                           |
+---------------------------------+---------------------------+
| :ref:`class_packedfloat32array` |                           |
+---------------------------------+---------------------------+
| :ref:`class_packedfloat64array` |                           |
+---------------------------------+---------------------------+
| :ref:`class_packedstringarray`  |                           |
+---------------------------------+---------------------------+
| :ref:`class_packedvector2array` |                           |
+---------------------------------+---------------------------+
| :ref:`class_packedvector3array` |                           |
+---------------------------------+---------------------------+
| :ref:`class_packedcolorarray`   |                           |
+---------------------------------+---------------------------+
| :ref:`class_packedvector4array` |                           |
+---------------------------------+---------------------------+
```



## Containers: Array and Dictionary


Both [class_array](../../classes/class_array.md) and [class_dictionary](../../classes/class_dictionary.md) are implemented using
variants. A Dictionary can match any datatype used as key to any other datatype.
An Array just holds an array of Variants. Of course, a Variant can also hold a
Dictionary or an Array inside, making it even more flexible.

Modifications to a container will modify all references to
it. A [Mutex](core_types.md) should be created to lock it if


### References


-  [core/variant/dictionary.h](https://github.com/godotengine/godot/blob/master/core/variant/dictionary.h)
-  [core/variant/array.h](https://github.com/godotengine/godot/blob/master/core/variant/array.h)

Related: [Architecture hub](../../../Topic%20Hubs/Architecture.md) · [Library index](../../../INDEX.md) · [bool](../../classes/class_bool.md) · [int](../../classes/class_int.md) · [float](../../classes/class_float.md) · [String](../../classes/class_string.md) · [Vector2](../../classes/class_vector2.md) · [Vector2i](../../classes/class_vector2i.md) · [Rect2](../../classes/class_rect2.md) · [Rect2i](../../classes/class_rect2i.md) · [Vector3](../../classes/class_vector3.md) · [Vector3i](../../classes/class_vector3i.md) · [Transform2D](../../classes/class_transform2d.md) · [Vector4](../../classes/class_vector4.md) · [Vector4i](../../classes/class_vector4i.md) · [Plane](../../classes/class_plane.md) · [Quaternion](../../classes/class_quaternion.md) · [AABB](../../classes/class_aabb.md) · [Basis](../../classes/class_basis.md) · [Transform3D](../../classes/class_transform3d.md) · [Projection](../../classes/class_projection.md) · [Color](../../classes/class_color.md) · [StringName](../../classes/class_stringname.md) · [NodePath](../../classes/class_nodepath.md) · [RID](../../classes/class_rid.md) · [Object](../../classes/class_object.md)
