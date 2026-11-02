---
title: "Godot 4.7 - OpenXRIPBinding"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxripbinding.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxripbinding.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxripbinding.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRIPBinding


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Defines a binding between an [OpenXRAction](class_openxraction.md) and an XR input or output.



## Description


This binding resource binds an [OpenXRAction](class_openxraction.md) to an input or output. As most controllers have left hand and right versions that are handled by the same interaction profile we can specify multiple bindings. For instance an action "Fire" could be bound to both "/user/hand/left/input/trigger" and "/user/hand/right/input/trigger". This would require two binding entries.



## Properties




```text
+---------------------------------------------------+----------------------------------------------------------------------------+--------+
| :ref:`OpenXRAction<class_OpenXRAction>`           | :ref:`action<class_OpenXRIPBinding_property_action>`                       |        |
+---------------------------------------------------+----------------------------------------------------------------------------+--------+
| :ref:`Array<class_Array>`                         | :ref:`binding_modifiers<class_OpenXRIPBinding_property_binding_modifiers>` | ``[]`` |
+---------------------------------------------------+----------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                       | :ref:`binding_path<class_OpenXRIPBinding_property_binding_path>`           | ``""`` |
+---------------------------------------------------+----------------------------------------------------------------------------+--------+
| :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`paths<class_OpenXRIPBinding_property_paths>`                         |        |
+---------------------------------------------------+----------------------------------------------------------------------------+--------+
```




## Methods




```text
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`add_path<class_OpenXRIPBinding_method_add_path>`\ (\ path\: :ref:`String<class_String>`\ )                            |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
| :ref:`OpenXRActionBindingModifier<class_OpenXRActionBindingModifier>` | :ref:`get_binding_modifier<class_OpenXRIPBinding_method_get_binding_modifier>`\ (\ index\: :ref:`int<class_int>`\ ) |const| |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                 | :ref:`get_binding_modifier_count<class_OpenXRIPBinding_method_get_binding_modifier_count>`\ (\ ) |const|                    |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                 | :ref:`get_path_count<class_OpenXRIPBinding_method_get_path_count>`\ (\ ) |const|                                            |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                               | :ref:`has_path<class_OpenXRIPBinding_method_has_path>`\ (\ path\: :ref:`String<class_String>`\ ) |const|                    |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                | :ref:`remove_path<class_OpenXRIPBinding_method_remove_path>`\ (\ path\: :ref:`String<class_String>`\ )                      |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_action**\ (\ value\: [OpenXRAction](class_openxraction.md)\ )
- [OpenXRAction](class_openxraction.md) **get_action**\ (\ )



----





- |void| **set_binding_modifiers**\ (\ value\: [Array](class_array.md)\ )
- [Array](class_array.md) **get_binding_modifiers**\ (\ )

Binding modifiers for this binding.


----





- |void| **set_binding_path**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_binding_path**\ (\ )

Binding path that defines the input or output bound to `action`.

**Note:** Binding paths are suggestions, an XR runtime may choose to bind the action to a different input or output emulating this input or output.


----





- |void| **set_paths**\ (\ value\: [PackedStringArray](class_packedstringarray.md)\ )
- [PackedStringArray](class_packedstringarray.md) **get_paths**\ (\ )

**Deprecated:** Use `binding_path` instead.

Paths that define the inputs or outputs bound on the device.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedStringArray](class_packedstringarray.md) for more details.


----



## Method Descriptions




|void| **add_path**\ (\ path\: [String](class_string.md)\ ) `🔗`

**Deprecated:** Binding is for a single path.

Add an input/output path to this binding.


----




Get the [OpenXRBindingModifier](https://docs.godotengine.org/en/4.7/classes/class_openxrbindingmodifier.html) at this index.


----




Get the number of binding modifiers for this binding.


----




**Deprecated:** Binding is for a single path.

Get the number of input/output paths in this binding.


----




**Deprecated:** Binding is for a single path.

Returns `true` if this input/output path is part of this binding.


----



|void| **remove_path**\ (\ path\: [String](class_string.md)\ ) `🔗`

**Deprecated:** Binding is for a single path.

Removes this input/output path from this binding.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [OpenXRAction](class_openxraction.md) · [Array](class_array.md) · [String](class_string.md) · [PackedStringArray](class_packedstringarray.md) · [int](class_int.md) · [bool](class_bool.md)
