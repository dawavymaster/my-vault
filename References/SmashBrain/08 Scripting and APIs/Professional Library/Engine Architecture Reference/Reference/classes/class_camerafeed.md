---
title: "Godot 4.7 - CameraFeed"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_camerafeed.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_camerafeed.rst) · [Unmodified local source](../../Source%20Files/classes/class_camerafeed.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CameraFeed


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A camera feed gives you access to a single physical camera attached to your device.



## Description


A camera feed gives you access to a single physical camera attached to your device. When enabled, Godot will start capturing frames from the camera which can then be used. See also [CameraServer](class_cameraserver.md).

**Note:** Many cameras will return YCbCr images which are split into two textures and need to be combined in a shader. Godot does this automatically for you if you set the environment to show the camera image in the background.

**Note:** This class is currently only implemented on Linux, Android, macOS, and iOS. On other platforms no **CameraFeed**\ s will be available. To get a **CameraFeed** on iOS, enable [EditorExportPlatformIOS.modules/camera](class_editorexportplatformios.md).



## Properties




```text
+---------------------------------------+-----------------------------------------------------------------+------------------------------------+
| :ref:`bool<class_bool>`               | :ref:`feed_is_active<class_CameraFeed_property_feed_is_active>` | ``false``                          |
+---------------------------------------+-----------------------------------------------------------------+------------------------------------+
| :ref:`Transform2D<class_Transform2D>` | :ref:`feed_transform<class_CameraFeed_property_feed_transform>` | ``Transform2D(1, 0, 0, -1, 0, 1)`` |
+---------------------------------------+-----------------------------------------------------------------+------------------------------------+
| :ref:`Array<class_Array>`             | :ref:`formats<class_CameraFeed_property_formats>`               | ``[]``                             |
+---------------------------------------+-----------------------------------------------------------------+------------------------------------+
```




## Methods




```text
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`_activate_feed<class_CameraFeed_private_method__activate_feed>`\ (\ ) |virtual|                                                                            |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`_deactivate_feed<class_CameraFeed_private_method__deactivate_feed>`\ (\ ) |virtual|                                                                        |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                         | :ref:`_get_formats<class_CameraFeed_private_method__get_formats>`\ (\ ) |virtual| |const|                                                                        |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`_set_format<class_CameraFeed_private_method__set_format>`\ (\ index\: :ref:`int<class_int>`, parameters\: :ref:`Dictionary<class_Dictionary>`\ ) |virtual| |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`FeedDataType<enum_CameraFeed_FeedDataType>` | :ref:`get_datatype<class_CameraFeed_method_get_datatype>`\ (\ ) |const|                                                                                          |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                             | :ref:`get_id<class_CameraFeed_method_get_id>`\ (\ ) |const|                                                                                                      |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                       | :ref:`get_name<class_CameraFeed_method_get_name>`\ (\ ) |const|                                                                                                  |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`FeedPosition<enum_CameraFeed_FeedPosition>` | :ref:`get_position<class_CameraFeed_method_get_position>`\ (\ ) |const|                                                                                          |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                             | :ref:`get_texture_tex_id<class_CameraFeed_method_get_texture_tex_id>`\ (\ feed_image_type\: :ref:`FeedImage<enum_CameraServer_FeedImage>`\ )                     |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_external<class_CameraFeed_method_set_external>`\ (\ width\: :ref:`int<class_int>`, height\: :ref:`int<class_int>`\ )                                   |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`set_format<class_CameraFeed_method_set_format>`\ (\ index\: :ref:`int<class_int>`, parameters\: :ref:`Dictionary<class_Dictionary>`\ )                     |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_name<class_CameraFeed_method_set_name>`\ (\ name\: :ref:`String<class_String>`\ )                                                                      |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_position<class_CameraFeed_method_set_position>`\ (\ position\: :ref:`FeedPosition<enum_CameraFeed_FeedPosition>`\ )                                    |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_rgb_image<class_CameraFeed_method_set_rgb_image>`\ (\ rgb_image\: :ref:`Image<class_Image>`\ )                                                         |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_ycbcr_image<class_CameraFeed_method_set_ycbcr_image>`\ (\ ycbcr_image\: :ref:`Image<class_Image>`\ )                                                   |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_ycbcr_images<class_CameraFeed_method_set_ycbcr_images>`\ (\ y_image\: :ref:`Image<class_Image>`, cbcr_image\: :ref:`Image<class_Image>`\ )             |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**format_changed**\ (\ ) `🔗`

Emitted when the format has changed.


----



**frame_changed**\ (\ ) `🔗`

Emitted when a new frame is available.


----



## Enumerations




enum **FeedDataType**: `🔗`




No image set for the feed.




Feed supplies RGB images.




Feed supplies YCbCr images that need to be converted to RGB.




Feed supplies separate Y and CbCr images that need to be combined and converted to RGB.




Feed supplies external image.


----



enum **FeedPosition**: `🔗`




Unspecified position.




Camera is mounted at the front of the device.




Camera is mounted at the back of the device.


----



## Property Descriptions






- |void| **set_active**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_active**\ (\ )

If `true`, the feed is active.


----





- |void| **set_transform**\ (\ value\: [Transform2D](class_transform2d.md)\ )
- [Transform2D](class_transform2d.md) **get_transform**\ (\ )

The transform applied to the camera's image.


----





- [Array](class_array.md) **get_formats**\ (\ )

Formats supported by the feed. Each entry is a [Dictionary](class_dictionary.md) describing format parameters.


----



## Method Descriptions





Called when the camera feed is activated.


----



|void| **_deactivate_feed**\ (\ ) |virtual| `🔗`

Called when the camera feed is deactivated.


----




Override this method to define supported formats of the camera feed.


----




Override this method to set the format of the camera feed.


----




Returns feed image data type.


----




Returns the unique ID for this feed.


----




Returns the camera's name.


----




Returns the position of camera on the device.


----




Returns the texture backend ID (usable by some external libraries that need a handle to a texture to write data).


----



|void| **set_external**\ (\ width\: [int](class_int.md), height\: [int](class_int.md)\ ) `🔗`

Sets the feed as external feed provided by another library.


----




Sets the feed format parameters for the given `index` in the `formats` array. Returns `true` on success. By default, the YUYV encoded stream is transformed to `FEED_RGB`. The YUYV encoded stream output format can be changed by setting `parameters`'s `output` entry to one of the following:

- `"separate"` will result in `FEED_YCBCR_SEP`;

- `"grayscale"` will result in desaturated `FEED_RGB`;

- `"copy"` will result in `FEED_YCBCR`.


----



|void| **set_name**\ (\ name\: [String](class_string.md)\ ) `🔗`

Sets the camera's name.


----



|void| **set_position**\ (\ position\: `FeedPosition`\ ) `🔗`

Sets the position of this camera.


----



|void| **set_rgb_image**\ (\ rgb_image\: [Image](class_image.md)\ ) `🔗`

Sets RGB image for this feed.


----



|void| **set_ycbcr_image**\ (\ ycbcr_image\: [Image](class_image.md)\ ) `🔗`

Sets YCbCr image for this feed.


----



|void| **set_ycbcr_images**\ (\ y_image\: [Image](class_image.md), cbcr_image\: [Image](class_image.md)\ ) `🔗`

Sets Y and CbCr images for this feed.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [CameraServer](class_cameraserver.md) · [EditorExportPlatformIOS](class_editorexportplatformios.md) · [bool](class_bool.md) · [Transform2D](class_transform2d.md) · [Array](class_array.md) · [int](class_int.md) · [Dictionary](class_dictionary.md) · [String](class_string.md) · [Image](class_image.md)
