---
title: "Godot 4.7 - CameraServer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_cameraserver.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_cameraserver.rst) · [Unmodified local source](../../Source%20Files/classes/class_cameraserver.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CameraServer


**Inherits:** [Object](class_object.md)

Server keeping track of different cameras accessible in Godot.



## Description


The **CameraServer** keeps track of different cameras accessible in Godot. These are external cameras such as webcams or the cameras on your phone.

It is notably used to provide AR modules with a video feed from the camera.

**Note:** This class is currently only implemented on Linux, Android, macOS, and iOS. On other platforms no [CameraFeed](class_camerafeed.md)\ s will be available. To get a [CameraFeed](class_camerafeed.md) on iOS, enable [EditorExportPlatformIOS.modules/camera](class_editorexportplatformios.md).



## Properties




```text
+-------------------------+-----------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`monitoring_feeds<class_CameraServer_property_monitoring_feeds>` | ``false`` |
+-------------------------+-----------------------------------------------------------------------+-----------+
```




## Methods




```text
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_feed<class_CameraServer_method_add_feed>`\ (\ feed\: :ref:`CameraFeed<class_CameraFeed>`\ )       |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`CameraFeed<class_CameraFeed>`\] | :ref:`feeds<class_CameraServer_method_feeds>`\ (\ )                                                         |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+
| :ref:`CameraFeed<class_CameraFeed>`                              | :ref:`get_feed<class_CameraServer_method_get_feed>`\ (\ index\: :ref:`int<class_int>`\ )                    |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                            | :ref:`get_feed_count<class_CameraServer_method_get_feed_count>`\ (\ )                                       |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`remove_feed<class_CameraServer_method_remove_feed>`\ (\ feed\: :ref:`CameraFeed<class_CameraFeed>`\ ) |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**camera_feed_added**\ (\ id\: [int](class_int.md)\ ) `🔗`

Emitted when a [CameraFeed](class_camerafeed.md) is added (e.g. a webcam is plugged in).


----



**camera_feed_removed**\ (\ id\: [int](class_int.md)\ ) `🔗`

Emitted when a [CameraFeed](class_camerafeed.md) is removed (e.g. a webcam is unplugged).


----



**camera_feeds_updated**\ (\ ) `🔗`

Emitted when camera feeds are updated.


----



## Enumerations




enum **FeedImage**: `🔗`




The RGBA camera image.




The [YCbCr](https://en.wikipedia.org/wiki/YCbCr) camera image.




The Y component camera image.




The CbCr component camera image.


----



## Property Descriptions






- |void| **set_monitoring_feeds**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_monitoring_feeds**\ (\ )

If `true`, the server is actively monitoring available camera feeds.

This has a performance cost, so only set it to `true` when you're actively accessing the camera.

**Note:** After setting it to `true`, you can receive updated camera feeds through the `camera_feeds_updated` signal.




```gdscript
func _ready():
    CameraServer.camera_feeds_updated.connect(_on_camera_feeds_updated)
    CameraServer.monitoring_feeds = true

func _on_camera_feeds_updated():
    var feeds = CameraServer.feeds()
```


```csharp
public override void _Ready()
{
    CameraServer.CameraFeedsUpdated += OnCameraFeedsUpdated;
    CameraServer.MonitoringFeeds = true;
}

void OnCameraFeedsUpdated()
{
    var feeds = CameraServer.Feeds();
}
```


----



## Method Descriptions




|void| **add_feed**\ (\ feed\: [CameraFeed](class_camerafeed.md)\ ) `🔗`

Adds the camera `feed` to the camera server.


----




Returns an array of [CameraFeed](class_camerafeed.md)\ s.


----




Returns the [CameraFeed](class_camerafeed.md) corresponding to the camera with the given `index`.


----




Returns the number of [CameraFeed](class_camerafeed.md)\ s registered.


----



|void| **remove_feed**\ (\ feed\: [CameraFeed](class_camerafeed.md)\ ) `🔗`

Removes the specified camera `feed`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [CameraFeed](class_camerafeed.md) · [EditorExportPlatformIOS](class_editorexportplatformios.md) · [bool](class_bool.md) · [Array](class_array.md) · [int](class_int.md)
