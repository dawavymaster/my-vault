---
title: "Godot 4.7 - PhysicsMaterial"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_physicsmaterial.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_physicsmaterial.rst) · [Unmodified local source](../../Source%20Files/classes/class_physicsmaterial.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PhysicsMaterial


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Holds physics-related properties of a surface, namely its roughness and bounciness.



## Description


Holds physics-related properties of a surface, namely its roughness and bounciness. This class is used to apply these properties to a physics body.



## Properties




```text
+---------------------------+------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`absorbent<class_PhysicsMaterial_property_absorbent>` | ``false`` |
+---------------------------+------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`bounce<class_PhysicsMaterial_property_bounce>`       | ``0.0``   |
+---------------------------+------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`friction<class_PhysicsMaterial_property_friction>`   | ``1.0``   |
+---------------------------+------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`rough<class_PhysicsMaterial_property_rough>`         | ``false`` |
+---------------------------+------------------------------------------------------------+-----------+
```



----



## Property Descriptions






- |void| **set_absorbent**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_absorbent**\ (\ )

If `true`, subtracts the bounciness from the colliding object's bounciness instead of adding it.


----





- |void| **set_bounce**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_bounce**\ (\ )

The body's bounciness. Values range from `0` (no bounce) to `1` (full bounciness).

**Note:** Even with `bounce` set to `1.0`, some energy will be lost over time due to linear and angular damping. To have a physics body that preserves all its energy over time, set `bounce` to `1.0`, the body's linear damp mode to **Replace** (if applicable), its linear damp to `0.0`, its angular damp mode to **Replace** (if applicable), and its angular damp to `0.0`.


----





- |void| **set_friction**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_friction**\ (\ )

The body's friction. Values range from `0` (frictionless) to `1` (maximum friction).


----





- |void| **set_rough**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_rough**\ (\ )

If `true`, the physics engine will use the friction of the object marked as "rough" when two objects collide. If `false`, the physics engine will use the lowest friction of all colliding objects instead. If `true` for both colliding objects, the physics engine will use the highest friction.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [bool](class_bool.md) · [float](class_float.md)
