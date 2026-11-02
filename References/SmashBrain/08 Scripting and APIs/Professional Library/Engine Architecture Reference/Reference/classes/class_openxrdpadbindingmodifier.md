---
title: "Godot 4.7 - OpenXRDpadBindingModifier"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxrdpadbindingmodifier.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxrdpadbindingmodifier.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxrdpadbindingmodifier.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRDpadBindingModifier


**Inherits:** [OpenXRIPBindingModifier](https://docs.godotengine.org/en/4.7/classes/class_openxripbindingmodifier.html) **<** [OpenXRBindingModifier](https://docs.godotengine.org/en/4.7/classes/class_openxrbindingmodifier.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

The DPad binding modifier converts an axis input to a dpad output.



## Description


The DPad binding modifier converts an axis input to a dpad output, emulating a DPad. New input paths for each dpad direction will be added to the interaction profile. When bound to actions the DPad emulation will be activated. You should **not** combine dpad inputs with normal inputs in the same action set for the same control, this will result in an error being returned when suggested bindings are submitted to OpenXR.

See [XR_EXT_dpad_binding](https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html#XR_EXT_dpad_binding) for in-depth details.

**Note:** If the DPad binding modifier extension is enabled, all dpad binding paths will be available in the action map. Adding the modifier to an interaction profile allows you to further customize the behavior.



## Properties




```text
+-------------------------------------------------+----------------------------------------------------------------------------------------+---------------+
| :ref:`OpenXRActionSet<class_OpenXRActionSet>`   | :ref:`action_set<class_OpenXRDpadBindingModifier_property_action_set>`                 |               |
+-------------------------------------------------+----------------------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`                       | :ref:`center_region<class_OpenXRDpadBindingModifier_property_center_region>`           | ``0.1``       |
+-------------------------------------------------+----------------------------------------------------------------------------------------+---------------+
| :ref:`String<class_String>`                     | :ref:`input_path<class_OpenXRDpadBindingModifier_property_input_path>`                 | ``""``        |
+-------------------------------------------------+----------------------------------------------------------------------------------------+---------------+
| :ref:`bool<class_bool>`                         | :ref:`is_sticky<class_OpenXRDpadBindingModifier_property_is_sticky>`                   | ``false``     |
+-------------------------------------------------+----------------------------------------------------------------------------------------+---------------+
| :ref:`OpenXRHapticBase<class_OpenXRHapticBase>` | :ref:`off_haptic<class_OpenXRDpadBindingModifier_property_off_haptic>`                 |               |
+-------------------------------------------------+----------------------------------------------------------------------------------------+---------------+
| :ref:`OpenXRHapticBase<class_OpenXRHapticBase>` | :ref:`on_haptic<class_OpenXRDpadBindingModifier_property_on_haptic>`                   |               |
+-------------------------------------------------+----------------------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`                       | :ref:`threshold<class_OpenXRDpadBindingModifier_property_threshold>`                   | ``0.6``       |
+-------------------------------------------------+----------------------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`                       | :ref:`threshold_released<class_OpenXRDpadBindingModifier_property_threshold_released>` | ``0.4``       |
+-------------------------------------------------+----------------------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`                       | :ref:`wedge_angle<class_OpenXRDpadBindingModifier_property_wedge_angle>`               | ``1.5707964`` |
+-------------------------------------------------+----------------------------------------------------------------------------------------+---------------+
```



----



## Property Descriptions






- |void| **set_action_set**\ (\ value\: [OpenXRActionSet](class_openxractionset.md)\ )
- [OpenXRActionSet](class_openxractionset.md) **get_action_set**\ (\ )

Action set for which this dpad binding modifier is active.


----





- |void| **set_center_region**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_center_region**\ (\ )

Center region in which our center position of our dpad return `true`.


----





- |void| **set_input_path**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_input_path**\ (\ )

Input path for this dpad binding modifier.


----





- |void| **set_is_sticky**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_is_sticky**\ (\ )

If `false`, when the joystick enters a new dpad zone this becomes `true`.

If `true`, when the joystick remains in active dpad zone, this remains `true` even if we overlap with another zone.


----





- |void| **set_off_haptic**\ (\ value\: [OpenXRHapticBase](https://docs.godotengine.org/en/4.7/classes/class_openxrhapticbase.html)\ )
- [OpenXRHapticBase](https://docs.godotengine.org/en/4.7/classes/class_openxrhapticbase.html) **get_off_haptic**\ (\ )

Haptic pulse to emit when the user releases the input.


----





- |void| **set_on_haptic**\ (\ value\: [OpenXRHapticBase](https://docs.godotengine.org/en/4.7/classes/class_openxrhapticbase.html)\ )
- [OpenXRHapticBase](https://docs.godotengine.org/en/4.7/classes/class_openxrhapticbase.html) **get_on_haptic**\ (\ )

Haptic pulse to emit when the user presses the input.


----





- |void| **set_threshold**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_threshold**\ (\ )

When our input value is equal or larger than this value, our dpad in that direction becomes `true`. It stays `true` until it falls under the `threshold_released` value.


----





- |void| **set_threshold_released**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_threshold_released**\ (\ )

When our input value falls below this, our output becomes `false`.


----





- |void| **set_wedge_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_wedge_angle**\ (\ )

The angle of each wedge that identifies the 4 directions of the emulated dpad.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [OpenXRActionSet](class_openxractionset.md) · [float](class_float.md) · [String](class_string.md) · [bool](class_bool.md)
