---
title: "Input"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/input.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/input.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/input.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.PreferencesInput`. ^rst-bdf30e663a26f879

# Input

Section anchor. ^rst-f968058584dc638a

In the Input preferences, you can customize how Blender reacts to the mouse and keyboard
as well as define your own keymap.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_input.webp).
## Keyboard

Section anchor. ^rst-10bed6e261b836b1

Reference anchor: `bpy.types.PreferencesInput.use_emulate_numpad`. ^rst-944fb4b0a7aa4819

**Emulate Numpad**
The Numpad keys are used quite often in Blender and are not assigned to the same action as
the regular number keys. If you have a keyboard without a Numpad (e.g. on a laptop),
you can tell Blender to treat the standard number keys as Numpad keys by checking *Emulate Numpad*.

Reference anchor: `bpy.types.PreferencesInput.use_numeric_input_advanced`. ^rst-b1da3d06c4d0c0ee

**Default to Advanced Numeric Input**
For transform mode, default to [transform-numeric-input-advanced](../../scene_layout/object/editing/transform/control/numeric_input.md#^rst-cfd512f949b33c3a),
otherwise [transform-numeric-input-simple](../../scene_layout/object/editing/transform/control/numeric_input.md#^rst-b28bd00cd2db0a98) is used.

## Mouse

Section anchor. ^rst-5653ba69bd4e378f

Reference anchor: `bpy.types.PreferencesInput.use_mouse_emulate_3_button`. ^rst-73df7689932a8e71

**Emulate 3 Button Mouse**
Blender can be configured to work with pointing devices which do not have an **MMB**.
The functionality of the three mouse buttons by holding **Alt-LMB**.

Mouse/Keyboard combinations referenced in this manual
can be expressed with the combinations shown in the table. For example:

**MMB** drag becomes **Alt-LMB** drag for example.

**Warning**
This option prevents certain features from being accessed,
since **Alt-LMB** is used for some operations.

- Modifying multiple items values at once (objects, bones... etc).
- Deselecting edge/face rings in Edit Mode.
- Detaching node links.
- Moving the Compositor background image.

Some touchpads support three-finger tap for middle mouse button,
which may be an alternative to using this option.

Reference anchor: `bpy.types.PreferencesInput.mouse_emulate_3_button_modifier`. ^rst-5fce806d26348002

**Modifier**
The modifier key to press to emulate the middle mouse keybindings.
This option is unsupported on Microsoft Windows.

**:Alt:**
Use the **Alt** key to emulate the middle mouse button.
**:OSKey:**
Use the **OSKey** to emulate the middle mouse button.

This has the advantage that it doesn't conflict with existing **Alt-MMB** shortcuts,
noted above.

Reference anchor: `bpy.types.PreferencesInput.use_mouse_continuous`. ^rst-d6f8d5e0858fe4f6

**Continuous Grab**
This feature is used to prevent the problem where an action such as moving objects or panning a view,
is limited by your screen bounds.

This is done by warping the mouse within the view.

**Note**
Cursor warping is only supported by *relative* input devices (mouse, trackball, trackpad).

Graphics tablets, however, typically use *absolute* positioning,
this feature is disabled when a tablet is being used.

This is detected for each action,
so the presence of a tablet will not disable *Continuous Grab* for mouse cursor input.

Reference anchor: `bpy.types.PreferencesInput.use_drag_immediately`. ^rst-d4e2ab32b7c5a9e7

**Release Confirms**
Dragging **LMB** on an object will move it.
To confirm this (and other) transform, an **LMB** is necessary by default.
When this option is activated, the release of **LMB** acts as confirmation of the transform.

Reference anchor: `bpy.types.PreferencesInput.mouse_double_click_time`. ^rst-3467250d1bd335fe

**Double Click Speed**
The time in milliseconds to trigger a double click.

Reference anchor: `bpy.types.PreferencesInput.drag_threshold_mouse`. ^rst-96eba7f295fef54f

**Mouse Drag Threshold**
The number of pixels that a User Interface element has to be moved before it is recognized by Blender,
values below this will be detected as click events.

Reference anchor: `bpy.types.PreferencesInput.drag_threshold_tablet`. ^rst-c2b26287f6cee7ed

**Tablet Drag Threshold**
The drag threshold for tablet events.

Reference anchor: `bpy.types.PreferencesInput.drag_threshold`. ^rst-5b22e649134b1b0a

**Drag Threshold**
The drag threshold for non mouse/tablet events (keyboard or [NDOF](../../glossary/index.md#^rst-c36257868c00be0c) for example).

This affects [Pie Menu on Drag](keymap.md#^rst-13e91f7568df4d5d) keymap preference.

Reference anchor: `bpy.types.PreferencesInput.move_threshold`. ^rst-40c1b5167aa24f6f

**Motion Threshold**
The number of pixels the cursor must be moved before the movement is registered.
This is helpful for tablet pens that are a lot more difficult to keep still,
then this could help to reduce stuttering of the cursor position.

**Note**
Unlike the click/drag distinction, this is used to detect small movements
for example, picking selection cycles through elements near the cursor.
Once the cursor moves past this threshold, selection stops cycling and picks the closest item.

## Touchpad

Section anchor. ^rst-8e67a715846b511b

**Note**
This panel is available on Windows, macOS, and Linux with Wayland.

Reference anchor: `bpy.types.PreferencesInput.use_multitouch_gestures`. ^rst-231403e2372f92cd

**Multi-touch Gestures**
Use multi-touch gestures for navigation with touchpad, instead of scroll wheel emulation.
For more detail on supported gestures,
see [Configuring Peripherals](../../getting_started/configuration/hardware.md).

Reference anchor: `bpy.types.PreferencesInput.touchpad_scroll_direction`. ^rst-9893a0717a5a11b3

**Scroll Direction**
The direction scrolling responds to the scroll gestures.

Only available on Linux using Wayland.

- :Traditional: Scrolls content down when gestures move up.
- :Natural: Scrolls content up when gestures move up.

## Tablet

Section anchor. ^rst-df727be0154f8952

Reference anchor: `bpy.types.PreferencesInput.tablet_api`. ^rst-2f834868045a1e7e

**Tablet API (Windows only)**
Select the native Windows Ink or older Wintab system for pressure sensitivity.
Blender automatically selects the API for your operating system and tablet,
however in case of problems this can be set manually.
You may need to restart Blender for changes to take affect.

Reference anchor: `bpy.types.PreferencesInput.pressure_threshold_max`. ^rst-4d4f35ef73eaa72b

**Max Threshold**
Amount of pressure required to achieve full intensity.

Reference anchor: `bpy.types.PreferencesInput.pressure_softness`. ^rst-bbad5af20f8afa24

**Softness**
Controls how the softness of the low pressure response onset using a gamma curve.

Reference anchor: `editors_preferences_input_ndof`. ^rst-bc633d1bbf4bc49d

## NDOF

Section anchor. ^rst-af0ba3d33ca5d35c

These preferences control how an [NDOF device](../../getting_started/configuration/hardware.md#^rst-48230af4a5ebd4a6) (3D mouse) interacts with the 3D Viewport.
These settings allow customization of navigation, orbit behavior, and motion sensitivity.
They can also be accessed using the **NDOFMenu** button on supported devices,
which opens a pop-up menu to adjust them directly in the viewport.

Reference anchor: `bpy.types.PreferencesInput.ndof_navigation_mode`. ^rst-c1cf191331b3aa89

**Navigation Mode**
Sets how the 3D mouse navigates in the 3D Viewport.

**:Object:**
Feels like holding the object in your hand. Moving the 3D mouse moves the object in that direction.
**:Fly:**
Moves the camera through the scene, like flying or piloting a helicopter.
For example, pushing the 3D mouse up moves the camera up.
**:Drone:**
Enables a Fly Mode navigation but pushing the cap forward
while looking down will not change the altitude of the camera.

"Lock Horizon" is always used in this mode.

Reference anchor: `bpy.types.PreferencesInput.ndof_lock_horizon`. ^rst-82628b757372962c

**Lock Horizon**
Keeps the view level by preventing horizon tilt during navigation.

Reference anchor: `bpy.types.PreferencesInput.ndof_orbit_center_auto`. ^rst-b51418d3ece8a904

**Orbit Center -- Auto**
Automatically determines the rotation center. If the full model is visible,
its center of volume is used. When zoomed in, the rotation center shifts to the nearest visible object.

Reference anchor: `bpy.types.PreferencesInput.ndof_orbit_center_selected`. ^rst-6a487e6c8356738b

**Orbit Center -- Selected Items**
Limits the orbit center to the center of the currently selected objects.

Reference anchor: `bpy.types.PreferencesInput.ndof_show_guide_orbit_axis`. ^rst-e87230569526887a

**Show -- Orbit Axis**
Displays an axis overlay to indicate the current orbit rotation direction.

Reference anchor: `bpy.types.PreferencesInput.ndof_show_guide_orbit_center`. ^rst-9de491a683394578

**Show -- Orbit Center**
Displays a marker showing the current orbit center point.

### Advanced

Section anchor. ^rst-b9ac68c346d494b2

Reference anchor: `bpy.types.PreferencesInput.ndof_translation_sensitivity`. ^rst-0d07b020e4fbad21

**Pan Sensitivity**
Controls how quickly the view pans in response to NDOF input.

Reference anchor: `bpy.types.PreferencesInput.ndof_rotation_sensitivity`. ^rst-44e937ddf1cec101

**Orbit Sensitivity**
Controls how quickly the view orbits in response to NDOF input.

Reference anchor: `bpy.types.PreferencesInput.ndof_deadzone`. ^rst-28e26f0e8823e661

**Deadzone**
Sets the minimum threshold for motion detection. Helps avoid unintended movement from slight touches.

Reference anchor: `bpy.types.PreferencesInput.ndof_zoom_direction`. ^rst-3418681b516e374d

**Zoom Direction**
Determines which direction on the 3D mouse triggers zooming.

**:Forward/Backward:**
Zooms in or out by pushing or pulling the 3D mouse forward/backward.
**:Up/Down:**
Zooms in or out by pushing or pulling the 3D mouse upward/downward.

Reference anchor: `bpy.types.PreferencesInput.ndof_panx_invert_axis`. ^rst-9a80bf16ca4c60bf

Reference anchor: `bpy.types.PreferencesInput.ndof_pany_invert_axis`. ^rst-2ef00d98a2fb9501

Reference anchor: `bpy.types.PreferencesInput.ndof_panz_invert_axis`. ^rst-f4e94b38d2d5367e

**Invert Pan**
Inverts panning on the selected X, Y, or Z axis.

Reference anchor: `bpy.types.PreferencesInput.ndof_rotx_invert_axis`. ^rst-8ba1847b64f957b8

Reference anchor: `bpy.types.PreferencesInput.ndof_roty_invert_axis`. ^rst-740a783a95ff1f7d

Reference anchor: `bpy.types.PreferencesInput.ndof_rotz_invert_axis`. ^rst-54b488f4e7c7f8ed

**Invert Rotate**
Inverts rotation direction on the selected X, Y, or Z axis.

Reference anchor: `bpy.types.PreferencesInput.ndof_lock_camera_pan_zoom`. ^rst-1bca20996731b808

**Pan / Zoom Camera View**
When in camera view, pans or zooms the camera instead of exiting the view during orbiting.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/input.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/input.html)
