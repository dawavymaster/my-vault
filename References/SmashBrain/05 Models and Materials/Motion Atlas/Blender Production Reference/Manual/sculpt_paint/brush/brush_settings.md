---
title: "Brush Settings"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/brush/brush_settings.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/brush_settings.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/brush_settings.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Brush Settings

Section anchor. ^rst-80d634dd27152a0f

Each mode and brush has unique brush settings.
But there is also a lot of overlap or similar settings.
This page explains general and mode specific settings that are used across various brushes in more detail.

Changes to the settings of a brush asset are temporary and will be discarded when Blender is closed. To preserve
settings, save them to the currently active brush asset using *Save Changes to Asset*, or create a new brush asset
using *Duplicate Asset*, see [Asset Operators](brush_management.md#^rst-358d734c4489d0f8). Loading a different file
while Blender remains open does not discard the settings.

## Unified Settings

Section anchor. ^rst-50ea0575d9e2215c

Some settings (e.g. size, strength, color), indicated with [icon omitted: brushes_all],
allow for using a per-mode setting instead of the individual brush setting.
These settings are shared across all brushes of a given mode (e.g. Sculpt Mode) but do not overwrite the individual
brush value. Whether a brush uses the shared value or its own individual value is controlled per brush.

Reference anchor: `sculpt-tool-settings-brush-settings-general`. ^rst-f0f8d6600579aa33

## General

Section anchor. ^rst-b664add41aa65661

Reference anchor: `bpy.types.Brush.size`. ^rst-126f9068700da9ee

Reference anchor: `bpy.types.UnifiedPaintSettings.size`. ^rst-572f9196fa60279f

**Size**
This option controls the size of the brush, measured in pixels.
**F** allows you to change the brush size interactively by
dragging the mouse from left to right and then **LMB** to accept.
Meanwhile the texture of the brush will be visible inside the circle.
You can also enter the size numerically with the number keys.

The size can be decreased/increased using **[** and **]** respectively.

**[icon omitted: stylus_pressure] (Size Pressure)**
Adjusts the size based on the stylus pressure when using a [Graphics Tablet](../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).
**[icon omitted: brushes_all] (Use Unified Size)**
Use the shared brush *Size* value for this brush.
**[icon omitted: rightarrow] / [icon omitted: downarrow_hlt] (Expand/Collapse)**
Show or hide the customizable pressure curve.

**Custom Curve**
By default this is a straight line with positive slope such that
increased pressure results in a larger brush size.

For the curve controls see: [Curve widget](../../interface/controls/templates/curve.md#^rst-ead66f21540f0584).

Reference anchor: `bpy.types.Brush.use_locked_size`. ^rst-efc79a31d5e433b6

**Size Unit **Sculpt Mode****
Controls how the brush *Size* is measured.

**:View:**
The *Size* is measured based on how the cursor appears on the monitor i.e. "screen space".
**:Scene:**
The *Size* is measured based on real world units.
This means that the brush size stays consistent, independently from zooming in and out in the viewport.
The unit type and scaling can be configured in the [Scene Units](../../scene_layout/scene/properties.md#^rst-03bd01ab13ee4458).

Reference anchor: `bpy.types.Brush.strength`. ^rst-0ff5e442b3ac9440

**Strength**
For painting brushes the *Strength* defines the maximum effect of each brush stroke.
For example, higher values cause a *Paint* brush to give each stroke a higher opacity.
The opacity is never stronger than the set *Strength*,
no matter how often the same surface is painted during the same stroke.

For sculpting brushes on the other hand the *Strength* relates to how strong each step of the stroke is,
resulting in a slower/faster buildup towards the full brush effect during the stroke.

You can change the brush strength interactively by pressing **Shift-F**
and then moving the brush and then **LMB**.
You can also enter the strength numerically with the number keys.

**[icon omitted: stylus_pressure] (Strength Pressure)**
Adjusts the strength based on the stylus pressure when using a [Graphics Tablet](../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).
**[icon omitted: brushes_all] (Use Unified Strength)**
Use the shared brush *Strength* value for this brush.
**[icon omitted: rightarrow] / [icon omitted: downarrow_hlt] (Expand/Collapse)**
Show or hide the customizable pressure curve.

**Custom Curve**
By default this is a straight line with positive slope such that
increased pressure results in a stronger brush deformation.

For the curve controls see: [Curve widget](../../interface/controls/templates/curve.md#^rst-ead66f21540f0584).

Reference anchor: `bpy.types.Brush.blend`. ^rst-41316b081580f168

**Blend**
Defines how the brush value or color is combined with the existing data.

Depending on the painting mode, this can affect an Image Texture, Color Attribute,
Vertex Group weight, or other paintable data.

See [Color Blend Modes](../../glossary/index.md#^rst-7db04645b0aabb8d).

**:Mix:**
Blends the brush value or color with the existing value.
Strength controls how quickly repeated strokes approach the brush value.
**:Add:**
Adds the brush value or color to the existing value.
Strength controls the amount added by each stroke.
**:Subtract:**
Subtracts the brush value or color from the existing value.
Strength controls the amount removed by each stroke.
**:Lighten:**
Applies the brush only where it produces a lighter or greater value than
the existing value.
**:Darken:**
Applies the brush only where it produces a darker or lower value than
the existing value.
**:Multiply:**
Multiplies the existing value or color by the brush value or color.
**:Blur:**
Smooths neighboring values or colors to reduce local variation.
The brush value or color is ignored, while Strength controls the amount
of smoothing.
**:Add Alpha:**
Increases the alpha of the painted image, making painted areas more opaque.
**:Erase Alpha:**
Decreases the alpha of the painted image, making painted areas more transparent
and revealing content underneath.

Using the eraser end of a tablet pen can activate this blend mode.

**Tip**
To see the effect of the *Add Alpha* and *Erase Alpha* blend modes in the Image Editor,
[Display Channels](../../editors/image/introduction.md#^rst-009ea98053525f49) must be set to
*Color & Alpha* or *Alpha*. Transparent areas are displayed with a checkered background.

Reference anchor: `bpy.types.Brush.weight`. ^rst-cec56b322195ba77

**Weight **Weight Paint****
The weight value that is applied to the vertex group.

Use **Shift-X** to sample the weight value of clicked vertex.
**Shift-Ctrl-X** lets you select the group from which to sample from.

Reference anchor: `bpy.types.Brush.direction`. ^rst-cb97beb800e252e1

**Direction **Ctrl** **Sculpt Mode****
Brush direction toggle, *Add* raises geometry towards the brush,
*Subtract* lowers geometry away from the brush. This setting can be toggled with **Ctrl** while sculpting.

Reference anchor: `bpy.types.Brush.normal_radius_factor`. ^rst-02a5ed5f54f38e61

**Normal Radius **Sculpt Mode****
Determines the ratio of how much the brush radius is used to
sample the normal direction of the sculpt plane of the brush.
For example, a smaller *Normal Radius* will lead to drastic changes in the brush orientation,
like for following the contours of hard surface meshes more closely.
A large *Normal Radius* will lead to smoother changes in orientation,
like for building overall forms on organic sculptures.

Reference anchor: `bpy.types.Brush.area_radius_factor`. ^rst-536fe3f155ac230b

**Area Radius**
The ratio between the brush radius and
the radius that is going to be used to sample the area plane depth.

Reference anchor: `bpy.types.Brush.tilt_strength_factor`. ^rst-e8d16c0610d3a1d9

**Tilt Strength **Sculpt Mode****
Determines how much the tilt of the user's tablet pen affects the brush normal.
Negative values correspond to inverting the direction of the tilt.

Reference anchor: `bpy.types.Brush.auto_smooth_factor`. ^rst-f401eb954b560846

**Auto-smooth **Sculpt Mode****
Sets the amount of smoothing to be applied to each stroke.

Reference anchor: `bpy.types.Brush.use_smooth_pressure`. ^rst-34f1a704f394986b

**[icon omitted: stylus_pressure] (Smooth Pressure)**
Adjusts the auto-smooth factor based on the stylus pressure when using
a [Graphics Tablet](../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).
**[icon omitted: rightarrow] / [icon omitted: downarrow_hlt] (Expand/Collapse)**
Show or hide the customizable pressure curve.

**Custom Curve**
By default this is a straight line with negative slope such that
lighter pressure results in more smoothing being applied.

For the curve controls see: [Curve widget](../../interface/controls/templates/curve.md#^rst-ead66f21540f0584).

Reference anchor: `bpy.types.Brush.topology_rake_factor`. ^rst-3697378c9d841473

**Topology Rake **Sculpt Mode****
The higher this setting is set, the more [Dyntopo](../sculpting/tool_settings/dyntopo.md)
aligns mesh edges to the brush direction while tessellating the surface.
This generates cleaner edge flow to help define sharp features.
*Topology Rake* can have a severe performance impact so it works best on low-poly meshes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_tool-settings_dyntopo_topology-rake.jpg).
**Normal Weight **Ctrl** **Sculpt Mode****
Constrains brush movement along the surface normal.
Especially useful with the *Grab* brush, can be temporarily enabled by holding **Ctrl**.
E.g. *Grab* brush can be used to push a depression (hole) into the mesh when *Normal Weight* is set.

Applies to *Grab* and *Snake Hook* brushes.

**Plane Offset **Sculpt Mode****
Offset for planar brushes (Clay, Fill, Flatten, Scrape),
shifts the plane that is found by averaging the faces above or below.

**Plane Trim **Sculpt Mode****
Ability to limit the distance that planar brushes act.
If trim is enabled vertices that are further away from the offset plane than
the trim distance are ignored during sculpting.

Reference anchor: `bpy.types.Brush.crease_pinch_factor`. ^rst-ad9f4641fad70573

**Pinch/Magnify **Sculpt Mode****
Pushes the mesh towards/away from the brush center during the stroke.

Reference anchor: `bpy.types.Brush.deform_target`. ^rst-5d8e9a693a7efe11

**Deformation Target**
How the deformation of the brush will affect the object.

- :Geometry: Deform the geometry directly.
**:Cloth Simulation:**
Deform the mesh while a [cloth simulation](../sculpting/brushes/cloth.md)
is applied to it at the same time.

Reference anchor: `sculpt-tool-settings-brush-settings-advanced`. ^rst-31bebe4473bf7f9f

## Advanced

Section anchor. ^rst-e7dce1e1983a846e

Reference anchor: `sculpt-tool-settings-brush-type`. ^rst-def1f020e9ba1642

**Brush Type**
Defines the basic behavior and the available settings. Through the settings of
a brush type, brushes can be created that produce vastly different effects.

The *Essentials* asset library contains brushes for each of the brush types. Their preview image
and description should give a good idea of the effect the brush produces, with the particular
combination of brush type and settings. Because of this, they are usually the more useful starting
point for custom brushes than the mere brush type is, which is why the brush type is part of the
*Advanced* brush settings.

Brushes and Brush Types of each mode:

  - [Sculpt](../sculpting/brushes/brushes.md)
  - [Vertex Paint](../vertex_paint/brushes.md)
  - [Weight Paint](../weight_paint/brushes.md#^rst-857ac24e7b6b1cb9)
  - [Texture Paint](../texture_paint/brushes.md)

**Affect Alpha **2D Painting Only****
When this is disabled, it prevents changes to the alpha channel while painting (Only in 3D Viewport).

**Anti-Aliasing **2D Painting Only****
Toggles [Anti-Aliasing](../../glossary/index.md#^rst-405bd1c1aae40c90) around the brush,
this is useful if you are working with pixel art or low resolution textures.

**Accumulate**
Causes stroke dabs to accumulate on top of each other.

**Front Faces Only**
When enabled, the brush only affects vertices that are facing the viewer.

Reference anchor: `bpy.types.Brush.sculpt_plane`. ^rst-3fff632b2ffb10f9

**Sculpt Plane **Sculpt Mode****
Use this menu to set the plane in which the sculpting takes place.
In other words, the primary direction that the vertices will move.

**:Area Plane:**
The movement takes place in the direction of average normal for all active vertices within the brush area.
Essentially, this means that the direction is dependent on the surface beneath the brush.
**:View Plane:**
Sculpting in the plane of the current 3D Viewport.
**:X, Y, Z Plane:**
The movement takes place in the positive direction of one of the global axes.

Reference anchor: `bpy.types.Brush.use_original_normal`. ^rst-1d85a97d00b6a023

**Original -- Normal **Sculpt Mode****
When locked it keeps using the normal of the surface where stroke was initiated,
instead of the surface normal currently under the cursor.

Reference anchor: `bpy.types.Brush.use_original_plane`. ^rst-8d97f68e66be6798

**Original -- Plane **Sculpt Mode****
When locked keep using the plane origin of surface where stroke was initiated,
instead of the surface plane currently under the cursor.

Reference anchor: `bpy.types.Brush.use_automasking_topology`. ^rst-df6708134f112868

Reference anchor: `bpy.types.Brush.use_automasking_boundary_face_sets`. ^rst-85d2465910586619

Reference anchor: `bpy.types.Brush.use_automasking_boundary_edges`. ^rst-24bf6ebeeb1653c6

Reference anchor: `bpy.types.Brush.use_automasking_cavity`. ^rst-26be2906dd613e69

Reference anchor: `bpy.types.Brush.use_automasking_cavity_inverted`. ^rst-1cbbda138a58e4df

Reference anchor: `bpy.types.Brush.use_automasking_view_normal`. ^rst-cab81d088bcf5e37

Reference anchor: `bpy.types.Brush.use_automasking_start_normal`. ^rst-5b4f433bb23b0e9a

Reference anchor: `bpy.types.Brush.automasking`. ^rst-b8a9a2240ade6d76

### Auto-Masking

Section anchor. ^rst-2af995fd51fd5b73

**Sculpt Mode**

The auto-masking toggles in the brush settings are the same as the sculpt mode auto-masking settings.
The difference is that these toggles can be customized per brush to create specific brush behaviors.

**See also**
For more information on the Auto-Masking toggles, see [Auto-Masking](../sculpting/controls.md).

## Color Picker

Section anchor. ^rst-e1360e82270bca38

Reference anchor: `bpy.types.UnifiedPaintSettings.secondary_color`. ^rst-5eb2012180c6e238

Reference anchor: `bpy.types.UnifiedPaintSettings.color`. ^rst-5e050f02c6fd3253

Reference anchor: `bpy.types.Brush.secondary_color`. ^rst-cfb3384a71d06e78

Reference anchor: `bpy.types.Brush.color`. ^rst-e7e934ceb76e732d

### Color
Brushes have two colors that can be set using the [ui-color-picker](../../interface/controls/templates/color_picker.md#^rst-ad485eb3e51fe333):

- **Primary Color**: The active color used for painting by default.
- **Secondary Color**: An alternate color that can be quickly accessed.

By default, painting uses the primary color. The secondary color can be used temporarily by holding **Ctrl** while
painting. The two colors can also be swapped at any time using
[Swap Colors](brush_settings.md#^rst-4dba0c6e4c4ac718).

Reference anchor: `bpy.ops.paint.sample_color`. ^rst-e1b7d5c346831b9f

**Tip**
- Press **Shift-X** to sample a color at the mouse cursor position.
- Press **Shift-Ctrl-X** to sample the **merged viewport color**,
including lighting, shading, and all visible layers.

The sampled color becomes the primary color of the active Paint brush.

Reference anchor: `bpy.ops.paint.brush_colors_flip`. ^rst-4dba0c6e4c4ac718

**[icon omitted: file_refresh] (Swap Colors) **X****
Swaps the primary and secondary colors.

Reference anchor: `bpy.types.Brush.use_unified_color`. ^rst-d155ac4a97c60a96

**[icon omitted: brushes_all] (Use Unified Color)**
Use the shared brush color value for this brush.

**Note**
Note that Vertex Paint works in sRGB [space](../../glossary/index.md#^rst-cfa5ec2cb224adbe), and
the RGB representation of the same colors will be different between the paint
tools and the materials that are in linear space.

### Gradient
A gradient can be used as a color source.

**Gradient Colors**
The [ui-color-ramp-widget](../../interface/controls/templates/color_ramp.md#^rst-7c2fd7f7cca8870d) to define the gradient colors.
**Mode**
**:Pressure:**
Will choose a color from the color ramp according to the stylus pressure.
**:Clamp:**
Will alter the color along the stroke and as specified by *Gradient Spacing* option.
With *Clamp* it uses the last color of the color ramp after the specified gradient.
**:Repeat:**
Similar to *Clamp*. After the last color it resets the color to the first color in the color ramp and
repeats the pattern.

Reference anchor: `bpy.types.UnifiedPaintSettings.use_color_jitter`. ^rst-5d0c79ca10a56b84

### Randomize Color

Section anchor. ^rst-9f9ebbc6e8f3fc58

Applies random variation to the brush color for more natural and varied strokes.
Useful for hand-painting textures or adding subtle irregularities.

Reference anchor: `bpy.types.UnifiedPaintSettings.use_stroke_random*`. ^rst-aa0cef6c190a3cfe

Reference anchor: `bpy.types.UnifiedPaintSettings.use_random_press*`. ^rst-7a219d09363d85bb

The randomness can affect hue, saturation, and value independently.
Each channel also supports pressure sensitivity and stroke-based randomness.

Reference anchor: `bpy.types.UnifiedPaintSettings.hue_jitter`. ^rst-316a9d4e68c70d8d

**Hue**
Amount of random variation applied to the hue of the brush color.

**[icon omitted: gp_select_strokes] (Stroke Random)**
Apply a single random hue per stroke instead of varying continuously during the stroke.
**[icon omitted: stylus_pressure] (Use Pressure)**
Modulate hue variation based on pen pressure.

Reference anchor: `bpy.types.UnifiedPaintSettings.saturation_jitter`. ^rst-210bd2c4a6229d8a

**Saturation**
Amount of random variation applied to the saturation of the brush color.

**[icon omitted: gp_select_strokes] (Stroke Random)**
Apply a single random saturation per stroke instead of varying continuously during the stroke.
**[icon omitted: stylus_pressure] (Use Pressure)**
Modulate saturation variation based on pen pressure.

Reference anchor: `bpy.types.UnifiedPaintSettings.value_jitter`. ^rst-e33c705291fdbe12

**Value**
Amount of random variation applied to the value (brightness) of the brush color.

**[icon omitted: gp_select_strokes] (Stroke Random)**
Apply a single random value per stroke instead of varying continuously during the stroke.
**[icon omitted: stylus_pressure] (Use Pressure)**
Modulate value variation based on pen pressure.

## Color Palette

Section anchor. ^rst-b931d3342634d61e

Color Palettes are a way of storing a brush's color so that it can be used at a later time.
This is useful when working with several colors at once.

**Palette**
A [ui-data-block](../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) to select a palette.

**[icon omitted: add] (New Palette Color)**
Adds the current brush's primary *Color* to the palette.

**[icon omitted: remove] (Delete Palette Color)**
Removes the currently selected color from the palette.

**[icon omitted: tria_up]/[icon omitted: tria_down] (Move Palette Color)**
Moves the selected color up/down one position.

**[icon omitted: sortsize] (Sort By)**
Sort Colors by Hue, Saturation, Value, Luminance.

**Color List**
Each color that belongs to the palette is presented in a list.
Clicking on a color will change the brush's primary *Color* to that color.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/brush_settings.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/brush/brush_settings.html)
