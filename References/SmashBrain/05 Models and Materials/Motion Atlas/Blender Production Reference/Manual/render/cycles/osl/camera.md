---
title: "Custom Camera"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/osl/camera.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Custom Camera

Section anchor. ^rst-91fca618fa06640e

In addition to the built-in camera types (Perspective, Orthographic and Panoramic cameras),
Cycles also supports implementing custom cameras using
[Open Shading Language ](https://github.com/AcademySoftwareFoundation/OpenShadingLanguage) (OSL).

Custom cameras are implemented as OSL shaders. A camera shader receives a sensor position
as its input and outputs the corresponding ray's position, direction and throughput.

OSL for shading and custom cameras are independent, so the latter can be used even when OSL shading
is disabled.

## Using Custom Cameras

Section anchor. ^rst-3bba201feb052cea

In order to use a custom camera, set the [Lens Type](../../cameras.md#^rst-37e0dfb234a0080f) to *Custom*.

This enables the selection of a text data-block or external file, similar to the
[Script node](../../shader_nodes/utilities/script.md#^rst-ae1996c4e8146d95) in shaders.

If the selected camera shader has parameters, they will be displayed below the Lens panel.

## Writing Camera Shaders

Section anchor. ^rst-5979c1c54a7ca17d

### Inputs

Section anchor. ^rst-d333af2103d4d175

The primary input to the camera shader is the sensor position. This is provided by the function
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst), which returns a point whose X and Y components store the
position within the image in the range of 0-1.

In order to support random sampling in the shader, a pair of random numbers is provided by
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst), which returns a vector containing random numbers in its
X and Y components. For the particular case of sampling the aperture, it's better
to use the `cam:aperture_position` attribute (see below) to be compatible with Blender's usual
aperture options.

### Outputs

Section anchor. ^rst-6f890506f1209385

**The shader is expected to output three variables:**
- `position`, a variable of type `point` which contains the origin of the generated ray.
- `direction`, a variable of type `vector` which contains the normalized direction of the generated ray.
- `throughput`, a variable of type `color` which contains the throughput of the ray - a weighting factor

that can be used to dim or tint the resulting color seen by the camera.

Both `position` and `direction` are in camera coordinates, where the origin is the position of
the camera itself, the positive Z axis is the view direction, and the positive Y axis is up.

If `throughput` is black, the resulting ray is skipped. This can be used to e.g. indicate
invalid rays for panoramic mappings.

### Attributes

Section anchor. ^rst-f295bd7bed673ffc

Since camera shaders are not shaders in the traditional sense, many of OSL's features such as closures
or geometry-related attributes are not available.

Instead, the following camera-specific attributes are available through [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst):

**`cam:sensor_size`**
Size of the camera sensor in millimeters, as set in the
[Camera properties](../../cameras.md#^rst-7918280f0f0212b0).
**`cam:image_resolution`**
Resolution of the rendered image.
**`cam:focal_distance`**
Focal distance of the camera in millimeters, as set in the
[Depth of Field properties](../../cameras.md#^rst-b69496438c7cbeaf).
**`cam:aperture_aspect_ratio`**
Aspect ratio of the camera aperture, as set in the
[Depth of Field properties](../../cameras.md#^rst-b69496438c7cbeaf).
**`cam:aperture_size`**
Size of the camera aperture, as set in the
[Depth of Field properties](../../cameras.md#^rst-b69496438c7cbeaf).
**`cam:aperture_position`**
A random position on the aperture, taking into account its size, shape and aspect ratio as set
in the [Depth of Field properties](../../cameras.md#^rst-b69496438c7cbeaf). Note that this uses the
same random numbers as provided by `camera_shader_random_sample()`, so avoid using both as it
would lead to correlation issues.

### Derivatives

Section anchor. ^rst-2c4f65f2fa7b38f6

For some features such as the Wireframe node, Cycles needs derivatives of the ray origin and
direction with respect to image X and Y coordinates.

By default, OSL auto-differentiation will be used to compute these. For advanced cases where you
can compute the derivatives more accurately or efficiently, you can make your shader output four
additional variables named `dPdx`, `dPdy`, `dDdx` and `dDdy`. If any of these are present, their
values will be used instead. Note that you can not mix both options - either all or none must be
explicitly provided.

### Parameters

Section anchor. ^rst-bacd77b258fb26ca

Shaders can define additional input parameters. These will be exposed to the user in the Camera
properties panel, under the Lens options.

To further control how they are presented, the following OSL metadata can be used:

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
Description of the parameter, shown in the tooltip.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
How far to increment/decrement the parameter when dragging/clicking.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
How many digits are displayed for numerical parameters.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
What range the property can take on.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
Display the property as a slider with the given range.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
Display the ``int`` property as a checkbox, resulting in values 0 or 1.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
Displays the parameter as a file path selector.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
Displays an integer parameter as an enumerated menu.

The *options* string defines a list of label-value pairs separated by `|`.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
Marks a vector parameter as a translation input (position vector).

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
Marks a vector parameter as a normal input (direction vector).

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
Marks a float parameter as an angle input, displayed in radians.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
Marks a float parameter as a distance input, displayed in meters.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
Marks a float parameter as a distance input, displayed in millimeters.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst) or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst)**
Marks a float parameter as a time input, displayed in seconds.

### An Example

Section anchor. ^rst-590385e404d88a3e

This is a very basic shader implementing a perspective camera:

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst#L154).

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst#L156).

More examples can be found in **Text Editor → Templates → Open Shading Language**.

## Limitations

Section anchor. ^rst-7b47745050289da1

**Important**
Custom cameras are not supported with GPU rendering unless using the OptiX backend.

Some features in Cycles, in particular the Vector pass and Window texture coordinates, require
inverse mappings from rays to image coordinates. This is not yet supported with custom cameras.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/camera.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/osl/camera.html)
