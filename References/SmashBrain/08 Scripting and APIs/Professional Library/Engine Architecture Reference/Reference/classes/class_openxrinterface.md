---
title: "Godot 4.7 - OpenXRInterface"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxrinterface.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxrinterface.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxrinterface.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRInterface


**Inherits:** [XRInterface](class_xrinterface.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Our OpenXR interface.



## Description


The OpenXR interface allows Godot to interact with OpenXR runtimes and make it possible to create XR experiences and games.

Due to the needs of OpenXR this interface works slightly different than other plugin based XR interfaces. It needs to be initialized when Godot starts. You need to enable OpenXR, settings for this can be found in your games project settings under the XR heading. You do need to mark a viewport for use with XR in order for Godot to know which render result should be output to the headset.



## Tutorials


- [Setting up XR](../tutorials/xr/setting_up_xr.md)



## Properties




```text
+---------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`display_refresh_rate<class_OpenXRInterface_property_display_refresh_rate>`                         | ``0.0``   |
+---------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`foveation_dynamic<class_OpenXRInterface_property_foveation_dynamic>`                               | ``false`` |
+---------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`     | :ref:`foveation_level<class_OpenXRInterface_property_foveation_level>`                                   | ``0``     |
+---------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`foveation_with_subsampled_images<class_OpenXRInterface_property_foveation_with_subsampled_images>` | ``false`` |
+---------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`render_target_size_multiplier<class_OpenXRInterface_property_render_target_size_multiplier>`       | ``1.0``   |
+---------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`vrs_min_radius<class_OpenXRInterface_property_vrs_min_radius>`                                     | ``20.0``  |
+---------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`vrs_strength<class_OpenXRInterface_property_vrs_strength>`                                         | ``1.0``   |
+---------------------------+----------------------------------------------------------------------------------------------------------+-----------+
```




## Methods




```text
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                                                | :ref:`get_action_sets<class_OpenXRInterface_method_get_action_sets>`\ (\ ) |const|                                                                                                                                            |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                                                | :ref:`get_available_display_refresh_rates<class_OpenXRInterface_method_get_available_display_refresh_rates>`\ (\ ) |const|                                                                                                    |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                                            | :ref:`get_hand_joint_angular_velocity<class_OpenXRInterface_method_get_hand_joint_angular_velocity>`\ (\ hand\: :ref:`Hand<enum_OpenXRInterface_Hand>`, joint\: :ref:`HandJoints<enum_OpenXRInterface_HandJoints>`\ ) |const| |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |bitfield|\[:ref:`HandJointFlags<enum_OpenXRInterface_HandJointFlags>`\] | :ref:`get_hand_joint_flags<class_OpenXRInterface_method_get_hand_joint_flags>`\ (\ hand\: :ref:`Hand<enum_OpenXRInterface_Hand>`, joint\: :ref:`HandJoints<enum_OpenXRInterface_HandJoints>`\ ) |const|                       |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                                            | :ref:`get_hand_joint_linear_velocity<class_OpenXRInterface_method_get_hand_joint_linear_velocity>`\ (\ hand\: :ref:`Hand<enum_OpenXRInterface_Hand>`, joint\: :ref:`HandJoints<enum_OpenXRInterface_HandJoints>`\ ) |const|   |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                                            | :ref:`get_hand_joint_position<class_OpenXRInterface_method_get_hand_joint_position>`\ (\ hand\: :ref:`Hand<enum_OpenXRInterface_Hand>`, joint\: :ref:`HandJoints<enum_OpenXRInterface_HandJoints>`\ ) |const|                 |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                                | :ref:`get_hand_joint_radius<class_OpenXRInterface_method_get_hand_joint_radius>`\ (\ hand\: :ref:`Hand<enum_OpenXRInterface_Hand>`, joint\: :ref:`HandJoints<enum_OpenXRInterface_HandJoints>`\ ) |const|                     |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Quaternion<class_Quaternion>`                                      | :ref:`get_hand_joint_rotation<class_OpenXRInterface_method_get_hand_joint_rotation>`\ (\ hand\: :ref:`Hand<enum_OpenXRInterface_Hand>`, joint\: :ref:`HandJoints<enum_OpenXRInterface_HandJoints>`\ ) |const|                 |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`HandTrackedSource<enum_OpenXRInterface_HandTrackedSource>`         | :ref:`get_hand_tracking_source<class_OpenXRInterface_method_get_hand_tracking_source>`\ (\ hand\: :ref:`Hand<enum_OpenXRInterface_Hand>`\ ) |const|                                                                           |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`HandMotionRange<enum_OpenXRInterface_HandMotionRange>`             | :ref:`get_motion_range<class_OpenXRInterface_method_get_motion_range>`\ (\ hand\: :ref:`Hand<enum_OpenXRInterface_Hand>`\ ) |const|                                                                                           |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`SessionState<enum_OpenXRInterface_SessionState>`                   | :ref:`get_session_state<class_OpenXRInterface_method_get_session_state>`\ (\ )                                                                                                                                                |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                  | :ref:`is_action_set_active<class_OpenXRInterface_method_is_action_set_active>`\ (\ name\: :ref:`String<class_String>`\ ) |const|                                                                                              |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                  | :ref:`is_eye_gaze_interaction_supported<class_OpenXRInterface_method_is_eye_gaze_interaction_supported>`\ (\ )                                                                                                                |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                  | :ref:`is_foveation_supported<class_OpenXRInterface_method_is_foveation_supported>`\ (\ ) |const|                                                                                                                              |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                  | :ref:`is_hand_interaction_supported<class_OpenXRInterface_method_is_hand_interaction_supported>`\ (\ ) |const|                                                                                                                |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                  | :ref:`is_hand_tracking_supported<class_OpenXRInterface_method_is_hand_tracking_supported>`\ (\ )                                                                                                                              |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                  | :ref:`is_user_presence_supported<class_OpenXRInterface_method_is_user_presence_supported>`\ (\ ) |const|                                                                                                                      |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                  | :ref:`is_user_present<class_OpenXRInterface_method_is_user_present>`\ (\ ) |const|                                                                                                                                            |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                   | :ref:`set_action_set_active<class_OpenXRInterface_method_set_action_set_active>`\ (\ name\: :ref:`String<class_String>`, active\: :ref:`bool<class_bool>`\ )                                                                  |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                   | :ref:`set_cpu_level<class_OpenXRInterface_method_set_cpu_level>`\ (\ level\: :ref:`PerfSettingsLevel<enum_OpenXRInterface_PerfSettingsLevel>`\ )                                                                              |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                   | :ref:`set_gpu_level<class_OpenXRInterface_method_set_gpu_level>`\ (\ level\: :ref:`PerfSettingsLevel<enum_OpenXRInterface_PerfSettingsLevel>`\ )                                                                              |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                   | :ref:`set_motion_range<class_OpenXRInterface_method_set_motion_range>`\ (\ hand\: :ref:`Hand<enum_OpenXRInterface_Hand>`, motion_range\: :ref:`HandMotionRange<enum_OpenXRInterface_HandMotionRange>`\ )                      |
+--------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**cpu_level_changed**\ (\ sub_domain\: [int](class_int.md), from_level\: [int](class_int.md), to_level\: [int](class_int.md)\ ) `🔗`

Informs the device CPU performance level has changed in the specified subdomain.


----



**gpu_level_changed**\ (\ sub_domain\: [int](class_int.md), from_level\: [int](class_int.md), to_level\: [int](class_int.md)\ ) `🔗`

Informs the device GPU performance level has changed in the specified subdomain.


----



**instance_exiting**\ (\ ) `🔗`

Informs our OpenXR instance is exiting.


----



**pose_recentered**\ (\ ) `🔗`

Informs the user queued a recenter of the player position.


----



**refresh_rate_changed**\ (\ refresh_rate\: [float](class_float.md)\ ) `🔗`

Informs the user the HMD refresh rate has changed.

**Note:** Only emitted if XR runtime supports the refresh rate extension.


----



**session_begun**\ (\ ) `🔗`

Informs our OpenXR session has been started.


----



**session_focussed**\ (\ ) `🔗`

Informs our OpenXR session now has focus, for example output is sent to the HMD and we're receiving XR input.


----



**session_loss_pending**\ (\ ) `🔗`

Informs our OpenXR session is in the process of being lost.


----



**session_stopping**\ (\ ) `🔗`

Informs our OpenXR session is stopping.


----



**session_synchronized**\ (\ ) `🔗`

Informs our OpenXR session has been synchronized.


----



**session_visible**\ (\ ) `🔗`

Informs our OpenXR session is now visible, for example output is sent to the HMD but we don't receive XR input.


----



**user_presence_changed**\ (\ is_user_present\: [bool](class_bool.md)\ ) `🔗`

Signal emitted when the user presence value changes.

**Note:** This signal will not be emitted during application startup and application shutdown. Developers should assume user presence is gained on startup and lost on shutdown.


----



## Enumerations




enum **SessionState**: `🔗`




The state of the session is unknown, we haven't tried setting up OpenXR yet.




The initial state after the OpenXR session is created or after the session is destroyed.




OpenXR is ready to begin our session. `session_begun` is emitted when we change to this state.




The application has synched its frame loop with the runtime but we're not rendering anything. `session_synchronized` is emitted when we change to this state.




The application has synched its frame loop with the runtime and we're rendering output to the user, however we receive no user input. `session_visible` is emitted when we change to this state.

**Note:** This is the current state just before we get the focused state, whenever the user opens a system menu, switches to another application, or takes off their headset.




The application has synched its frame loop with the runtime, we're rendering output to the user and we're receiving XR input. `session_focussed` is emitted when we change to this state.

**Note:** This is the state OpenXR will be in when the user can fully interact with your game.




Our session is being stopped. `session_stopping` is emitted when we change to this state.




The session is about to be lost. `session_loss_pending` is emitted when we change to this state.




The OpenXR instance is about to be destroyed and we're exiting. `instance_exiting` is emitted when we change to this state.


----



enum **Hand**: `🔗`




Left hand.




Right hand.




Maximum value for the hand enum.


----



enum **HandMotionRange**: `🔗`




Full hand range, if user closes their hands, we make a full fist.




Conform to controller, if user closes their hands, the tracked data conforms to the shape of the controller.




Maximum value for the motion range enum.


----



enum **HandTrackedSource**: `🔗`




The source of hand tracking data is unknown (the extension is likely unsupported).




The source of hand tracking is unobstructed, this means that an accurate method of hand tracking is used, e.g. optical hand tracking, data gloves, etc.




The source of hand tracking is a controller, bone positions are inferred from controller inputs.




Represents the size of the `HandTrackedSource` enum.


----



enum **HandJoints**: `🔗`




Palm joint.




Wrist joint.




Thumb metacarpal joint.




Thumb proximal joint.




Thumb distal joint.




Thumb tip joint.




Index finger metacarpal joint.




Index finger phalanx proximal joint.




Index finger phalanx intermediate joint.




Index finger phalanx distal joint.




Index finger tip joint.




Middle finger metacarpal joint.




Middle finger phalanx proximal joint.




Middle finger phalanx intermediate joint.




Middle finger phalanx distal joint.




Middle finger tip joint.




Ring finger metacarpal joint.




Ring finger phalanx proximal joint.




Ring finger phalanx intermediate joint.




Ring finger phalanx distal joint.




Ring finger tip joint.




Pinky finger metacarpal joint.




Pinky finger phalanx proximal joint.




Pinky finger phalanx intermediate joint.




Pinky finger phalanx distal joint.




Pinky finger tip joint.




Represents the size of the `HandJoints` enum.


----



enum **PerfSettingsLevel**: `🔗`




The application has entered a non-XR section (head-locked / static screen), during which power savings are to be prioritized.




The application has entered a low and stable complexity section, during which reducing power is more important than occasional late rendering frames.




The application has entered a high or dynamic complexity section, during which the XR Runtime strives for consistent XR compositing and frame rendering within a thermally sustainable range.




The application has entered a section with very high complexity, during which the XR Runtime is allowed to step up beyond the thermally sustainable range.


----



enum **PerfSettingsSubDomain**: `🔗`




The compositing performance within the runtime has reached a new level.




The application rendering performance has reached a new level.




The temperature of the device has reached a new level.


----



enum **PerfSettingsNotificationLevel**: `🔗`




The sub-domain has reached a level where no further actions other than currently applied are necessary.




The sub-domain has reached an early warning level where the application should start proactive mitigation actions.




The sub-domain has reached a critical level where the application should start drastic mitigation actions.


----



flags **HandJointFlags**: `🔗`




No flags are set.




If set, the orientation data is valid, otherwise, the orientation data is unreliable and should not be used.




If set, the orientation data comes from tracking data, otherwise, the orientation data contains predicted data.




If set, the positional data is valid, otherwise, the positional data is unreliable and should not be used.




If set, the positional data comes from tracking data, otherwise, the positional data contains predicted data.




If set, our linear velocity data is valid, otherwise, the linear velocity data is unreliable and should not be used.




If set, our angular velocity data is valid, otherwise, the angular velocity data is unreliable and should not be used.


----



## Property Descriptions






- |void| **set_display_refresh_rate**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_display_refresh_rate**\ (\ )

The display refresh rate for the current HMD. Only functional if this feature is supported by the OpenXR runtime and after the interface has been initialized.


----





- |void| **set_foveation_dynamic**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_foveation_dynamic**\ (\ )

If `true`, enables dynamic foveation adjustment. The interface must be initialized before this is accessible. If enabled, foveation will automatically be adjusted between low and `foveation_level`.


----





- |void| **set_foveation_level**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_foveation_level**\ (\ )

The foveation level, from `0` (off) to `3` (high). The interface must be initialized before this is accessible.


----





- |void| **set_foveation_with_subsampled_images**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_foveation_with_subsampled_images**\ (\ )

If `true`, enables subsampled images with foveation, which can provide a performance boost on Vulkan.


----





- |void| **set_render_target_size_multiplier**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_render_target_size_multiplier**\ (\ )

The render size multiplier for the current HMD. Must be set before the interface has been initialized.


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


----



## Method Descriptions





Returns a list of action sets registered with Godot (loaded from the action map at runtime).


----




Returns a list of display refresh rates supported by the current HMD. Only returned if this feature is supported by the OpenXR runtime and after the interface has been initialized.


----




**Deprecated:** Use [XRHandTracker.get_hand_joint_angular_velocity()](class_xrhandtracker.md) obtained from [XRServer.get_tracker()](class_xrserver.md) instead.

If handtracking is enabled, returns the angular velocity of a joint (`joint`) of a hand (`hand`) as provided by OpenXR. This is relative to [XROrigin3D](class_xrorigin3d.md)!


----



|bitfield|\[`HandJointFlags`\] **get_hand_joint_flags**\ (\ hand\: `Hand`, joint\: `HandJoints`\ ) |const| `🔗`

**Deprecated:** Use [XRHandTracker.get_hand_joint_flags()](class_xrhandtracker.md) obtained from [XRServer.get_tracker()](class_xrserver.md) instead.

If handtracking is enabled, returns flags that inform us of the validity of the tracking data.


----




**Deprecated:** Use [XRHandTracker.get_hand_joint_linear_velocity()](class_xrhandtracker.md) obtained from [XRServer.get_tracker()](class_xrserver.md) instead.

If handtracking is enabled, returns the linear velocity of a joint (`joint`) of a hand (`hand`) as provided by OpenXR. This is relative to [XROrigin3D](class_xrorigin3d.md) without worldscale applied!


----




**Deprecated:** Use [XRHandTracker.get_hand_joint_transform()](class_xrhandtracker.md) obtained from [XRServer.get_tracker()](class_xrserver.md) instead.

If handtracking is enabled, returns the position of a joint (`joint`) of a hand (`hand`) as provided by OpenXR. This is relative to [XROrigin3D](class_xrorigin3d.md) without worldscale applied!


----




**Deprecated:** Use [XRHandTracker.get_hand_joint_radius()](class_xrhandtracker.md) obtained from [XRServer.get_tracker()](class_xrserver.md) instead.

If handtracking is enabled, returns the radius of a joint (`joint`) of a hand (`hand`) as provided by OpenXR. This is without worldscale applied!


----




**Deprecated:** Use [XRHandTracker.get_hand_joint_transform()](class_xrhandtracker.md) obtained from [XRServer.get_tracker()](class_xrserver.md) instead.

If handtracking is enabled, returns the rotation of a joint (`joint`) of a hand (`hand`) as provided by OpenXR.


----




**Deprecated:** Use [XRHandTracker.hand_tracking_source](class_xrhandtracker.md) obtained from [XRServer.get_tracker()](class_xrserver.md) instead.

If handtracking is enabled and hand tracking source is supported, gets the source of the hand tracking data for `hand`.


----




If handtracking is enabled and motion range is supported, gets the currently configured motion range for `hand`.


----




Returns the current state of our OpenXR session.


----




Returns `true` if the given action set is active.


----




Returns the capabilities of the eye gaze interaction extension.

**Note:** This only returns a valid value after OpenXR has been initialized.


----




Returns `true` if OpenXR's foveation extension is supported. The interface must be initialized before this returns a valid value.

**Note:** When using the Vulkan rendering driver, [Viewport.vrs_mode](class_viewport.md) must be set to [Viewport.VRS_XR](class_viewport.md) to support foveation.


----




Returns `true` if OpenXR's hand interaction profile is supported and enabled.

**Note:** This only returns a valid value after OpenXR has been initialized.


----




Returns `true` if OpenXR's hand tracking is supported and enabled.

**Note:** This only returns a valid value after OpenXR has been initialized.


----




Returns `true` if OpenXR's user presence extension is supported and enabled.

**Note:** This only returns a valid value after OpenXR has been initialized.


----




Returns `true` if system has detected the presence of a user in the XR experience.


----



|void| **set_action_set_active**\ (\ name\: [String](class_string.md), active\: [bool](class_bool.md)\ ) `🔗`

Sets the given action set as active or inactive.


----



|void| **set_cpu_level**\ (\ level\: `PerfSettingsLevel`\ ) `🔗`

Sets the CPU performance level of the OpenXR device.


----



|void| **set_gpu_level**\ (\ level\: `PerfSettingsLevel`\ ) `🔗`

Sets the GPU performance level of the OpenXR device.


----



|void| **set_motion_range**\ (\ hand\: `Hand`, motion_range\: `HandMotionRange`\ ) `🔗`

If handtracking is enabled and motion range is supported, sets the currently configured motion range for `hand` to `motion_range`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [XRInterface](class_xrinterface.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [float](class_float.md) · [bool](class_bool.md) · [int](class_int.md) · [Array](class_array.md) · [Vector3](class_vector3.md) · [Quaternion](class_quaternion.md) · [String](class_string.md) · [Viewport](class_viewport.md) · [XRHandTracker](class_xrhandtracker.md) · [XRServer](class_xrserver.md) · [XROrigin3D](class_xrorigin3d.md) · [Setting up XR](../tutorials/xr/setting_up_xr.md)
