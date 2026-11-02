---
title: "Glare Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/filter/glare.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/glare.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/glare.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Glare
Reference anchor: `bpy.types.CompositorNodeGlare`. ^rst-9ab6bd45c13f8e35

# Glare Node

Section anchor. ^rst-89d62cfc41d8f055

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeGlare.webp).
> Figure option: :align: right
> Figure option: :alt: Glare Node.
The *Glare Node* enhances bright areas of an image by adding effects such as lens flares, bloom, and fog glow.
It simulates the way light interacts with lenses, creating realistic or artistic highlights and reflections.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Image**
Standard color input.

**Glare Type**
Defines the type of glare effect applied to the image.

**:Bloom:**
Simulates the soft glow around bright areas due to light scattering in eyes and camera lenses.
**:Ghosts:**
Creates multiple overlapping glare artifacts resembling lens reflections or a hazy glow.
**:Streaks:**
Produces bright streaks radiating from highlights, commonly used to simulate lens flares.
**:Fog Glow:**
Simulates the soft glow around bright areas due to light scattering in eyes and camera lenses.
This glare is a more physically accurate version of *Bloom*, creating a softer,
more realistic glow at the cost of increased computation time.
**:Simple Star:**
Similar to *Streaks*, but produces a simpler star-shaped glare effect.
**:Sun Beams:**
Simulates the effect of bright light getting scattered in a medium
[(Crepuscular Rays) ](https://en.wikipedia.org/wiki/Crepuscular_rays).
This phenomenon can be created by renderers, but full volumetric lighting is
a rather arduous approach and takes a long time to render.
**:Kernel:**
Applies a custom convolution filter using a [kernel](../../image_kernels.md)
defined either numerically or from an image.
This mode allows the creation of user-defined glare or diffusion effects
by specifying the shape and intensity distribution of the kernel.

**Quality**
Controls the resolution at which the glare effect is processed.
This can be helpful to save render times while only doing preview renders.

- :High: Full-resolution processing for best quality.
- :Medium: Uses a lower resolution to reduce computation time.
- :Low: Fastest processing but with lower detail.

### Highlights

Section anchor. ^rst-eb8e82ad346f8106

**Threshold**
Defines the minimum luminance required for an area to contribute to the glare effect.
Lower values include more areas, while higher values restrict glare to the brightest regions.

**Smoothness**
Controls how gradually pixels transition into the glare effect.
Higher values create a smoother highlight extraction.

#### Clamp

Section anchor. ^rst-3f873149e33348ca

Clamp bright highlights defined by the *Maximum* input.

This can help create a more consistent looking bloom effect when there is a large variations in luminance.

**Maximum**
Clamps the intensity of the highlights to this value.

### Adjust

Section anchor. ^rst-706d1ed6ac27be4e

**Strength**
Adjusts the overall intensity of the glare effect.
Values greater than 1 boost the luminance of the glare,
while values less than 1 blend the glare with the original image.

**Saturation**
Modifies the color saturation of the glare effect.

**Tint**
Tints the glare effect, allowing for colored highlights.

### Glare

Section anchor. ^rst-84bd7c839b563160

**Size **Bloom** **Fog Glow** **Sun Beams****
Defines the relative spread of the effect across the image.
A value of 1 makes the effect cover the full image, while 0.5 restricts it to half, and so on.

**Streaks **Streaks****
The number of streaks radiating from highlights.

**Streaks Angle **Streaks****
The angle that the first streak makes with the horizontal axis.

**Iterations **Ghosts** **Streaks** **Simple Star****
The number of ghosts for *Ghost* glare or the quality and
spread of glare for *Streaks* and *Simple Star* glare types.

**Color Modulation **Ghosts** **Streaks****
Introduces subtle color variations, simulating chromatic dispersion effects.

**Fade **Streaks** **Simple Star****
The fade-out intensity of the streaks.

**Diagonal **Simple Star****
Rotates the *Simple Star* streaks by 45° for an alternate pattern.

**Sun Position **Sun Beams****
Source point of the rays as a factor of the image dimensions.

**Jitter **Sun Beams****
The amount of jitter to introduce while computing rays,
higher jitter can be faster but can produce grainy or noisy results.

**Kernel Data Type **Kernel****
Determines how the kernel is defined:

- :Float: A numeric kernel defined by the *Kernel* input socket.
- :Color: A full color image used as the kernel, allowing for more complex filtering patterns

**Kernel **Kernel****
When the *Float* type is selected, this input defines the numeric
[kernel](../../image_kernels.md) values.
When the *Color* type is selected, an image input can be connected
to provide a grayscale or color-based convolution kernel.

## Outputs

Section anchor. ^rst-cbacdf8c6e73b53a

**Image**
The final image with the generated glare added.

**Glare**
The generated glare effect isolated from the input image.
Useful for further compositing or adjustments.

**Highlights**
The extracted bright areas used to generate the glare effect.
Can be used to fine-tune the glare or as a base for custom effects.

## Gizmos

Section anchor. ^rst-fe9354c54a0ea2c2

The *Glare* node provides an interactive gizmo in the Node Editor.
To use it, enable [Active Node Gizmo](../../../editors/compositor.md#^rst-cb28662db10175cf) and
select the *Glare* node.

For the *Sun Beams* type, a cross-shaped gizmo appears in the image preview to set the *Sun Position*.

## Examples

Section anchor. ^rst-703637349aa87027

### Sun Beams

Section anchor. ^rst-ec740c294aa8fff5

Usually, the first step is to define the area from which rays are cast.
Any diffuse reflected light from surfaces is not going to contribute to such scattering in the real world,
so should be excluded from the input data.
Possible ways to achieve this are:

- Entirely separate image as a light source.
- Brightness/contrast tweaking to leave only the brightest areas.
- Muting shadow and midtone colors, which is a bit more flexible.
- Masking for ultimate control.

After generating the sun beams from such a light source image they can then be overlaid on the original image.
Usually, a simple "Add" Mix node is sufficient,
and physically correct because the scattered light adds to the final result.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_sun-beams_example.jpg).
> Figure option: :width: 400px

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/glare.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/filter/glare.html)
