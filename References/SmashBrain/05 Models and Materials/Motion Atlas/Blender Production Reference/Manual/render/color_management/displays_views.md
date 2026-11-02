---
title: "Displays and Views"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/color_management/displays_views.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/color_management/displays_views.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/color_management/displays_views.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Displays and Views

Section anchor. ^rst-f906cd8405d5cd31

Reference anchor: `render-post-color-management`. ^rst-de9beb5f690a2590

## Overview

Section anchor. ^rst-5f58aa402a1945b4

To display an image, it must be converted from
[scene linear](color_spaces.md#^rst-c268c2901990040f) to a display color space.
This involves both technical and artistic choices.

The technical choice of [display color space](displays_views.md#^rst-ad4e8abe01e9212a)
depends on the target display device and its capabilities. sRGB works for all
computer displays, but different choices may be made for digital cinema, HD TVs,
and computers with wide gamut or HDR support.

Because display devices cannot display the full spectrum of colors and only have
limited brightness, colors must be fitted to the gamut of the device. Blender
includes a choice of [views](displays_views.md#^rst-16176e3f3cc9f9a2),
each resulting in a different look.

Further artistic choices can be made with color management settings like exposure and
white balance, and color grading in the compositor.
.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_color-management_linear-display-space.svg).
> Figure option: :width: 100%
> Figure option: :align: center
Conversion from linear to display device space.

Reference anchor: `bpy.types.ColorManagedDisplaySettings`. ^rst-ccd957369771b142

Reference anchor: `bpy.types.ColorManagedDisplaySettings.display_device`. ^rst-ad4e8abe01e9212a

## Displays

Section anchor. ^rst-009cddfe352bf4ad

The color space of the display that images and video are being created for.

Regular computer displays support sRGB, and most images and videos are
stored in this color space. However moderns displays often support a wider
gamut and high dynamic range content.

**Standard Dynamic Range (SDR)**
- :sRGB: Basic display supported everywhere.
- :Display P3: Wide gamut for Apple devices and other modern displays.
- :Rec.1886: Used by many older TVs.
- :Rec.2020: Even wider gamut than P3 supported by some displays.
**High Dynamic Range (HDR)**
- :Rec.2100 PQ: For HDR displays with Rec.2020 wide gamut, up to 10000 nits.
- :Rec.2100 HLG: For HDR TVs with Rec.2020 wide gamut, up to 1000 nits.

### Wide Gamut

Section anchor. ^rst-32df7e6fe3ee23d0

Select the "Display P3" or "Rec.2020" display to view wide gamut colors.

This should be used in conjunction with the "ACEScg" or "Linear Rec.2020" working space
for materials, lights, rendering and compositing.

See [System Configuration](system_configuration.md#^rst-ac10c088b1d80458) for how to enable
wide gamut colors on supported systems.

### High Dynamic Range

Section anchor. ^rst-48302eed4e9018d2

Select the "Rec.2100 PQ" or "Rec.2100 HLG" display to view high dynamic range (HDR) colors.

With standard dynamic range (SDR), views must significantly lower bright colors to fit within the range.
With high dynamic range it is possible to go beyond and more accurately display the scene. HDR displays have limits
too, and there are separate views for 500, 1000, 2000 and 4000 nits to target displays with different maximum
luminance.

In Blender, HDR content automatically scales up and down along with display brightness. Seeing the full range often
requires lowering the display brightness, to make enough headroom above SDR white.

See [System Configuration](system_configuration.md#^rst-ac10c088b1d80458) for how to enable
HDR colors on supported systems.

### Display Emulation

Section anchor. ^rst-6fecbe94188de3a2

See [Display Emulation](system_configuration.md#^rst-98c46b717b636d40) for
details on how Blender interacts with operating systems color management.

Reference anchor: `bpy.types.ColorManagedViewSettings.view_transform`. ^rst-16176e3f3cc9f9a2

## Views

Section anchor. ^rst-89c6d1afc1587fce

These are different ways to view the image on the same display.

**:Standard:**
Does no extra conversion besides the conversion for the display. Often used for
non-photorealistic results or video editing where a specific look is already baked into
the input video.
**:ACES 1.3:**
[ACES ](https://www.oscars.org/science-technology/sci-tech-projects/aces) view transforms,
a widely used standard in film and TV production. Suitable for photorealistic results.
**:ACES 2.0:**
Version 2.0 of the ACES view transform, with a more neutral look. It features a less
aggressive tone scale with reduced mid-tone contrast and gentler highlight rolloff,
and improve gamut mapping.
**:Khronos PBR Neutral:**
A tone mapping transform designed specifically for PBR color accuracy,
to get sRGB colors in the output render that match as faithfully as possible
the input sRGB base color in materials, under gray-scale lighting.
This is aimed toward product photography use cases, where the scene
is well-exposed and HDR color values are mostly restricted to small specular highlights.
**:AgX:**
A tone mapping transform that improves on *Filmic*, giving more photorealistic results.
AgX offers 16.5 stops of dynamic range and desaturates highly
exposed colors to mimic film's natural response to light.
**:Filmic:**
A tone mapping transform designed to handle high dynamic range colors.
Filmic is deprecated and is superseded by AgX which improves handling of saturated colors.
**:Filmic Log:**
Converts to Filmic log color space. This can be used for export to color grading applications,
or to inspect the image by flattening out very dark and light areas.
**:False Color:**
Shows a heat map of image intensities, to visualize the dynamic range, and help properly expose an image.

Below is a table that represents how normalized linear color data is represented with False Color.

**Table — structured rows**
Table option: :header-rows: 1
**Row 1**
**Column 1:**
Luminance Value
**Column 2:**
Color
**Row 2**
**Column 1:**
Low Clip
**Column 2:**
Black
**Row 3**
**Column 1:**
0.0001% to 0.05%
**Column 2:**
Blue
**Row 4**
**Column 1:**
0.05% to 0.5%
**Column 2:**
Blue-Cyan
**Row 5**
**Column 1:**
0.5% to 5%
**Column 2:**
Cyan
**Row 6**
**Column 1:**
5% to 16%
**Column 2:**
Green-Cyan
**Row 7**
**Column 1:**
16% to 22%
**Column 2:**
Gray
**Row 8**
**Column 1:**
22% to 35%
**Column 2:**
Green-Yellow
**Row 9**
**Column 1:**
35% to 55%
**Column 2:**
Yellow
**Row 10**
**Column 1:**
55% to 80%
**Column 2:**
Orange
**Row 11**
**Column 1:**
80% to 97%
**Column 2:**
Red
**Row 12**
**Column 1:**
High Clip
**Column 2:**
White

**:Raw:**
Intended for inspecting the image but not for final export.
Raw gives the image without any color space conversion.

Reference anchor: `bpy.types.ColorManagedViewSettings.look`. ^rst-cb2e1dc9096f46c7

### Look

Section anchor. ^rst-32d73b2414b381aa

Choose an artistic effect from a set of measured film response data
which roughly emulates the look of certain film types. Applied before color space conversion.

Reference anchor: `bpy.types.ColorManagedViewSettings.exposure`. ^rst-98b7d4cabc58b006

### Exposure

Section anchor. ^rst-e528be71e341b3ce

Used to control the image brightness (in stops) applied before color space conversion.
It is calculated as follows: $output\_value = render\_value × 2^{(exposure)}$

Reference anchor: `bpy.types.ColorManagedViewSettings.gamma`. ^rst-cec22615d08b445c

### Gamma

Section anchor. ^rst-69d0dbcdc2e378fc

Extra gamma correction applied after color space conversion.
Note that the default display transforms already perform the appropriate conversion,
so this mainly acts as an additional effect for artistic tweaks.

Reference anchor: `bpy.types.ColorManagedViewSettings.use_curve_mapping`. ^rst-72c17d5ca05f6055

### Curves

Section anchor. ^rst-2f7fbd63f7ad1183

Adjust RGB Curves to control the image colors before the color space conversion.
Read more about using the [ui-curve-widget](../../interface/controls/templates/curve.md#^rst-ead66f21540f0584).

Reference anchor: `bpy.types.ColorManagedViewSettings.use_white_balance`. ^rst-760c8f522928b5dc

Reference anchor: `bpy.types.ColorManagedViewSettings.white_balance`. ^rst-52463098ff27abe4

### White Balance

Section anchor. ^rst-1e397da041ea73cf

Adjusts colors so that a given white point (expressed in color temperature and tint) ends up as white on the display.

As an alternative to manually specifying the values, there's also a color picker.
When a color is selected, temperature and tint are set such that this color ends up being balanced to white.
This only works if the color is close enough to a blackbody emitter.

White balancing can also be accomplished as part of the compositing
pipeline by using the [Color Balance Node](../../compositing/types/color/adjust/color_balance.md)

**Temperature**
The blackbody temperature of the primary illuminant. By default a D65 white point is used.
**Tint**
The amount of green/magenta shift of the blackbody curve.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_color-management_white-balance-curve.png).
> Figure option: :align: center
Blackbody temperature curve.

## Images

Section anchor. ^rst-22da459150ad65df

### Display

Section anchor. ^rst-bc8ca18fc1c84018

By default, only renders are displayed and saved with the render *View* applied.
These images are the "Render Result" and "Viewer" image data-blocks,
and the files saved directly to disk with the Render Animation operator.
However, when loading a render saved to an intermediate OpenEXR file,
Blender cannot detect automatically that this is a render
(it could be e.g. an image texture or displacement map).
We need to specify that this is a render and that we want the transformations
applied, with the following settings.

**View as Render**
Display the image data-block (not only renders) with view, exposure, gamma, RGB curves applied.
Useful for viewing rendered frames in linear OpenEXR files the same as when rendering them directly.

### Output

Section anchor. ^rst-fbeded730daaf17b

For file saving an equivalent option exists.

**Save as Render**
Option in the image save operator to apply the view, exposure, gamma, RGB curves.
This is useful for saving linear OpenEXR to e.g. PNG or JPEG files in display space.

Wide gamut images can be written in the following file formats: PNG, JPEG, WebP, AVIF, TIFF and JPEG 2000.

HDR images can be written as AVIF or PNG files. They are written with 203 nits diffuse
white to match the convention in most browsers and image viewers.

## Video

Section anchor. ^rst-b9b152a718bb7122

### Output

Section anchor. ^rst-5db5e322a95ebaf0

Videos can be rendered with both wide gamut and HDR color spaces. They use the scene display
by default, but can also be assigned a different color space by overriding the color management
settings in the output properties.

Saving HDR videos has a few additional requirements:

* Set color management display to Rec.2100 PQ or HLG
* Set codec to H.265 or AV1
* Set bit depth to 10 or 12

Video players and devices have different levels of support for HDR video.
Bit depth 10 with PQ encoding is a good default choice to maximize compatibility.

HDR videos are written with 100 nits diffuse white, to match the convention in most video
players and browsers.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/color_management/displays_views.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/color_management/displays_views.html)
