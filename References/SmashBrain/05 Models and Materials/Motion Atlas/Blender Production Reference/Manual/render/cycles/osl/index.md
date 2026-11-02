---
title: "Open Shading Language"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/osl/index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Open Shading Language

Section anchor. ^rst-60c0c33d84e53f50

[Open Shading Language (OSL) ](https://github.com/AcademySoftwareFoundation/OpenShadingLanguage)
is a programmable shading system developed for advanced rendering engines.
It allows technical artists and developers to write custom shader code using a C-like scripting language.

In Blender, OSL can be used within Cycles to define custom surface, volume, and displacement shaders.
This gives users full control over shading behavior, enabling procedural effects, advanced lighting models,
and custom geometry-based material logic that may not be possible with built-in shader nodes alone.

Unlike node-based materials, OSL shaders are authored as text scripts using Blender's internal
[Text Editor](../../../editors/text_editor.md) or loaded from external `.osl` or `.oso` files.
These scripts are then compiled and used in the Shader Editor
through the [Script Node](../../shader_nodes/utilities/script.md).

**Tip**
OSL is especially useful for generating procedural textures, custom BRDFs, or implementing research prototypes.
It also allows sharing shaders across compatible rendering applications that support the OSL standard.

Reference anchor: `osl-usage`. ^rst-05cfe147cba9d823

## Usage

Section anchor. ^rst-f9a7f4e87106c93f

To use Open Shading Language (OSL) in Blender, follow these steps:

1. **Enable OSL Rendering**

    In the **Render Properties** enable
    [Open Shading Language](../render_settings/index.md#^rst-6d4c9a106bd6dd2f).

1. **Add a Script Node**

    In the Shader Editor add [Script Node](../../shader_nodes/utilities/script.md) then in the node's properties:

    - Set the *Mode* to *Internal* to use a Blender text data-block, or
    - Set it to *External* to load a shader file from disk (either `.osl` or compiled `.oso`).

    For the internal mode, create a new text data-block in the Text Editor,
    then write or paste your OSL code there.

    Blender will compile the OSL source file automatically.
    If the source is `.osl`, it will be compiled into `.oso` bytecode.
    Compilation errors will be shown in the system console.

1. **Use Shader Outputs**

    Once compiled, the node's outputs will reflect the `output` parameters defined in the OSL code.
    These outputs can be connected to any part of the material node tree.

## Writing Shaders

Section anchor. ^rst-88279651294944aa

For more details on how to write shaders, see the
[OSL Documentation ](https://open-shading-language.readthedocs.io/en/latest/).

Here is a simple example:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst#L65).

## Closures

Section anchor. ^rst-d126ed16b999ca26

OSL is different from, for example, RSL or GLSL, in that it does not have a light loop.
There is no access to lights in the scene,
and the material must be built from closures that are implemented in the renderer itself.
This is more limited, but also makes it possible for the renderer to do optimizations and
ensure all shaders can be importance sampled.

The available closures in Cycles correspond to the shader nodes and their sockets;
for more details on what they do and the meaning of the parameters,
see the [shader nodes manual](../../shader_nodes/shader/index.md).

**See also**
Documentation on OSL's [built-in closures ](https://open-shading-language.readthedocs.io/en/latest/stdlib.html#material-closures).

### BSDF

Section anchor. ^rst-17f54d3339a8492c

- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)

### Hair

Section anchor. ^rst-856cb14545285876

- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)

### BSSRDF

Section anchor. ^rst-30b955aed2b29a72

Used to simulate subsurface scattering.

> **Import omission — code-signature.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst#L132).

- :type method: string
**:arg method:**
Rendering method to simulate subsurface scattering.

  - `burley`:
An approximation to physically-based volume scattering.
This method is less accurate than `random_walk` however,
in some situations this method will resolve noise faster.
  - `random_walk_skin`:
Provides accurate results for thin and curved objects.
Random Walk uses true volumetric scattering inside the mesh,
which means that it works best for closed meshes.
Overlapping faces and holes in the mesh can cause problems.
  - `random_walk`:
Behaves similarly to `random_walk_skin` but modulates
the *Radius* based on the *Color*, *Anisotropy*, and *IOR*.
This method thereby attempts to retain greater surface detail and color
than `random_walk_skin`.
- :type N: vector
- :arg N: Normal vector of the surface point being shaded.
- :type radius: vector
**:arg radius:**
Average distance that light scatters below the surface.
Higher radius gives a softer appearance, as light bleeds into shadows and through the object.
The scattering distance is specified separately for the RGB channels,
to render materials such as skin where red light scatters deeper.
The X, Y and Z values are mapped to the R, G and B values, respectively.
- :type albedo: color
**:arg albedo:**
Color of the surface, or physically speaking, the probability that light is reflected for each wavelength.

### Volume

Section anchor. ^rst-98c6ecf910fa06ca

- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)

