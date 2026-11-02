---
title: "Godot 4.7 - Range"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_range.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_range.rst) · [Unmodified local source](../../Source%20Files/classes/class_range.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Range


**Inherits:** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [EditorSpinSlider](class_editorspinslider.md), [ProgressBar](class_progressbar.md), [ScrollBar](class_scrollbar.md), [Slider](class_slider.md), [SpinBox](class_spinbox.md), [TextureProgressBar](class_textureprogressbar.md)

Abstract base class for controls that represent a number within a range.



## Description


Range is an abstract base class for controls that represent a number within a range, using a configured `step` and `page` size. See e.g. [ScrollBar](class_scrollbar.md) and [Slider](class_slider.md) for examples of higher-level nodes using Range.



## Properties




```text
+--------------------------------------------------------+----------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`allow_greater<class_Range_property_allow_greater>` | ``false``                                                                    |
+--------------------------------------------------------+----------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`allow_lesser<class_Range_property_allow_lesser>`   | ``false``                                                                    |
+--------------------------------------------------------+----------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`exp_edit<class_Range_property_exp_edit>`           | ``false``                                                                    |
+--------------------------------------------------------+----------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`float<class_float>`                              | :ref:`max_value<class_Range_property_max_value>`         | ``100.0``                                                                    |
+--------------------------------------------------------+----------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`float<class_float>`                              | :ref:`min_value<class_Range_property_min_value>`         | ``0.0``                                                                      |
+--------------------------------------------------------+----------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`float<class_float>`                              | :ref:`page<class_Range_property_page>`                   | ``0.0``                                                                      |
+--------------------------------------------------------+----------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`float<class_float>`                              | :ref:`ratio<class_Range_property_ratio>`                 |                                                                              |
+--------------------------------------------------------+----------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`rounded<class_Range_property_rounded>`             | ``false``                                                                    |
+--------------------------------------------------------+----------------------------------------------------------+------------------------------------------------------------------------------+
| |bitfield|\[:ref:`SizeFlags<enum_Control_SizeFlags>`\] | size_flags_vertical                                      | ``0`` (overrides :ref:`Control<class_Control_property_size_flags_vertical>`) |
+--------------------------------------------------------+----------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`float<class_float>`                              | :ref:`step<class_Range_property_step>`                   | ``0.01``                                                                     |
+--------------------------------------------------------+----------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`float<class_float>`                              | :ref:`value<class_Range_property_value>`                 | ``0.0``                                                                      |
+--------------------------------------------------------+----------------------------------------------------------+------------------------------------------------------------------------------+
```




## Methods




```text
+--------+-------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`_value_changed<class_Range_private_method__value_changed>`\ (\ new_value\: :ref:`float<class_float>`\ ) |virtual| |
+--------+-------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`set_value_no_signal<class_Range_method_set_value_no_signal>`\ (\ value\: :ref:`float<class_float>`\ )             |
+--------+-------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`share<class_Range_method_share>`\ (\ with\: :ref:`Node<class_Node>`\ )                                            |
+--------+-------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`unshare<class_Range_method_unshare>`\ (\ )                                                                        |
+--------+-------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**changed**\ (\ ) `🔗`

Emitted when `min_value`, `max_value`, `page`, or `step` change.


----



**value_changed**\ (\ value\: [float](class_float.md)\ ) `🔗`

Emitted when `value` changes. When used on a [Slider](class_slider.md), this is called continuously while dragging (potentially every frame). If you are performing an expensive operation in a function connected to `value_changed`, consider using a *debouncing* [Timer](class_timer.md) to call the function less often.

**Note:** Unlike signals such as [LineEdit.text_changed](class_lineedit.md), `value_changed` is also emitted when `value` is set directly via code.


----



## Property Descriptions






- |void| **set_allow_greater**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_greater_allowed**\ (\ )

If `true`, `value` may be greater than `max_value`.


----





- |void| **set_allow_lesser**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_lesser_allowed**\ (\ )

If `true`, `value` may be less than `min_value`.


----





- |void| **set_exp_ratio**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_ratio_exp**\ (\ )

If `true`, and `min_value` is greater or equal to `0`, `value` will be represented exponentially rather than linearly.


----





- |void| **set_max**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_max**\ (\ )

Maximum value. Range is clamped if `value` is greater than `max_value`.


----





- |void| **set_min**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_min**\ (\ )

Minimum value. Range is clamped if `value` is less than `min_value`.


----





- |void| **set_page**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_page**\ (\ )

Page size. Used mainly for [ScrollBar](class_scrollbar.md). A [ScrollBar](class_scrollbar.md)'s grabber length is the [ScrollBar](class_scrollbar.md)'s size multiplied by `page` over the difference between `min_value` and `max_value`.


----





- |void| **set_as_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_as_ratio**\ (\ )

The value mapped between 0 and 1.


----





- |void| **set_use_rounded_values**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_rounded_values**\ (\ )

If `true`, `value` will always be rounded to the nearest integer.


----





- |void| **set_step**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_step**\ (\ )

If greater than `0.0`, `value` will always be rounded to a multiple of this property's value above `min_value`. For example, if `min_value` is `0.1` and step is `0.2`, then `value` is limited to `0.1`, `0.3`, `0.5`, and so on. If `rounded` is also `true`, `value` will first be rounded to a multiple of this property's value, then rounded to the nearest integer.


----





- |void| **set_value**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_value**\ (\ )

Range's current value. Changing this property (even via code) will trigger `value_changed` signal. Use `set_value_no_signal()` if you want to avoid it.


----



## Method Descriptions




|void| **_value_changed**\ (\ new_value\: [float](class_float.md)\ ) |virtual| `🔗`

Called when the **Range**'s value is changed (following the same conditions as `value_changed`).


----



|void| **set_value_no_signal**\ (\ value\: [float](class_float.md)\ ) `🔗`

Sets the **Range**'s current value to the specified `value`, without emitting the `value_changed` signal.


----



|void| **share**\ (\ with\: [Node](class_node.md)\ ) `🔗`

Binds two **Range**\ s together along with any ranges previously grouped with either of them. When any of range's member variables change, it will share the new value with all other ranges in its group.


----



|void| **unshare**\ (\ ) `🔗`

Stops the **Range** from sharing its member variables with any other.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [EditorSpinSlider](class_editorspinslider.md) · [ProgressBar](class_progressbar.md) · [ScrollBar](class_scrollbar.md) · [Slider](class_slider.md) · [SpinBox](class_spinbox.md) · [TextureProgressBar](class_textureprogressbar.md) · [bool](class_bool.md) · [float](class_float.md) · [Timer](class_timer.md) · [LineEdit](class_lineedit.md)
