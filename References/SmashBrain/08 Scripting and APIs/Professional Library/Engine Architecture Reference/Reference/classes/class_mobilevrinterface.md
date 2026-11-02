---
title: "Godot 4.7 - MobileVRInterface"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_mobilevrinterface.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_mobilevrinterface.rst) · [Unmodified local source](../../Source%20Files/classes/class_mobilevrinterface.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# MobileVRInterface


**Inherits:** [XRInterface](class_xrinterface.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Generic mobile VR implementation.



## Description


This is a generic mobile VR implementation where you need to provide details about the phone and HMD used. It does not rely on any existing framework. This is the most basic interface we have. For the best effect, you need a mobile phone with a gyroscope and accelerometer.

Note that even though there is no positional tracking, the camera will assume the headset is at a height of 1.85 meters. You can change this by setting `eye_height`.

You can initialize this interface as follows:


```text
var interface = XRServer.find_interface("Native mobile")
if interface and interface.initialize():
    get_viewport().use_xr = true
```

**Note:** For Android, [ProjectSettings.input_devices/sensors/enable_accelerometer](class_projectsettings.md), [ProjectSettings.input_devices/sensors/enable_gravity](class_projectsettings.md), [ProjectSettings.input_devices/sensors/enable_gyroscope](class_projectsettings.md) and [ProjectSettings.input_devices/sensors/enable_magnetometer](class_projectsettings.md) must be enabled.



## Properties




```text
+----------------------------------------------------+--------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                          | :ref:`display_to_lens<class_MobileVRInterface_property_display_to_lens>` | ``4.0``                                                                            |
+----------------------------------------------------+--------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                          | :ref:`display_width<class_MobileVRInterface_property_display_width>`     | ``14.5``                                                                           |
+----------------------------------------------------+--------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                          | :ref:`eye_height<class_MobileVRInterface_property_eye_height>`           | ``1.85``                                                                           |
+----------------------------------------------------+--------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                          | :ref:`iod<class_MobileVRInterface_property_iod>`                         | ``6.0``                                                                            |
+----------------------------------------------------+--------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                          | :ref:`k1<class_MobileVRInterface_property_k1>`                           | ``0.215``                                                                          |
+----------------------------------------------------+--------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                          | :ref:`k2<class_MobileVRInterface_property_k2>`                           | ``0.215``                                                                          |
+----------------------------------------------------+--------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>`                          | :ref:`offset_rect<class_MobileVRInterface_property_offset_rect>`         | ``Rect2(0, 0, 1, 1)``                                                              |
+----------------------------------------------------+--------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                          | :ref:`oversample<class_MobileVRInterface_property_oversample>`           | ``1.5``                                                                            |
+----------------------------------------------------+--------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                          | :ref:`vrs_min_radius<class_MobileVRInterface_property_vrs_min_radius>`   | ``20.0``                                                                           |
+----------------------------------------------------+--------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                          | :ref:`vrs_strength<class_MobileVRInterface_property_vrs_strength>`       | ``1.0``                                                                            |
+----------------------------------------------------+--------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`PlayAreaMode<enum_XRInterface_PlayAreaMode>` | xr_play_area_mode                                                        | ``1`` (overrides :ref:`XRInterface<class_XRInterface_property_xr_play_area_mode>`) |
+----------------------------------------------------+--------------------------------------------------------------------------+------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_display_to_lens**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_display_to_lens**\ (\ )

The distance between the display and the lenses inside of the device in centimeters.


----





- |void| **set_display_width**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_display_width**\ (\ )

The width of the display in centimeters.


----





- |void| **set_eye_height**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_eye_height**\ (\ )

The height at which the camera is placed in relation to the ground (i.e. [XROrigin3D](class_xrorigin3d.md) node).


----





- |void| **set_iod**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_iod**\ (\ )

The interocular distance, also known as the interpupillary distance. The distance between the pupils of the left and right eye.


----





- |void| **set_k1**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_k1**\ (\ )

The k1 lens factor is one of the two constants that define the strength of the lens used and directly influences the lens distortion effect.


----





- |void| **set_k2**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_k2**\ (\ )

The k2 lens factor, see k1.


----





- |void| **set_offset_rect**\ (\ value\: [Rect2](class_rect2.md)\ )
- [Rect2](class_rect2.md) **get_offset_rect**\ (\ )

Set the offset rect relative to the area being rendered. A length of 1 represents the whole rendering area on that axis.


----





- |void| **set_oversample**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_oversample**\ (\ )

The oversample setting. Because of the lens distortion we have to render our buffers at a higher resolution then the screen can natively handle. A value between 1.5 and 2.0 often provides good results but at the cost of performance.


----





- |void| **set_vrs_min_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_vrs_min_radius**\ (\ )

The minimum radius around the focal point where full quality is guaranteed if VRS is used as a percentage of screen size.

**Note:** Mobile and Forward+ renderers only. Requires [Viewport.vrs_mode](class_viewport.md) to be set to [Viewport.VRS_XR](class_viewport.md).


----





- |void| **set_vrs_strength**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_vrs_strength**\ (\ )

The strength used to calculate the VRS density map. The greater this value, the more noticeable VRS is. This improves performance at the cost of quality.

**Note:** Mobile and Forward+ renderers only. Requires [Viewport.vrs_mode](class_viewport.md) to be set to [Viewport.VRS_XR](class_viewport.md).

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [XRInterface](class_xrinterface.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ProjectSettings](class_projectsettings.md) · [float](class_float.md) · [Rect2](class_rect2.md) · [XROrigin3D](class_xrorigin3d.md) · [Viewport](class_viewport.md)
