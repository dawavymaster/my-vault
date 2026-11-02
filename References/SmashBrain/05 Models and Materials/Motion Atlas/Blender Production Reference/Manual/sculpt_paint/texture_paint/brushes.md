---
title: "Brushes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/texture_paint/brushes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/brushes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/brushes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Brushes

Section anchor. ^rst-67706173f9ffe8e8

## Brush Types

Section anchor. ^rst-8fc1dbb27ef5b0d5

See [Brush Type](../brush/brush_settings.md#^rst-def1f020e9ba1642).

Available brush types are listed here, together with brushes from the
*Essentials* asset library using them.

**Draw**
Brushes: Paint Hard, Paint Soft, Paint Hard Pressure, Paint Soft Pressure,
Erase Hard, Erase Soft, Erase Hard Pressure, Erase Pixel Art, Paint Pixel Art.

The normal brush, draws a swath of color.

**Soften**
Brushes: Blur

Uses a "blur effect" to soften or sharpen the image.

**Direction**
**Soften**
Is used to paint a blur effect.

**Kernel Radius (2D only)**
Blur radius in pixels.
**Sharpen**
The Sharpen tool enhances the contrast of the image as you paint over it.

**Sharp Threshold**
The Threshold will only apply sharpening to only those pixels that
differ more than the threshold value from their surrounding pixels.
**Kernel Radius (2D only)**
The kernel size controls how big an area the tool searches over is while calculating that difference.
**Blur Mode**
The blur kernel type controls how neighboring pixels are weighted when calculating the blur effect.

- :Gaussian: Gaussian will sample the pixels near the center of the brush most.
- :Box: Box samples all surrounding pixels equally.

**Smear**
Brushes: Smear

When you click, takes the colors under the cursor, and blends them in the direction you move the mouse.
Similar to the "smudge" tool of *Gimp*.

**Clone**
Brushes: Clone

Copies the colors from the specified image (or location of the same image) to the active image.

In 3D projective painting the clone cursor can be set with **Ctrl-LMB**.
In 2D painting the clone can be moved dragging it with **RMB**.

**Clone from Paint Slot (3D projective only)**
Use another image as clone source, instead of using the 3D cursor position as the source in the same image.

**Source Clone Slot**
This allows you to select an image as a clone source.

**Image (2D only)**
Image used as a clone source.
**Alpha (2D only)**
Opacity of the clone image display.

**Fill**
Brushes: Fill

It can be used to fill large areas of the image with the brush color.
The tool fills adjacent pixels that have a color value similar to the pixel you clicked on.

**Fill Threshold (2D only)**
Determines how much the color must be similar to the color of pixel you click to be filled.
A low *Threshold* only fills very similar in color pixels.
A higher *Threshold* fills pixels within a broader range of color.

The *Gradient* type of the Color Picker allows the use of a gradient to fill the image.

To apply the gradient with the *Fill* brush click **LMB** and drag to define
the gradient line, or radius if a radial gradient is used (depending on the *Gradient Fill Mode*).

**Gradient Fill Mode**
Linear, Radial

**Note: Overrides**
For projective texturing it will bypass some options for projective painting to paint the model.
This means that occluded, backfacing and normal culled faces will always get filled,
regardless of whether the options are activated
in the [External](tool_settings/options.md) panel.

**Mask**
Brushes: Mask

This brush paints gray-scale values on the mask texture
specified in the [Mask panel](tool_settings/mask.md).
Any masked surfaces will not be affected by other paint brushes, similar to
[sculpt mode masking](../sculpting/introduction/visibility_masking_face_sets.md).

**Mask Value**
Mask weight, a value of zero means not masked, while one is completely masked.
Hold **Ctrl** to invert the painted mask value.

**Tip**
A simpler alternative is to use the face selection mask.
See [Face Selection Masking](../selection_visibility.md#^rst-f542b1f15020aa28) for details.

## Brush Assets

Section anchor. ^rst-664060fbadc64398

### Pixel Art Brushes

Section anchor. ^rst-b5af76325fb6729f

**Paint Pixel Art**
Brush Type: Draw

Paint specific pixels (Only supported in the Image Editor).

**Erase Pixel Art**
Brush Type: Draw

Erase pixels in the alpha channel of the texture (Only supported in the Image Editor).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/brushes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/texture_paint/brushes.html)
