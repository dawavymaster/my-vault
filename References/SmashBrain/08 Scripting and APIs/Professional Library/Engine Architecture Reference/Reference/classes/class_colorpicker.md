---
title: "Godot 4.7 - ColorPicker"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "mathematics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_colorpicker.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_colorpicker.rst) · [Unmodified local source](../../Source%20Files/classes/class_colorpicker.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ColorPicker


**Inherits:** [VBoxContainer](https://docs.godotengine.org/en/4.7/classes/class_vboxcontainer.html) **<** [BoxContainer](class_boxcontainer.md) **<** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A widget that provides an interface for selecting or modifying a color.



## Description


A widget that provides an interface for selecting or modifying a color. It can optionally provide functionalities like a color sampler (eyedropper), color modes, and presets.

**Note:** This control is the color picker widget itself. You can use a [ColorPickerButton](class_colorpickerbutton.md) instead if you need a button that brings up a **ColorPicker** in a popup.



## Tutorials


- [Tween Interpolation Demo](https://godotengine.org/asset-library/asset/2733)



## Properties




```text
+----------------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                  | :ref:`can_add_swatches<class_ColorPicker_property_can_add_swatches>`       | ``true``              |
+----------------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`                                | :ref:`color<class_ColorPicker_property_color>`                             | ``Color(1, 1, 1, 1)`` |
+----------------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`ColorModeType<enum_ColorPicker_ColorModeType>`     | :ref:`color_mode<class_ColorPicker_property_color_mode>`                   | ``0``                 |
+----------------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                  | :ref:`color_modes_visible<class_ColorPicker_property_color_modes_visible>` | ``true``              |
+----------------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                  | :ref:`deferred_mode<class_ColorPicker_property_deferred_mode>`             | ``false``             |
+----------------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                  | :ref:`edit_alpha<class_ColorPicker_property_edit_alpha>`                   | ``true``              |
+----------------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                  | :ref:`edit_intensity<class_ColorPicker_property_edit_intensity>`           | ``true``              |
+----------------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                  | :ref:`hex_visible<class_ColorPicker_property_hex_visible>`                 | ``true``              |
+----------------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`PickerShapeType<enum_ColorPicker_PickerShapeType>` | :ref:`picker_shape<class_ColorPicker_property_picker_shape>`               | ``0``                 |
+----------------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                  | :ref:`presets_visible<class_ColorPicker_property_presets_visible>`         | ``true``              |
+----------------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                  | :ref:`sampler_visible<class_ColorPicker_property_sampler_visible>`         | ``true``              |
+----------------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                  | :ref:`sliders_visible<class_ColorPicker_property_sliders_visible>`         | ``true``              |
+----------------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
```




## Methods




```text
+-------------------------------------------------+-------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`add_preset<class_ColorPicker_method_add_preset>`\ (\ color\: :ref:`Color<class_Color>`\ )                   |
+-------------------------------------------------+-------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`add_recent_preset<class_ColorPicker_method_add_recent_preset>`\ (\ color\: :ref:`Color<class_Color>`\ )     |
+-------------------------------------------------+-------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`erase_preset<class_ColorPicker_method_erase_preset>`\ (\ color\: :ref:`Color<class_Color>`\ )               |
+-------------------------------------------------+-------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`erase_recent_preset<class_ColorPicker_method_erase_recent_preset>`\ (\ color\: :ref:`Color<class_Color>`\ ) |
+-------------------------------------------------+-------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedColorArray<class_PackedColorArray>` | :ref:`get_presets<class_ColorPicker_method_get_presets>`\ (\ ) |const|                                            |
+-------------------------------------------------+-------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedColorArray<class_PackedColorArray>` | :ref:`get_recent_presets<class_ColorPicker_method_get_recent_presets>`\ (\ ) |const|                              |
+-------------------------------------------------+-------------------------------------------------------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Color<class_Color>`         | :ref:`focused_not_editing_cursor_color<class_ColorPicker_theme_color_focused_not_editing_cursor_color>` | ``Color(1, 1, 1, 0.275)`` |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`int<class_int>`             | :ref:`center_slider_grabbers<class_ColorPicker_theme_constant_center_slider_grabbers>`                  | ``1``                     |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`int<class_int>`             | :ref:`h_width<class_ColorPicker_theme_constant_h_width>`                                                | ``30``                    |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`int<class_int>`             | :ref:`label_width<class_ColorPicker_theme_constant_label_width>`                                        | ``10``                    |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`int<class_int>`             | :ref:`margin<class_ColorPicker_theme_constant_margin>`                                                  | ``4``                     |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`int<class_int>`             | :ref:`sv_height<class_ColorPicker_theme_constant_sv_height>`                                            | ``256``                   |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`int<class_int>`             | :ref:`sv_width<class_ColorPicker_theme_constant_sv_width>`                                              | ``256``                   |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`add_preset<class_ColorPicker_theme_icon_add_preset>`                                              |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`bar_arrow<class_ColorPicker_theme_icon_bar_arrow>`                                                |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`color_copy<class_ColorPicker_theme_icon_color_copy>`                                              |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`color_hue<class_ColorPicker_theme_icon_color_hue>`                                                |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`color_script<class_ColorPicker_theme_icon_color_script>`                                          |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`expanded_arrow<class_ColorPicker_theme_icon_expanded_arrow>`                                      |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`folded_arrow<class_ColorPicker_theme_icon_folded_arrow>`                                          |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`menu_option<class_ColorPicker_theme_icon_menu_option>`                                            |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`overbright_indicator<class_ColorPicker_theme_icon_overbright_indicator>`                          |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`picker_cursor<class_ColorPicker_theme_icon_picker_cursor>`                                        |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`picker_cursor_bg<class_ColorPicker_theme_icon_picker_cursor_bg>`                                  |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`sample_bg<class_ColorPicker_theme_icon_sample_bg>`                                                |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`sample_revert<class_ColorPicker_theme_icon_sample_revert>`                                        |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`screen_picker<class_ColorPicker_theme_icon_screen_picker>`                                        |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`shape_circle<class_ColorPicker_theme_icon_shape_circle>`                                          |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`shape_rect<class_ColorPicker_theme_icon_shape_rect>`                                              |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`shape_rect_wheel<class_ColorPicker_theme_icon_shape_rect_wheel>`                                  |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`picker_focus_circle<class_ColorPicker_theme_style_picker_focus_circle>`                           |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`picker_focus_rectangle<class_ColorPicker_theme_style_picker_focus_rectangle>`                     |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`sample_focus<class_ColorPicker_theme_style_sample_focus>`                                         |                           |
+-----------------------------------+---------------------------------------------------------------------------------------------------------+---------------------------+
```



----



## Signals




**color_changed**\ (\ color\: [Color](class_color.md)\ ) `🔗`

Emitted when the color is changed.


----



**preset_added**\ (\ color\: [Color](class_color.md)\ ) `🔗`

Emitted when a preset is added.


----



**preset_removed**\ (\ color\: [Color](class_color.md)\ ) `🔗`

Emitted when a preset is removed.


----



## Enumerations




enum **ColorModeType**: `🔗`




Allows editing the color with Red/Green/Blue sliders in sRGB color space.




Allows editing the color with Hue/Saturation/Value sliders.




**Deprecated:** This is replaced by `MODE_LINEAR`.






Allows editing the color with Red/Green/Blue sliders in linear color space.




Allows editing the color with Hue/Saturation/Lightness sliders.

OKHSL is a new color space similar to HSL but that better match perception by leveraging the Oklab color space which is designed to be simple to use, while doing a good job at predicting perceived lightness, chroma and hue.

\ [Okhsv and Okhsl color spaces](https://bottosson.github.io/posts/colorpicker/)


----



enum **PickerShapeType**: `🔗`




HSV Color Model rectangle color space.




HSV Color Model rectangle color space with a wheel.




HSV Color Model circle color space. Use Saturation as a radius.




HSL OK Color Model circle color space.




The color space shape and the shape select button are hidden. Can't be selected from the shapes popup.




OKHSL Color Model rectangle with constant lightness.




OKHSL Color Model rectangle with constant saturation.


----



## Property Descriptions






- |void| **set_can_add_swatches**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **are_swatches_enabled**\ (\ )

If `true`, it's possible to add presets under Swatches. If `false`, the button to add presets is disabled.


----





- |void| **set_pick_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_pick_color**\ (\ )

The currently selected color.


----





- |void| **set_color_mode**\ (\ value\: `ColorModeType`\ )
- `ColorModeType` **get_color_mode**\ (\ )

The currently selected color mode.


----





- |void| **set_modes_visible**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **are_modes_visible**\ (\ )

If `true`, the color mode buttons are visible.


----





- |void| **set_deferred_mode**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_deferred_mode**\ (\ )

If `true`, the color will apply only after the user releases the mouse button, otherwise it will apply immediately even in mouse motion event (which can cause performance issues).


----





- |void| **set_edit_alpha**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_editing_alpha**\ (\ )

If `true`, shows an alpha channel slider (opacity).


----





- |void| **set_edit_intensity**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_editing_intensity**\ (\ )

If `true`, shows an intensity slider. The intensity is applied as follows: convert the color to linear encoding, multiply it by `2 ** intensity`, and then convert it back to nonlinear sRGB encoding.


----





- |void| **set_hex_visible**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_hex_visible**\ (\ )

If `true`, the hex color code input field is visible.


----





- |void| **set_picker_shape**\ (\ value\: `PickerShapeType`\ )
- `PickerShapeType` **get_picker_shape**\ (\ )

The shape of the color space view.


----





- |void| **set_presets_visible**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **are_presets_visible**\ (\ )

If `true`, the Swatches and Recent Colors presets are visible.


----





- |void| **set_sampler_visible**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_sampler_visible**\ (\ )

If `true`, the color sampler and color preview are visible.


----





- |void| **set_sliders_visible**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **are_sliders_visible**\ (\ )

If `true`, the color sliders are visible.


----



## Method Descriptions




|void| **add_preset**\ (\ color\: [Color](class_color.md)\ ) `🔗`

Adds the given color to a list of color presets. The presets are displayed in the color picker and the user will be able to select them.

**Note:** The presets list is only for *this* color picker.


----



|void| **add_recent_preset**\ (\ color\: [Color](class_color.md)\ ) `🔗`

Adds the given color to a list of color recent presets so that it can be picked later. Recent presets are the colors that were picked recently, a new preset is automatically created and added to recent presets when you pick a new color.

**Note:** The recent presets list is only for *this* color picker.


----



|void| **erase_preset**\ (\ color\: [Color](class_color.md)\ ) `🔗`

Removes the given color from the list of color presets of this color picker.


----



|void| **erase_recent_preset**\ (\ color\: [Color](class_color.md)\ ) `🔗`

Removes the given color from the list of color recent presets of this color picker.


----




Returns the list of colors in the presets of the color picker.


----




Returns the list of colors in the recent presets of the color picker.


----



## Theme Property Descriptions





Color of rectangle or circle drawn when a picker shape part is focused but not editable via keyboard or joypad. Displayed *over* the picker shape, so a partially transparent color should be used to ensure the picker shape remains visible.


----




Overrides the [Slider.center_grabber](class_slider.md) theme property of the sliders.


----




The width of the hue selection slider.


----




The minimum width of the color labels next to sliders.


----




The margin around the **ColorPicker**.


----




The height of the saturation-value selection box.


----




The width of the saturation-value selection box.


----




The icon for the "Add Preset" button.


----




The texture for the arrow grabber.


----




The icon for the button that copies the color in text format to the clipboard.


----




Custom texture for the hue selection slider on the right.


----




The icon for the button that switches color text to hexadecimal.


----




The icon for color preset drop down menu when expanded.


----




The icon for color preset drop down menu when folded.


----




The icon for color preset option menu.


----




The indicator used to signalize that the color value is outside the 0-1 range.


----




The image displayed over the color box/circle (depending on the `picker_shape`), marking the currently selected color.


----




The fill image displayed behind the picker cursor.


----




Background panel for the color preview box (visible when the color is translucent).


----




The icon for the revert button (visible on the middle of the "old" color when it differs from the currently selected color). This icon is modulated with a dark color if the "old" color is bright enough, so the icon should be bright to ensure visibility in both scenarios.


----




The icon for the screen color picker button.


----




The icon for circular picker shapes.


----




The icon for rectangular picker shapes.


----




The icon for rectangular wheel picker shapes.


----




The [StyleBox](class_stylebox.md) used when the circle-shaped part of the picker is focused. Displayed *over* the picker shape, so a partially transparent [StyleBox](class_stylebox.md) should be used to ensure the picker shape remains visible. A [StyleBox](class_stylebox.md) that represents an outline or an underline works well for this purpose. To disable the focus visual effect, assign a [StyleBoxEmpty](https://docs.godotengine.org/en/4.7/classes/class_styleboxempty.html) resource. Note that disabling the focus visual effect will harm keyboard/controller navigation usability, so this is not recommended for accessibility reasons.


----




The [StyleBox](class_stylebox.md) used when the rectangle-shaped part of the picker is focused. Displayed *over* the picker shape, so a partially transparent [StyleBox](class_stylebox.md) should be used to ensure the picker shape remains visible. A [StyleBox](class_stylebox.md) that represents an outline or an underline works well for this purpose. To disable the focus visual effect, assign a [StyleBoxEmpty](https://docs.godotengine.org/en/4.7/classes/class_styleboxempty.html) resource. Note that disabling the focus visual effect will harm keyboard/controller navigation usability, so this is not recommended for accessibility reasons.


----




The [StyleBox](class_stylebox.md) used for the old color sample part when it is focused. Displayed *over* the sample, so a partially transparent [StyleBox](class_stylebox.md) should be used to ensure the picker shape remains visible. A [StyleBox](class_stylebox.md) that represents an outline or an underline works well for this purpose. To disable the focus visual effect, assign a [StyleBoxEmpty](https://docs.godotengine.org/en/4.7/classes/class_styleboxempty.html) resource. Note that disabling the focus visual effect will harm keyboard/controller navigation usability, so this is not recommended for accessibility reasons.

Related: [Mathematics hub](../../Topic%20Hubs/Mathematics.md) · [Library index](../../INDEX.md) · [BoxContainer](class_boxcontainer.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [ColorPickerButton](class_colorpickerbutton.md) · [bool](class_bool.md) · [Color](class_color.md) · [PackedColorArray](class_packedcolorarray.md) · [int](class_int.md) · [Texture2D](class_texture2d.md) · [StyleBox](class_stylebox.md) · [Slider](class_slider.md)
