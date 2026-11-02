---
title: "Godot 4.7 - XRInterface"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_xrinterface.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_xrinterface.rst) · [Unmodified local source](../../Source%20Files/classes/class_xrinterface.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# XRInterface


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [MobileVRInterface](class_mobilevrinterface.md), [OpenXRInterface](class_openxrinterface.md), [WebXRInterface](class_webxrinterface.md), [XRInterfaceExtension](class_xrinterfaceextension.md)

Base class for an XR interface implementation.



## Description


This class needs to be implemented to make an AR or VR platform available to Godot and these should be implemented as C++ modules or GDExtension modules. Part of the interface is exposed to GDScript so you can detect, enable and configure an AR or VR platform.

Interfaces should be written in such a way that simply enabling them will give us a working setup. You can query the available interfaces through [XRServer](class_xrserver.md).



## Tutorials


- [XR documentation index](https://docs.godotengine.org/en/4.7/tutorials/xr/index.html)



## Properties




```text
+--------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                            | :ref:`ar_is_anchor_detection_enabled<class_XRInterface_property_ar_is_anchor_detection_enabled>` | ``false`` |
+--------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`EnvironmentBlendMode<enum_XRInterface_EnvironmentBlendMode>` | :ref:`environment_blend_mode<class_XRInterface_property_environment_blend_mode>`                 | ``0``     |
+--------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                            | :ref:`interface_is_primary<class_XRInterface_property_interface_is_primary>`                     | ``false`` |
+--------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`PlayAreaMode<enum_XRInterface_PlayAreaMode>`                 | :ref:`xr_play_area_mode<class_XRInterface_property_xr_play_area_mode>`                           | ``0``     |
+--------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
```




## Methods




```text
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`get_camera_feed_id<class_XRInterface_method_get_camera_feed_id>`\ (\ )                                                                                                                                                                                                                                                                   |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`get_capabilities<class_XRInterface_method_get_capabilities>`\ (\ ) |const|                                                                                                                                                                                                                                                               |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                    | :ref:`get_name<class_XRInterface_method_get_name>`\ (\ ) |const|                                                                                                                                                                                                                                                                               |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedVector3Array<class_PackedVector3Array>`    | :ref:`get_play_area<class_XRInterface_method_get_play_area>`\ (\ ) |const|                                                                                                                                                                                                                                                                     |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Projection<class_Projection>`                    | :ref:`get_projection_for_view<class_XRInterface_method_get_projection_for_view>`\ (\ view\: :ref:`int<class_int>`, aspect\: :ref:`float<class_float>`, near\: :ref:`float<class_float>`, far\: :ref:`float<class_float>`\ )                                                                                                                    |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                          | :ref:`get_render_target_size<class_XRInterface_method_get_render_target_size>`\ (\ )                                                                                                                                                                                                                                                           |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                              | :ref:`get_supported_environment_blend_modes<class_XRInterface_method_get_supported_environment_blend_modes>`\ (\ )                                                                                                                                                                                                                             |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`                    | :ref:`get_system_info<class_XRInterface_method_get_system_info>`\ (\ )                                                                                                                                                                                                                                                                         |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TrackingStatus<enum_XRInterface_TrackingStatus>` | :ref:`get_tracking_status<class_XRInterface_method_get_tracking_status>`\ (\ ) |const|                                                                                                                                                                                                                                                         |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`                  | :ref:`get_transform_for_view<class_XRInterface_method_get_transform_for_view>`\ (\ view\: :ref:`int<class_int>`, cam_transform\: :ref:`Transform3D<class_Transform3D>`\ )                                                                                                                                                                      |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`get_view_count<class_XRInterface_method_get_view_count>`\ (\ )                                                                                                                                                                                                                                                                           |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`initialize<class_XRInterface_method_initialize>`\ (\ )                                                                                                                                                                                                                                                                                   |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`is_initialized<class_XRInterface_method_is_initialized>`\ (\ ) |const|                                                                                                                                                                                                                                                                   |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`is_passthrough_enabled<class_XRInterface_method_is_passthrough_enabled>`\ (\ )                                                                                                                                                                                                                                                           |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`is_passthrough_supported<class_XRInterface_method_is_passthrough_supported>`\ (\ )                                                                                                                                                                                                                                                       |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`set_environment_blend_mode<class_XRInterface_method_set_environment_blend_mode>`\ (\ mode\: :ref:`EnvironmentBlendMode<enum_XRInterface_EnvironmentBlendMode>`\ )                                                                                                                                                                        |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`set_play_area_mode<class_XRInterface_method_set_play_area_mode>`\ (\ mode\: :ref:`PlayAreaMode<enum_XRInterface_PlayAreaMode>`\ )                                                                                                                                                                                                        |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`start_passthrough<class_XRInterface_method_start_passthrough>`\ (\ )                                                                                                                                                                                                                                                                     |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                 | :ref:`stop_passthrough<class_XRInterface_method_stop_passthrough>`\ (\ )                                                                                                                                                                                                                                                                       |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`supports_play_area_mode<class_XRInterface_method_supports_play_area_mode>`\ (\ mode\: :ref:`PlayAreaMode<enum_XRInterface_PlayAreaMode>`\ )                                                                                                                                                                                              |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                 | :ref:`trigger_haptic_pulse<class_XRInterface_method_trigger_haptic_pulse>`\ (\ action_name\: :ref:`String<class_String>`, tracker_name\: :ref:`StringName<class_StringName>`, frequency\: :ref:`float<class_float>`, amplitude\: :ref:`float<class_float>`, duration_sec\: :ref:`float<class_float>`, delay_sec\: :ref:`float<class_float>`\ ) |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                 | :ref:`uninitialize<class_XRInterface_method_uninitialize>`\ (\ )                                                                                                                                                                                                                                                                               |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**play_area_changed**\ (\ mode\: [int](class_int.md)\ ) `🔗`

Emitted when the play area is changed. This can be a result of the player resetting the boundary or entering a new play area, the player changing the play area mode, the world scale changing or the player resetting their headset orientation.


----



## Enumerations




enum **Capabilities**: `🔗`




No XR capabilities.




This interface can work with normal rendering output (non-HMD based AR).




This interface supports stereoscopic rendering.




This interface supports quad rendering (not yet supported by Godot).




This interface supports VR.




This interface supports AR (video background and real world tracking).




This interface outputs to an external device. If the main viewport is used, the on screen output is an unmodified buffer of either the left or right eye (stretched if the viewport size is not changed to the same aspect ratio of `get_render_target_size()`). Using a separate viewport node frees up the main viewport for other purposes.


----



enum **TrackingStatus**: `🔗`




Tracking is behaving as expected.




Tracking is hindered by excessive motion (the player is moving faster than tracking can keep up).




Tracking is hindered by insufficient features, it's too dark (for camera-based tracking), player is blocked, etc.




We don't know the status of the tracking or this interface does not provide feedback.




Tracking is not functional (camera not plugged in or obscured, lighthouses turned off, etc.).


----



enum **PlayAreaMode**: `🔗`




Play area mode not set or not available.




Play area only supports orientation tracking, no positional tracking, area will center around player.




Player is in seated position, limited positional tracking, fixed guardian around player.




Player is free to move around, full positional tracking.




Same as `XR_PLAY_AREA_ROOMSCALE` but origin point is fixed to the center of the physical space. In this mode, system-level recentering may be disabled, requiring the use of [XRServer.center_on_hmd()](class_xrserver.md).




Custom play area set by a GDExtension.


----



enum **EnvironmentBlendMode**: `🔗`




Opaque blend mode. This is typically used for VR devices.




Additive blend mode. This is typically used for AR devices or VR devices with passthrough.




Alpha blend mode. This is typically used for AR or VR devices with passthrough capabilities. The alpha channel controls how much of the passthrough is visible. Alpha of 0.0 means the passthrough is visible and this pixel works in ADDITIVE mode. Alpha of 1.0 means that the passthrough is not visible and this pixel works in OPAQUE mode.


----



enum **VRSTextureFormat**: `🔗`




The texture format is the same as returned by [XRVRS.make_vrs_texture()](https://docs.godotengine.org/en/4.7/classes/class_xrvrs.html).




The texture format is the same as expected by the Vulkan `VK_KHR_fragment_shading_rate` extension.




The texture format is the same as expected by the Vulkan `VK_EXT_fragment_density_map` extension.


----



## Property Descriptions






- |void| **set_anchor_detection_is_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_anchor_detection_is_enabled**\ (\ )

On an AR interface, `true` if anchor detection is enabled.


----





- [bool](class_bool.md) **set_environment_blend_mode**\ (\ mode\: `EnvironmentBlendMode`\ )
- `EnvironmentBlendMode` **get_environment_blend_mode**\ (\ )

Specify how XR should blend in the environment. This is specific to certain AR and passthrough devices where camera images are blended in by the XR compositor.


----





- |void| **set_primary**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_primary**\ (\ )

`true` if this is the primary interface.


----





- [bool](class_bool.md) **set_play_area_mode**\ (\ mode\: `PlayAreaMode`\ )
- `PlayAreaMode` **get_play_area_mode**\ (\ )

The play area mode for this interface.


----



## Method Descriptions





If this is an AR interface that requires displaying a camera feed as the background, this method returns the feed ID in the [CameraServer](class_cameraserver.md) for this interface.


----




Returns a combination of `Capabilities` flags providing information about the capabilities of this interface.


----




Returns the name of this interface (`"OpenXR"`, `"OpenVR"`, `"OpenHMD"`, `"ARKit"`, etc.).


----




Returns an array of vectors that represent the physical play area mapped to the virtual space around the [XROrigin3D](class_xrorigin3d.md) point. The points form a convex polygon that can be used to react to or visualize the play area. This returns an empty array if this feature is not supported or if the information is not yet available.


----




Returns the projection matrix for a view/eye.


----




Returns the resolution at which we should render our intermediate results before things like lens distortion are applied by the VR platform.


----




Returns the an array of supported environment blend modes, see `EnvironmentBlendMode`.


----




Returns a [Dictionary](class_dictionary.md) with extra system info. Interfaces are expected to return `XRRuntimeName` and `XRRuntimeVersion` providing info about the used XR runtime. Additional entries may be provided specific to an interface.

**Note:**\ This information may only be available after `initialize()` was successfully called.


----




If supported, returns the status of our tracking. This will allow you to provide feedback to the user whether there are issues with positional tracking.


----




Returns the transform for a view/eye.

\ `view` is the view/eye index.

\ `cam_transform` is the transform that maps device coordinates to scene coordinates, typically the [Node3D.global_transform](class_node3d.md) of the current XROrigin3D.


----




Returns the number of views that need to be rendered for this device. 1 for Monoscopic, 2 for Stereoscopic.


----




Call this to initialize this interface. The first interface that is initialized is identified as the primary interface and it will be used for rendering output.

After initializing the interface you want to use you then need to enable the AR/VR mode of a viewport and rendering should commence.

**Note:** You must enable the XR mode on the main viewport for any device that uses the main output of Godot, such as for mobile VR.

If you do this for a platform that handles its own output (such as OpenVR) Godot will show just one eye without distortion on screen. Alternatively, you can add a separate viewport node to your scene and enable AR/VR on that viewport. It will be used to output to the HMD, leaving you free to do anything you like in the main window, such as using a separate camera as a spectator camera or rendering something completely different.

While currently not used, you can activate additional interfaces. You may wish to do this if you want to track controllers from other platforms. However, at this point in time only one interface can render to an HMD.


----




Returns `true` if this interface has been initialized.


----




**Deprecated:** Check if `environment_blend_mode` is `XR_ENV_BLEND_MODE_ALPHA_BLEND`, instead.

Returns `true` if passthrough is enabled.


----




**Deprecated:** Check that `XR_ENV_BLEND_MODE_ALPHA_BLEND` is supported using `get_supported_environment_blend_modes()`, instead.

Returns `true` if this interface supports passthrough.


----




Sets the active environment blend mode.

\ `mode` is the environment blend mode starting with the next frame.

**Note:** Not all runtimes support all environment blend modes, so it is important to check this at startup. For example:


```text
func _ready():
    var xr_interface = XRServer.find_interface("OpenXR")
    if xr_interface and xr_interface.is_initialized():
        var vp = get_viewport()
        vp.use_xr = true
        var acceptable_modes = [XRInterface.XR_ENV_BLEND_MODE_OPAQUE, XRInterface.XR_ENV_BLEND_MODE_ADDITIVE]
        var modes = xr_interface.get_supported_environment_blend_modes()
        for mode in acceptable_modes:
            if mode in modes:
                xr_interface.set_environment_blend_mode(mode)
                break
```


----




Sets the active play area mode, will return `false` if the mode can't be used with this interface.

**Note:** Changing this after the interface has already been initialized can be jarring for the player, so it's recommended to recenter on the HMD with [XRServer.center_on_hmd()](class_xrserver.md) (if switching to `XR_PLAY_AREA_STAGE`) or make the switch during a scene change.


----




**Deprecated:** Set the `environment_blend_mode` to `XR_ENV_BLEND_MODE_ALPHA_BLEND`, instead.

Starts passthrough, will return `false` if passthrough couldn't be started.

**Note:** The viewport used for XR must have a transparent background, otherwise passthrough may not properly render.


----



|void| **stop_passthrough**\ (\ ) `🔗`

**Deprecated:** Set the `environment_blend_mode` to `XR_ENV_BLEND_MODE_OPAQUE`, instead.

Stops passthrough.


----




Call this to find out if a given play area mode is supported by this interface.


----



|void| **trigger_haptic_pulse**\ (\ action_name\: [String](class_string.md), tracker_name\: [StringName](class_stringname.md), frequency\: [float](class_float.md), amplitude\: [float](class_float.md), duration_sec\: [float](class_float.md), delay_sec\: [float](class_float.md)\ ) `🔗`

Triggers a haptic pulse on a device associated with this interface.

\ `action_name` is the name of the action for this pulse.

\ `tracker_name` is optional and can be used to direct the pulse to a specific device provided that device is bound to this haptic.

\ `frequency` is the frequency of the pulse, set to `0.0` to have the system use a default frequency.

\ `amplitude` is the amplitude of the pulse between `0.0` and `1.0`.

\ `duration_sec` is the duration of the pulse in seconds.

\ `delay_sec` is a delay in seconds before the pulse is given.


----



|void| **uninitialize**\ (\ ) `🔗`

Turns the interface off.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [MobileVRInterface](class_mobilevrinterface.md) · [OpenXRInterface](class_openxrinterface.md) · [WebXRInterface](class_webxrinterface.md) · [XRInterfaceExtension](class_xrinterfaceextension.md) · [XRServer](class_xrserver.md) · [bool](class_bool.md) · [int](class_int.md) · [StringName](class_stringname.md) · [PackedVector3Array](class_packedvector3array.md) · [Projection](class_projection.md) · [float](class_float.md) · [Vector2](class_vector2.md) · [Array](class_array.md) · [Dictionary](class_dictionary.md) · [Transform3D](class_transform3d.md) · [String](class_string.md) · [CameraServer](class_cameraserver.md) · [XROrigin3D](class_xrorigin3d.md) · [Node3D](class_node3d.md)