### Other

Section anchor. ^rst-bdd4d557c0e82047

- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)

## Attributes

Section anchor. ^rst-08471c6d02d16a19

Geometry attributes can be read through the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst) function.
This includes UV maps, color attributes and any attributes output from geometry nodes.

The following built-in attributes are available through [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst) as well.

**`geom:generated`**
Automatically generated texture coordinates, from non-deformed mesh.
**`geom:uv`**
Default render UV map.
**`geom:tangent`**
Default tangent vector along surface, in object space.
**`geom:undisplaced`**
Position before displacement, in object space.
**`geom:dupli_generated`**
For instances, generated coordinate from instancer object.
**`geom:dupli_uv`**
For instances, UV coordinate from instancer object.
**`geom:trianglevertices`**
Three vertex coordinates of the triangle.
**`geom:numpolyvertices`**
Number of vertices in the polygon (always returns three currently).
**`geom:polyvertices`**
Vertex coordinates array of the polygon (always three vertices currently).
**`geom:name`**
Name of the object.
**`geom:is_smooth`**
Is mesh face smooth or flat shaded.
**`geom:is_curve`**
Is object a curve or not.
**`geom:curve_intercept`**
0..1 coordinate for point along the curve, from root to tip.
**`geom:curve_thickness`**
Thickness of the curve in object space.
**`geom:curve_length`**
Length of the curve in object space.
**`geom:curve_tangent_normal`**
Tangent Normal of the strand.
**`geom:is_point`**
Is point in a point cloud or not.
**`geom:point_radius`**
Radius of point in point cloud.
**`geom:point_position`**
Center position of point in point cloud.
**`geom:point_random`**
Random number, different for every point in point cloud.
**`path:ray_length`**
Ray distance since last hit.
**`object:random`**
Random number, different for every object instance.
**`object:index`**
Object unique instance index.
**`object:location`**
Object location.
**`material:index`**
Material unique index number.
**`particle:index`**
Particle unique instance number.
**`particle:age`**
Particle age in frames.
**`particle:lifetime`**
Total lifespan of particle in frames.
**`particle:location`**
Location of the particle.
**`particle:size`**
Size of the particle.
**`particle:velocity`**
Velocity of the particle.
**`particle:angular_velocity`**
Angular velocity of the particle.

Reference anchor: `render-shader-nodes-osl-trace`. ^rst-b60af62878545e96

## Trace

Section anchor. ^rst-3e35ef42413850da

**CPU Only**

We support the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst) function,
to trace rays from the OSL shader. The "shade" parameter is not supported currently,
but attributes can be retrieved from the object that was hit using the
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst) function. See the OSL specification for details on how to use this.

This function cannot be used instead of lighting;
the main purpose is to allow shaders to "probe" nearby geometry,
for example to apply a projected texture that can be blocked by geometry,
apply more "wear" to exposed geometry, or make other ambient occlusion-like effects.

## Metadata

Section anchor. ^rst-1a953126d534b73d

Metadata on parameters controls how they are displayed in the user interface.
The following metadata entries are supported:

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)**
Custom display name of the parameter in the user interface.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)**
Hides the parameter from the user interface.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst) or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst)**
Displays an integer parameter as a boolean checkbox.

## Limitations

Section anchor. ^rst-94626757b3749ea2

**Important**
OSL is not supported with GPU rendering unless using the OptiX backend.

Some OSL features are not available when using the OptiX backend. Examples include:

- Texture lookups require OSL to be able to determine a constant image file path for each
texture call.
- Some noise functions are not available. Examples include *Cell*, *Simplex*, and *Gabor*.
- The [trace](index.md#^rst-b60af62878545e96) function is not functional.
As a result of this, the [Ambient Occlusion](../../shader_nodes/input/ao.md#^rst-ee0c481de9633227)
and [Bevel](../../shader_nodes/input/bevel.md#^rst-57e338dfdbb2a86a) nodes do not work.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/osl/index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/osl/index.html)
