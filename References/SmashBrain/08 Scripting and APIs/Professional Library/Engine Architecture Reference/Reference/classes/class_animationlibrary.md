---
title: "Godot 4.7 - AnimationLibrary"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animationlibrary.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animationlibrary.rst) · [Unmodified local source](../../Source%20Files/classes/class_animationlibrary.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimationLibrary


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Container for [Animation](class_animation.md) resources.



## Description


An animation library stores a set of animations accessible through [StringName](class_stringname.md) keys, for use with [AnimationPlayer](class_animationplayer.md) nodes.



## Tutorials


- [Animation tutorial index](https://docs.godotengine.org/en/4.7/tutorials/animation/index.html)



## Methods




```text
+------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                            | :ref:`add_animation<class_AnimationLibrary_method_add_animation>`\ (\ name\: :ref:`StringName<class_StringName>`, animation\: :ref:`Animation<class_Animation>`\ )       |
+------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Animation<class_Animation>`                                | :ref:`get_animation<class_AnimationLibrary_method_get_animation>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                              |
+------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`StringName<class_StringName>`\] | :ref:`get_animation_list<class_AnimationLibrary_method_get_animation_list>`\ (\ ) |const|                                                                                |
+------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                            | :ref:`get_animation_list_size<class_AnimationLibrary_method_get_animation_list_size>`\ (\ ) |const|                                                                      |
+------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`has_animation<class_AnimationLibrary_method_has_animation>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                              |
+------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`remove_animation<class_AnimationLibrary_method_remove_animation>`\ (\ name\: :ref:`StringName<class_StringName>`\ )                                                |
+------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`rename_animation<class_AnimationLibrary_method_rename_animation>`\ (\ name\: :ref:`StringName<class_StringName>`, newname\: :ref:`StringName<class_StringName>`\ ) |
+------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**animation_added**\ (\ anim_name\: [StringName](class_stringname.md)\ ) `🔗`

Emitted when an [Animation](class_animation.md) is added, under the key `anim_name`.


----



**animation_changed**\ (\ anim_name\: [StringName](class_stringname.md)\ ) `🔗`

Emitted when there's a change in one of the animations, e.g. tracks are added, moved or have changed paths. `anim_name` is the key of the animation that was changed.

See also [Resource.changed](class_resource.md), which this acts as a relay for.


----



**animation_removed**\ (\ anim_name\: [StringName](class_stringname.md)\ ) `🔗`

Emitted when an [Animation](class_animation.md) stored with the key `anim_name` is removed.


----



**animation_renamed**\ (\ old_name\: [StringName](class_stringname.md), new_name\: [StringName](class_stringname.md)\ ) `🔗`

Emitted when the key for an [Animation](class_animation.md) is changed, from `old_name` to `new_name`.


----



## Method Descriptions





Adds the `animation` to the library, accessible by the key `name`.


----




Returns the [Animation](class_animation.md) with the key `name`. If the animation does not exist, `null` is returned and an error is logged.


----




Returns the keys for the [Animation](class_animation.md)\ s stored in the library.


----




Returns the key count for the [Animation](class_animation.md)\ s stored in the library.


----




Returns `true` if the library stores an [Animation](class_animation.md) with `name` as the key.


----



|void| **remove_animation**\ (\ name\: [StringName](class_stringname.md)\ ) `🔗`

Removes the [Animation](class_animation.md) with the key `name`.


----



|void| **rename_animation**\ (\ name\: [StringName](class_stringname.md), newname\: [StringName](class_stringname.md)\ ) `🔗`

Changes the key of the [Animation](class_animation.md) associated with the key `name` to `newname`.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Animation](class_animation.md) · [StringName](class_stringname.md) · [AnimationPlayer](class_animationplayer.md) · [@GlobalScope](class_@globalscope.md) · [Array](class_array.md) · [int](class_int.md) · [bool](class_bool.md)
