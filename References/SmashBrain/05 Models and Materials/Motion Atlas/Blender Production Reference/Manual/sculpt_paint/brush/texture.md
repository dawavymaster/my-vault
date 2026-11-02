---
title: "Texture & Texture Mask"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/brush/texture.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/texture.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/texture.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.BrushTextureSlot`. ^rst-1d52f199a3c1892b

# Texture & Texture Mask

Section anchor. ^rst-209e3515cea054d3

This page covers both the Texture and Texture Mask panels.
Add a Texture to the brush to control the color of the brush.
A Texture Mask is used to control the strength of the brush.
Both the Texture and Texture Mask offer the same settings.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_texture_ui-example.jpg).
> Figure option: :width: 580px
Example of the Texture panel and a textured brush in use.

**Texture**
In paint modes the texture is used as a color source,
while for sculpting it is used to determine the strength of the brush.

Any image texture or procedural texture can be assigned in the texture and texture mask panels.
Textures can be further edited in the properties editor (Click the properties icon for quick access)

**Tip**
It's recommended to load all needed images ahead of time as image textures into Blender.
Then they can be easily selected by clicking on the texture and picking it from the data-block popup.
Textures can also be appended/linked from other Blender files.

Reference anchor: `bpy.types.BrushTextureSlot.map_mode`. ^rst-5dcadf79f0225ccc

Reference anchor: `bpy.types.BrushTextureSlot.mask_map_mode`. ^rst-7918c8868572dbc7

**Mapping & Mask Mapping**
How the texture is applied to the brush stroke.

**Tip**
It is recommended to set this to *Area Plane* or *View Plane* for the most common behavior.
Ideally match this setting with the
[Sculpt Plane](brush_settings.md#^rst-3fff632b2ffb10f9) setting if in sculpt mode.

**:View Plane:**
If *View Plane* is enabled, the current viewing angle is used to project the brush texture onto the model.
This is especially useful for projection painting.

**:Area Plane:**
Projects the brush texture along the local surface [Normal](../../glossary/index.md#^rst-26d54bb961ac832a),
which keeps the texture from stretching on steep angles.
This is an ideal default for most brushes.

**:Tiled:**
The *Tile* option repeats the texture across the screen,
so moving the brush will not change where the texture is applied.
The *Tile* option is most useful with tileable images, rather than procedural textures.

**:3D:**
The *3D* option allows the brush to take full advantage of procedural textures.
This mode uses vertex coordinates rather than the brush location to determine what area of the texture to use.

This option is not available for the Texture Mask.

**:Random:**
Picks a random texture coordinate to sample from for each step of the stroke.
**:Stencil:**
This is the ideal option for stamping textures for projection painting.
Stencil mapping works by projecting the texture from the camera space on the mesh or canvas.
Painting is applied only inside the boundaries of the stencil.
The stencil is displayed as a screen space overlay on the viewport.
To transform the stencil texture use the following shortcuts (Hold **Alt** for the Texture Mask):

    - Move **RMB**
    - Scale **Shift-RMB**
    - Rotate **Ctrl-RMB**

While using stencil scaling, **X** and **Y** are used to constrain the scaling to one axis.
Pressing one of the buttons twice reverts to unconstrained scaling.

Reference anchor: `bpy.ops.brush.stencil_fit_image_aspect`. ^rst-ebef2e8f46ded0f7

**Image Aspect**
Restore the aspect ratio of the original image to reset stretching introduce by scaling,
(Image textures only.) This operator can use the tiling and scale values of the brush texture
if the relevant are enabled in [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

Reference anchor: `bpy.ops.brush.stencil_reset_transform`. ^rst-6cb4681f2c70b8bf

**Reset Transform**
Restores the position of the stencil.

Reference anchor: `bpy.types.Brush.use_pressure_masking`. ^rst-07cd92977983fa13

**Pressure Masking**
Only available for the Texture Mask. It allows to clip the mask result based on pressure.

- :Off: Disabled.
- :Ramp: Fades out the mask effect on higher pressure.
- :Cutoff: Expands the used values from the image based on stylus pressure.

Reference anchor: `bpy.types.BrushTextureSlot.angle`. ^rst-98517f087e24ca98

**Angle **Ctrl-F****
This is the rotation angle of the texture brush.
It can be changed interactively via **Ctrl-F** in the 3D Viewport.
While rotating the angle via the hotkey you can enter a value numerically as well.

Reference anchor: `bpy.types.BrushTextureSlot.use_rake`. ^rst-5cfafb4904adc7c5

**Rake**
Texture angle follows the direction of the brush stroke.
Useful for stamping textures repeatedly along the stroke.
Not available with *3D*, *Tiled*, or *Stencil* Mapping types.
The shortcut is not available in Sculpt mode.

Reference anchor: `bpy.types.BrushTextureSlot.use_random`. ^rst-80f0ec984b7c5c29

**Random**
Angle is randomized on each step of the stroke.
Not available with *3D*, *Tiled*, or *Stencil* Mapping types.
The shortcut is not available in Sculpt mode.

Reference anchor: `bpy.types.BrushTextureSlot.random_angle`. ^rst-43082bd4008fc3d4

**Random Angle**
Constraints the random deviation to a range.

Reference anchor: `bpy.types.TextureSlot.offset`. ^rst-16aaeed261679397

**Offset X, Y, Z**
Offset the texture map placement in X, Y, and Z axes.

Reference anchor: `bpy.types.TextureSlot.scale`. ^rst-39112968429a4536

**Size X, Y, Z**
Set the scale of the texture in each axis.

Reference anchor: `bpy.types.Brush.texture_sample_bias`. ^rst-fc40bb431e1e663e

**Sample Bias **Sculpt Mode****
Value added to texture samples.
This can be used if the mid-level of a height map is not correct.

Reference anchor: `bpy.types.Brush.use_color_as_displacement`. ^rst-82b3693c132698f7

**Vector Displacement **Sculpt Mode****
Use the color channels to displace geometry in 3 vectors.

**Note**
This is only supported for the [Draw](../sculpting/brushes/draw.md) brush
with [Area Plane](texture.md#^rst-5dcadf79f0225ccc) mapping enabled.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/texture.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/brush/texture.html)
