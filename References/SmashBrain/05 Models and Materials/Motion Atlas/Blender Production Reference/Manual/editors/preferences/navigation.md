---
title: "Navigation"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/navigation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/navigation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/navigation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Navigation

Section anchor. ^rst-760a972262758fd3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_navigation.webp).
Blender Preferences navigation section.

Reference anchor: `prefs-input-orbit-style`. ^rst-31b34bb984bb4e52

## Orbit & Pan

Section anchor. ^rst-d08c3054b7f6b8c9

Reference anchor: `bpy.types.PreferencesInput.view_rotate_method`. ^rst-5a5a6d04a1c5fbaf

**Orbit Method**
Choose your preferred method of interactively rotating the 3D Viewport.

**:Turntable:**
Rotates the view keeping the horizon horizontal.

This behaves like a potter's wheel or record player where you have two axes of rotation available,
and the world seems to have a better definition of what is "Up" and "Down" in it.

The drawback to using the *Turntable* style is that you lose some flexibility when working with your objects.
However, you gain the sense of "Up" and "Down" which can help if you are feeling disoriented.
**:Trackball:**
Is less restrictive, allowing any orientation.

Reference anchor: `bpy.types.PreferencesInput.view_rotate_sensitivity_turntable`. ^rst-7714fe68d568f76d

**Orbit Sensitivity**
Adjusts the reactivity/speed of orbiting in the 3D Viewport.
This setting works differently depending on what *Orbit Method* is used:

  - Turntable: *Orbit Sensitivity* controls the amount
of rotation per-pixel to control how fast the 3D Viewport rotates.
  - Trackball: *Orbit Sensitivity* as a simple factor for how fast the 3D Viewport rotates.

Reference anchor: `bpy.types.PreferencesInput.use_rotate_around_active`. ^rst-4ab4d94b3248a563

**Orbit Around Selection**
The selection center becomes the rotation center of the viewport.
When there is no selection the last selection will be used.

The method used to calculate the center depends on the current mode:

  - Object mode uses the selections bounding box center.
  - Edit & pose mode use the selected elements center.
  - Paint modes use the center of the last brush stroke.

**Note**
While this may seem like ideal behavior,
it can be inconvenient for larger objects such as a terrain mesh,
where the center is not necessarily a point of interest.

Reference anchor: `bpy.types.PreferencesInput.use_auto_perspective`. ^rst-73cf0f4de5744dcd

**Auto -- Perspective**
When enabled, the view switches to Perspective when orbiting the view,
and to Orthographic when aligning to an axis (Top, Side, Front, Back, etc.).

When disabled, this switching needs to be done manually.

Reference anchor: `bpy.types.PreferencesInput.use_mouse_depth_navigate`. ^rst-bbba67c2c7734961

**Auto -- Depth**
Use the depth under the mouse to improve view pan, rotate, zoom functionality.
Useful in combination with *Zoom To Mouse Position*.

Reference anchor: `bpy.types.PreferencesView.smooth_view`. ^rst-8a29c15797dc5657

**Smooth View**
Time (in milliseconds) the animation takes when changing views
(Top/Side/Front/Camera...). Reduce to zero to remove the animation.

Reference anchor: `bpy.types.PreferencesView.rotation_angle`. ^rst-44daa8960e8a6c75

**Rotation Angle**
Rotation step size in degrees, when **Numpad4**, **Numpad6**, **Numpad8**,
or **Numpad2** are used to rotate the 3D Viewport.

## Zoom

Section anchor. ^rst-12064722414dc324

Reference anchor: `bpy.types.PreferencesInput.view_zoom_method`. ^rst-1cc6f474df907d6b

**Zoom Method**
Choose your preferred style of zooming in and out,
when using interactive zoom.

**:Scale:**
*Scale* zooming depends on where you first click in the view.
To zoom out, move the cursor to the area center.
To zoom in, move the cursor away from the area center.
**:Continue:**
The *Continue* zooming option allows you to control the speed
(and not the value) of zooming by moving away from the initial cursor position.

Moving up from the initial click point or to the right will zoom out,
moving down or to the left will zoom in. The further away you move,
the faster the zoom movement will be.
The directions can be altered by the *Vertical* and *Horizontal* radio buttons and
the *Invert Zoom Direction* option.
**:Dolly:**
*Dolly* zooming works similarly to *Continue* zooming except that zoom speed is constant.

Reference anchor: `bpy.types.PreferencesInput.view_zoom_axis`. ^rst-963931b9e17c982b

**Zoom Axis**
The axis of the mouse to use for zooming.

- :Vertical: Moving up zooms out and moving down zooms in.
- :Horizontal: Moving left zooms in and moving right zooms out.

Reference anchor: `bpy.types.PreferencesInput.use_zoom_to_mouse`. ^rst-a82e966d0aec8172

**Zoom to Mouse Position**
When enabled, the mouse pointer position becomes the focus point of zooming instead of the 2D window center.
Helpful to avoid panning if you are frequently zooming in and out.

**Tip**
This is useful in combination with [Auto Depth](navigation.md#^rst-bbba67c2c7734961)
to quickly zoom into the point under the cursor.

Reference anchor: `bpy.types.PreferencesInput.invert_mouse_zoom`. ^rst-e76dd0ac365d06ec

**Invert Zoom Direction -- Mouse**
Inverts the Zoom direction for *Dolly* and *Continue* zooming.

Reference anchor: `bpy.types.PreferencesInput.invert_zoom_wheel`. ^rst-fc9c293051023447

**Invert Zoom Direction -- Wheel**
Inverts the direction of the mouse wheel zoom.

## Fly & Walk

Section anchor. ^rst-f14c7bd6187fe573

Reference anchor: `bpy.types.PreferencesInput.navigation_mode`. ^rst-9fac999d95872c51

**View Navigation**
The default mode for interactive first person navigation.

See [3dview-fly-walk](../3dview/navigate/walk_fly.md#^rst-dfb50a324a3d29c3).

Reference anchor: `bpy.types.WalkNavigation`. ^rst-13b493c6b864d5c0

### Walk

Section anchor. ^rst-e1a828eeb79ee65a

Reference anchor: `bpy.types.WalkNavigation.use_mouse_reverse`. ^rst-d3ed131f0e9c115b

**Reverse Mouse**
Inverts the mouse's Y movement.

Reference anchor: `bpy.types.WalkNavigation.mouse_speed`. ^rst-c9195b9212dacab5

**Mouse Sensitivity**
Speed factor for when looking around, high values mean faster mouse movement.

Reference anchor: `bpy.types.WalkNavigation.teleport_time`. ^rst-b949ed06135cb239

**Teleport Duration**
Interval of time warp when teleporting in navigation mode.

Reference anchor: `bpy.types.WalkNavigation.walk_speed`. ^rst-bb69c6dbca5b28de

**Walk Speed**
Base speed for walking and flying.

Reference anchor: `bpy.types.WalkNavigation.walk_speed_factor`. ^rst-36fe7bdc8d2ce898

**Speed Factor**
The multiplication factor for the speed boost.

Reference anchor: `bpy.types.WalkNavigation.use_gravity`. ^rst-a8ad0999aabc921b

### Gravity

Section anchor. ^rst-8a9e95a457767819

Simulates the effect of gravity when walking.

Reference anchor: `bpy.types.WalkNavigation.view_height`. ^rst-f9da0f65d6b9d658

**View Height**
The distance from the ground floor to the camera when walking.

Reference anchor: `bpy.types.WalkNavigation.jump_height`. ^rst-f844d74ce7dba836

**Jump Height**
The maximum height of a jump.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/navigation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/navigation.html)
