---
title: "Godot 4.7 - VisualShaderNodeIntParameter"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodeintparameter.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodeintparameter.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodeintparameter.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeIntParameter


**Inherits:** [VisualShaderNodeParameter](class_visualshadernodeparameter.md) **<** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A visual shader node for shader parameter (uniform) of type [int](class_int.md).



## Description


A [VisualShaderNodeParameter](class_visualshadernodeparameter.md) of type [int](class_int.md). Offers additional customization for range of accepted values.



## Properties




```text
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                               | :ref:`default_value<class_VisualShaderNodeIntParameter_property_default_value>`                 | ``0``                   |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                             | :ref:`default_value_enabled<class_VisualShaderNodeIntParameter_property_default_value_enabled>` | ``false``               |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`   | :ref:`enum_names<class_VisualShaderNodeIntParameter_property_enum_names>`                       | ``PackedStringArray()`` |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Hint<enum_VisualShaderNodeIntParameter_Hint>` | :ref:`hint<class_VisualShaderNodeIntParameter_property_hint>`                                   | ``0``                   |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                               | :ref:`max<class_VisualShaderNodeIntParameter_property_max>`                                     | ``100``                 |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                               | :ref:`min<class_VisualShaderNodeIntParameter_property_min>`                                     | ``0``                   |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                               | :ref:`step<class_VisualShaderNodeIntParameter_property_step>`                                   | ``1``                   |
+-----------------------------------------------------+-------------------------------------------------------------------------------------------------+-------------------------+
```



----



## Enumerations




enum **Hint**: `🔗`




The parameter will not constrain its value.




The parameter's value must be within the specified `min`/`max` range.




The parameter's value must be within the specified range, with the given `step` between values.




The parameter uses an enum to associate preset values to names in the editor.




Represents the size of the `Hint` enum.


----



## Property Descriptions






- |void| **set_default_value**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_default_value**\ (\ )

Default value of this parameter, which will be used if not set externally. `default_value_enabled` must be enabled; defaults to `0` otherwise.


----





- |void| **set_default_value_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_default_value_enabled**\ (\ )

If `true`, the node will have a custom default value.


----





- |void| **set_enum_names**\ (\ value\: [PackedStringArray](class_packedstringarray.md)\ )
- [PackedStringArray](class_packedstringarray.md) **get_enum_names**\ (\ )

The names used for the enum select in the editor. `hint` must be `HINT_ENUM` for this to take effect.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedStringArray](class_packedstringarray.md) for more details.


----





- |void| **set_hint**\ (\ value\: `Hint`\ )
- `Hint` **get_hint**\ (\ )

Range hint of this node. Use it to customize valid parameter range.


----





- |void| **set_max**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max**\ (\ )

The maximum value this parameter can take. `hint` must be either `HINT_RANGE` or `HINT_RANGE_STEP` for this to take effect.


----





- |void| **set_min**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_min**\ (\ )

The minimum value this parameter can take. `hint` must be either `HINT_RANGE` or `HINT_RANGE_STEP` for this to take effect.


----





- |void| **set_step**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_step**\ (\ )

The step between parameter's values. Forces the parameter to be a multiple of the given value. `hint` must be `HINT_RANGE_STEP` for this to take effect.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNodeParameter](class_visualshadernodeparameter.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [int](class_int.md) · [bool](class_bool.md) · [PackedStringArray](class_packedstringarray.md)
