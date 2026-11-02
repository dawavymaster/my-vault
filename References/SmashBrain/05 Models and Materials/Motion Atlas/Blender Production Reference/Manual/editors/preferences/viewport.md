---
title: "Viewport"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/viewport.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/viewport.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/viewport.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Viewport

Section anchor. ^rst-cfefac69da125cce

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_viewport.webp).
Blender Preferences Viewport section.

## Display

Section anchor. ^rst-3ed99efb8d4c3cbe

Reference anchor: `bpy.types.PreferencesView.show_object_info`. ^rst-8894a8dbeec8d56f

**Text Info Overlay**
**Object Info**
Display the active Object name and frame number at the top left of the 3D Viewport.

Reference anchor: `bpy.types.PreferencesView.show_view_name`. ^rst-0eaad1e9d59e33fa

**View Name**
Display the name and type of the current view in the top left corner of the 3D Viewport.
For example: "User Perspective" or "Top Orthographic".

Reference anchor: `bpy.types.PreferencesView.show_playback_fps`. ^rst-3a34749ede0adb44

**Playback Frame Rate (FPS)**
Show the frames per second screen refresh rate while an animation is played back.
It appears in the top left of the 3D Viewport, displaying red if the frame rate set cannot be reached.

Reference anchor: `bpy.types.PreferencesView.playback_fps_samples`. ^rst-9a433e1c43c5a4ed

**Frame Rate Samples**
Calculate the FPS displayed in the viewport based on an average of the current and previously displayed frames.
A value of zero uses the number of frames in 1.0 second.

    - More samples represent the average FPS over a longer period of time,
however sudden changes to performance result in a more gradual increase/decrease over time.
    - Fewer samples shows an FPS which more closely matches the actual performance,
however the value may jitter - making the FPS difficult to comprehend.

Reference anchor: `bpy.types.PreferencesView.gizmo_size`. ^rst-4b628ae85e1e8abf

**Gizmo Size**
Diameter of the gizmo.

Reference anchor: `bpy.types.PreferencesView.lookdev_sphere_size`. ^rst-72e4b66a4bb57111

**HDRI Preview Size**
Diameter of the HDRI sphere overlay.

Reference anchor: `bpy.types.PreferencesView.mini_axis_type`. ^rst-84a166fa2bf592e4

3D Viewport Axes
**:Interactive Navigation:**
Display the axis as an interactive gizmo.
Click sets the viewport to display along this axis and dragging orbits the view.
**:Simple Axes:**
Display simple, less intrusive axis in the viewport.

Reference anchor: `bpy.types.PreferencesView.mini_axis_brightness`. ^rst-072fb0b9ef092663

**Brightness**
How vivid the colors of the simple axis are.
**:Off:**
Disables the viewport axis.

Reference anchor: `bpy.types.PreferencesView.gizmo_size_navigate_v3d`. ^rst-a3ca3a4486b43b35

**Size**
Diameter of the *3D Viewport Axis* widget.

Reference anchor: `bpy.types.PreferencesView.use_fresnel_edit`. ^rst-ec59e163e73d67fe

**Fresnel -- Edit Mode**
Enable a fresnel effect on edit mesh overlays.
It improves shape readability of very dense meshes, but increases eye fatigue when modeling lower poly.

Reference anchor: `prefs-system-multisampling`. ^rst-bd5d4d7102d611d8

## Quality

Section anchor. ^rst-8e59bb4882c1215a

Reference anchor: `bpy.types.PreferencesSystem.viewport_aa`. ^rst-b847d8059373139e

**Viewport Anti-Aliasing**
Control the [Anti-Aliasing](../../glossary/index.md#^rst-405bd1c1aae40c90) for higher quality rendering.

Reference anchor: `bpy.types.PreferencesSystem.use_overlay_smooth_wire`. ^rst-8891d4960a47f927

**Smooth Wires**
**Overlay**
Display overlays with smooth wire, without this wires will be rendered aliased.
To increase the visibility you can disable this for Edit Mode specificity (see below),
since edges do not blend into other shaded regions.

Reference anchor: `bpy.types.PreferencesSystem.use_edit_mode_smooth_wire`. ^rst-5535c8c9dd86d315

**Edit Mode**
Display smooth wire in Edit Mode, without this wires will be rendered aliased.

Reference anchor: `bpy.types.PreferencesSystem.use_rt_shadows`. ^rst-a174919990e85828

**Shadows**
**Hardware Raytracing**
Enable hardware raytracing for solid mode shadows. Requires Vulkan and a GPU with hardware raytracing support.

## Textures

Section anchor. ^rst-d2b538b66ae02932

Reference anchor: `bpy.types.PreferencesSystem.gl_texture_limit`. ^rst-b29ef16a31b243ed

**Limit Size**
Limit the maximum resolution for pictures used in textured display to save memory.
The limit options applies to either of texture dimensions while preserving aspect ratio.
(e.g: the option 256 means a texture of maximum 256×256 pixels). This is useful for game engineers,
whereas the texture limit matches paging blocks of the textures in the target graphic card memory.

Reference anchor: `bpy.types.PreferencesSystem.anisotropic_filter`. ^rst-c3c5087e077bd7df

**Anisotropic Filtering**
Quality of anisotropic filtering used when sampling textures at oblique viewing angles.

Higher values improve the sharpness of textures viewed at a grazing angle,
such as floors, roads, and other surfaces that extend into the distance.
Increasing the setting may have a small impact on performance.

- :Off: Turn off anisotropic filtering.
:2×: Use 2 samples for anisotropic filtering.
:4×: Use 4 samples for anisotropic filtering.
:8×: Use 8 samples for anisotropic filtering.
:16×: Use 16 samples for anisotropic filtering.

Reference anchor: `bpy.types.PreferencesSystem.gl_clip_alpha`. ^rst-dadd81585625ebe3

**Clip Alpha**
Clip alpha below this threshold in the 3D Viewport.
Note that, the default is set to a low value to prevent issues on some GPUs.

## Subdivision

Section anchor. ^rst-3f3bf59fa0750f6a

Reference anchor: `bpy.types.PreferencesSystem.use_gpu_subdivision`. ^rst-d20c39e5c1e0123b

**GPU Subdivision**
Under certain circumstances, the GPU will be used to subdivide a mesh with a
[Subdivision Surface modifier](../../modeling/modifiers/generate/subdivision_surface.md).
This typically results in increased subdivision performance.

**Note**
When enabled, normals and tangents are interpolated instead of being recomputed after smoothing.
This can result in a change in shading compared to the CPU implementation.

**Note**
This feature is not supported on Qualcomm GPUs on Windows

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/viewport.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/viewport.html)
