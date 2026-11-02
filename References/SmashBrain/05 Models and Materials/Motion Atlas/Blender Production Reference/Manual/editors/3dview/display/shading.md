---
title: "Viewport Shading"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/display/shading.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/shading.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/shading.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.View3DShading.type`. ^rst-88053d80e23da744

Reference anchor: `view3d-viewport-shading`. ^rst-1f1f186e9792d271

# Viewport Shading

Section anchor. ^rst-1fefdc54981bb444

**UI reference**
:Mode:      All Modes
:Location:  **Header → Viewport Shading**
:Shortcut:  **Z** **Shift-Z**
Blender offers different shading modes for helping with different tasks.
For example, Solid shading is well-suited for modeling, while Rendered
is useful for setting up lighting.

The radio buttons let you change the shading mode, while the drop-down button
opens a popover with additional options described below.

Pressing **Z** opens a pie menu for changing the shading mode.
Pressing **Shift-Z** switches between the current shading mode and Wireframe.

Reference anchor: `3dview-shading-rendered`. ^rst-21070e8bd662fc84

## [icon omitted: shading_wire] -- Wireframe

Section anchor. ^rst-aef85eae5d97c18d

Only displays the edges (wireframes) of the objects in the scene.

Reference anchor: `bpy.types.View3DShading.wireframe_color_type`. ^rst-7cfb2b4cfc2eea6a

**Wireframe Color**
How wireframes are colored. This affects the Wireframe shading mode and overlay.

**:Theme:**
Use the *Active Object*, *Wire*, or *Wire Edit* [theme color](../../preferences/themes.md)
based on the object's current state.
**:Object:**
Use the color from the object's
[Viewport Display](../../../render/workbench/display_settings.md#^rst-6b4201eff5020ebe) settings.
**:Random:**
Each object gets displayed in a random color.

Reference anchor: `bpy.types.View3DShading.background_type`. ^rst-039261e34f2a2b40

**Background**
How the background is displayed in the 3D Viewport.

**:Theme:**
Use the background of the theme. This can be configured in the
[Themes Preferences](../../preferences/themes.md)
under **3D Viewport → Theme Space → Gradient Colors**.
**:World:**
Use the color from the [World](../../../render/lights/world.md)'s Viewport Display options.
**:Custom:**
Select a custom color for the background of the 3D Viewport.

### Options

Section anchor. ^rst-ac4d47c634f2f800

**X-Ray **Alt-Z****
Make objects transparent, allowing you to see and select items that would otherwise be occluded.
The slider controls object opacity.

**Outline**
Draw an outline around objects. The color of the outline can be adjusted.

Reference anchor: `3dview-shading-solid`. ^rst-be002fcce12cb365

## [icon omitted: shading_solid] -- Solid

Section anchor. ^rst-a59a4f6b06d811a6

This mode utilizes the [Workbench Render Engine](../../../render/workbench/index.md) to render the 3D Viewport.
It shows solid geometry but uses simplified shading and lighting without the use of shader nodes.
Solid mode is good for modeling and sculpting, and is really useful with the multitude of
options to emphasize certain geometric features.

**Lighting**
How lights are computed.

**:Flat:**
Do not calculate any lighting. The base color of the scene will be rendered.
**:Studio:**
Use studio lights to light the objects.
The studio lights can be [configured in the preferences](../../preferences/lights.md#^rst-527ae6725d497113).
Studio lights can follow the camera or be fixed. When fixed the angle of the lights can be adjusted.

**World Space Lighting**
Uses world space lighting so lights do not follow the view camera.
**Rotation**
The rotation of the studio lights on the Z axis.
**:MatCap:**
Use a material capture to light the objects in the scene.
MatCaps can be flipped horizontally by clicking the Flip MatCap button.

Custom MatCaps can be [loaded in the preferences](../../preferences/lights.md#^rst-47075c84850709f3).

Reference anchor: `viewport_shading_solid_color`. ^rst-693838ddbd41beb2

**Object Color**
The source to compute the color for objects in the viewport.

**:Material:**
Use the color that can be set per material
in the Viewport Display [properties-material-viewport-display](../../../render/workbench/display_settings.md#^rst-cd2ca352c885390e) panel.
**:Object:**
Use the color that can be set per object
in the Viewport Display [properties-object-viewport-display](../../../render/workbench/display_settings.md#^rst-6b4201eff5020ebe) panel.
**:Random:**
A random color will be selected for every object in the scene.
**:Attribute:**
Display the active [Color Attribute](../../../modeling/meshes/properties/object_data.md#^rst-904ff75ba84da61f)
of an object. When an object has no active Color Attribute it will be rendered in the color set
in the Viewport Display [properties-object-viewport-display](../../../render/workbench/display_settings.md#^rst-6b4201eff5020ebe) panel.
**:Texture:**
Show the texture from the active image texture node using the active UV map coordinates
When an object has no active texture the object will be rendered with the settings
in the Viewport Display [properties-material-viewport-display](../../../render/workbench/display_settings.md#^rst-cd2ca352c885390e) panel.
**:Custom:**
Render the whole scene using a single color. The color can be chosen.

**Background**
How the background is displayed in the 3D Viewport.

**:Theme:**
Use the background of the theme. This can be configured in the
[Themes Preferences](../../preferences/themes.md)
under **3D Viewport → Theme Space → Gradient Colors**.
**:World:**
Use the color from the [World](../../../render/lights/world.md)'s Viewport Display options.
**:Custom:**
Select a custom color for the background of the 3D Viewport.

### Options

Section anchor. ^rst-b973707eed1768c1

**Backface Culling**
Use backface culling to hide backsides of faces.

**Outline**
Render the outline of objects in the viewport. The color of the outline can be adjusted.

**Specular Highlighting**
Render specular highlights.

**Note**
Only available when Lighting is set to *Studio* lighting or when a MatCap
has been selected that contains a specular pass.

Reference anchor: `bpy.types.View3DShading.show_xray`. ^rst-57500da9323c6f80

**X-Ray **Alt-Z****
Render the scene transparent.
With the slider you can control how transparent the scene should appear.

**Shadow**
Renders a sharp shadow in the scene.

**Darkness**
Defines how dark the shadow should be rendered. This slider can be adjusted
between 0 (shadow not visible) and 1 (shadow is black).

**Shadow Settings**
**Direction**
Controls the direction of the light source that casts the shadows.

**Offset**
Controls the Shadow termination angle. It can be used to limit self shadowing artifacts.

**Focus**
Controls the falloff near the edge of the shadow.

**Depth of Field**
Use the Depth of Field settings of the active camera in the viewport.
Only visible when looking through the camera.

The settings are located on **Properties → Camera → Depth of Field** panel.

#### Cavity

Section anchor. ^rst-6051fb70a45c1913

Highlight ridges and valleys in the scene geometry.

**Type**
Method how to calculate the cavity.

- :World: More precise but is slower to calculate.
- :Screen: Fast but does not take the size of the ridges and valleys into account.
- :Both: Both will use both methods.

**Ridge**
Control the visibility of ridges.

**Valley**
Control the visibility of valleys.

Reference anchor: `3dview-material-preview`. ^rst-ea7f49a96520f10d

## [icon omitted: shading_texture] -- Material Preview

Section anchor. ^rst-e1aa9c8fa40272c8

Render the 3D Viewport with [EEVEE](../../../render/eevee/index.md) and an HDRI environment.
This mode is particularly suited for previewing materials and painting textures.
You can select different lighting conditions to test your materials.

**Note**
The Material Preview shading mode is not available when the scene's render engine
is set to [Workbench](../../../render/workbench/index.md).

### Lighting

Section anchor. ^rst-4b3e11dbc71e108b

**Scene Lights**
Use the lights in the scene. When disabled (or when the scene contains no lights),
a virtual light is used instead.

Reference anchor: `bpy.types.View3DShading.use_scene_world`. ^rst-0efb1048ac362681

**Scene World**
Use the World of the scene.
When disabled, a world will be constructed with the following options:

**HDRI Environment**
The environment map used to light the scene.
**Rotation**
The rotation of the environment on the Z axis.

**World Space Lighting**
Makes the lighting rotation fixed and not follow the camera.

**Strength**
Light intensity of the environment.
**World Opacity**
Opacity of the HDRI as a background image in the viewport.
**Blur**
Factor to unfocus the HDRI.
Note that this does not change the diffusion of the lighting,
only the appearance of the background.

**Render Pass**
Instead of the combined render, show a specific
[render pass](../../../render/layers/passes.md).
Useful to analyze and debug geometry, materials and lighting.

Reference anchor: `bpy.types.View3DShading.use_compositor`. ^rst-c5b988e7017143fb

**Compositor**
When to preview the result of [compositing](../../../compositing/introduction.md) in the 3D Viewport.

- :Disabled: Never show the compositing output.
- :Camera: Only show the compositing output when in [Camera View](../navigate/camera_view.md),
which gives the best vantage point for previewing the final result.
- :Always: Always show the compositing output.

Reference anchor: `3dview-rendered`. ^rst-a6f37e4aaaa32b59

## [icon omitted: shading_rendered] -- Rendered

Section anchor. ^rst-c139f2b01a938944

Renders the 3D Viewport using the scene's *Render Engine* for interactive rendering.
This provides a preview of the final result, including scene lighting, materials,
and other rendering effects.

The options are the same as for *Material Preview*, except that the *Render Pass*
selector offers different passes when using the [Cycles](../../../render/cycles/index.md) render engine.

Reference anchor: `bpy.types.RegionView3D.pause_render`. ^rst-fa5d391a7b9b7f47

**[icon omitted: pause] / [icon omitted: play] Pause Render **Cycles****
Pauses interactive rendering in the 3D Viewport while keeping the current rendered image visible.
This prevents the viewport from updating when the scene or view changes,
reducing the processing resources used by the render engine.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/shading.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/display/shading.html)
