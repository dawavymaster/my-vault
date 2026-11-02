---
title: "Godot 4.7 - Introduction to shaders"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "shaders"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/shaders/introduction_to_shaders.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/shaders/introduction_to_shaders.rst) · [Unmodified local source](../../../Source%20Files/tutorials/shaders/introduction_to_shaders.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Introduction to shaders


This page explains what shaders are and will give you an overview of how they
work in Godot. For a detailed reference of the engine's shading language, see

Shaders are a special kind of program that runs on Graphics Processing Units
(GPUs). They were initially used to shade 3D scenes but can nowadays do much
more. You can use them to control how the engine draws geometry and pixels on
the screen, allowing you to achieve all sorts of effects.

Modern rendering engines like Godot draw everything with shaders: graphics cards
can run thousands of instructions in parallel, leading to incredible rendering
speed.

Because of their parallel nature, though, shaders don't process information the
way a typical program does. Shader code runs on each vertex or pixel in
isolation. You cannot store data between frames either. As a result, when
working with shaders, you need to code and think differently from other
programming languages.

Suppose you want to update all the pixels in a texture to a given color. In
GDScript, your code would use `for` loops:


```text
for x in range(width):
    for y in range(height):
        set_color(x, y, some_color)
```

Your code is already part of a loop in a shader, so the corresponding code would
look like this.


```glsl
shader_type canvas_item;

void fragment() {
    COLOR = some_color;
}
```


**Note:** 


   The graphics card calls the `fragment()` function once or more for each
   pixel it has to draw. More on that below.


## Shaders in Godot


Godot provides a shading language based on the popular OpenGL Shading Language
(GLSL) but simplified. The engine handles some of the lower-level initialization
work for you, making it easier to write complex shaders.

In Godot, shaders are made up of main functions called "processor functions".
Processor functions are the entry point for your shader into the program. There
are seven different processor functions.

1. The `vertex()` function runs over all the vertices in the mesh and sets
   their positions and some other per-vertex variables. Used in

2. The `fragment()` function runs for every pixel covered by the mesh. It uses
   values output by the `vertex()` function, interpolated between the
   vertices. Used in [canvas_item shaders](shader_reference/canvas_item_shader.md) and

3. The `light()` function runs for every pixel and for every light. It takes
   variables from the `fragment()` function and from its previous runs. Used
   in [canvas_item shaders](shader_reference/canvas_item_shader.md) and

4. The `start()` function runs for every particle in a particle system once
   when the particle is first spawned. Used in

5. The `process()` function runs for every particle in a particle system for
   each frame. Used in [particles shaders](shader_reference/particle_shader.md).

6. The `sky()` function runs for every pixel in the radiance cubemap when the
   radiance cubemap needs to be updated, and for every pixel on the current
   screen. Used in [sky shaders](shader_reference/sky_shader.md).

7. The `fog()` function runs for every froxel in the volumetric fog froxel
   buffer that intersects with the [FogVolume](../../classes/class_fogvolume.md). Used by


**Warning:** 


    The `light()` function won't run if the `vertex_lighting` render mode is
    enabled, or if **Rendering > Quality > Shading > Force Vertex Shading** is
    enabled in the Project Settings. It's enabled by default on mobile
    platforms.


**Note:** 


   Godot also exposes an API for users to write totally custom GLSL shaders. For
   more information see [doc_compute_shaders](compute_shaders.md).


## Shader types


Instead of supplying a general-purpose configuration for all uses (2D, 3D,
particles, sky, fog), you must specify the type of shader you're writing.
Different types support different render modes, built-in variables, and
processing functions.

In Godot, all shaders need to specify their type in the first line, like so:


```glsl
shader_type spatial;
```

Here are the available types:

* [spatial](shader_reference/spatial_shader.md) for 3D rendering.
* [canvas_item](shader_reference/canvas_item_shader.md) for 2D rendering.
* [particles](shader_reference/particle_shader.md) for particle systems.
* [sky](shader_reference/sky_shader.md) to render [Skies](../../classes/class_sky.md).
* [fog](shader_reference/fog_shader.md) to render [FogVolumes](../../classes/class_fogvolume.md).
* [texture_blit](https://docs.godotengine.org/en/4.7/tutorials/shaders/shader_reference/texture_blit_shader.html) to render [DrawableTexture2Ds](../../classes/class_drawabletexture2d.md).


## Render modes


Shaders have optional render modes you can specify on the second line, after the
shader type, like so:


```glsl
shader_type spatial;
render_mode unshaded, cull_disabled;
```

Render modes alter the way Godot applies the shader. For example, the
`unshaded` mode makes the engine skip the built-in light processor function.

Each shader type has different render modes. See the reference for each shader
type for a complete list of render modes.


### Vertex processor


The `vertex()` processing function is called once for every vertex in
`spatial` and `canvas_item` shaders.

Each vertex in your world's geometry has properties like a position and color.
The function modifies those values and passes them to the fragment function. You
can also use it to send extra data to the fragment function using varyings.

By default, Godot transforms your vertex information for you, which is necessary
to project geometry onto the screen. You can use render modes to transform the
data yourself; see the [Spatial shader doc](shader_reference/spatial_shader.md) for an
example.


### Fragment processor


The `fragment()` processing function is used to set up the Godot material
parameters per pixel. This code runs on every visible pixel the object or
primitive draws. It is only available in `spatial` and `canvas_item` shaders.

The standard use of the fragment function is to set up material properties used
to calculate lighting. For example, you would set values for `ROUGHNESS`,
`RIM`, or `TRANSMISSION`, which would tell the light function how the lights
respond to that fragment. This makes it possible to control a complex shading
pipeline without the user having to write much code. If you don't need this
built-in functionality, you can ignore it and write your own light processing
function, and Godot will optimize it away. For example, if you do not write a
value to `RIM`, Godot will not calculate rim lighting. During compilation,
Godot checks to see if `RIM` is used; if not, it cuts all the corresponding
code out. Therefore, you will not waste calculations on the effects that you do
not use.


### Light processor


The `light()` processor runs per pixel too, and it runs once for every light
that affects the object. It does not run if no lights affect the object. It
exists as a function called inside the `fragment()` processor and typically
operates on the material properties setup inside the `fragment()` function.

The `light()` processor works differently in 2D than it does in 3D; for a
description of how it works in each, see their documentation, [CanvasItem
shaders](shader_reference/canvas_item_shader.md) and [Spatial shaders](shader_reference/spatial_shader.md), respectively.

Related: [Shaders hub](../../../Topic%20Hubs/Shaders.md) · [Library index](../../../INDEX.md) · [Shading language](shader_reference/shading_language.md) · [CanvasItem shaders](shader_reference/canvas_item_shader.md) · [Spatial shaders](shader_reference/spatial_shader.md) · [Particle shaders](shader_reference/particle_shader.md) · [Sky shaders](shader_reference/sky_shader.md) · [FogVolume](../../classes/class_fogvolume.md) · [Fog shaders](shader_reference/fog_shader.md) · [Using compute shaders](compute_shaders.md) · [Sky](../../classes/class_sky.md) · [DrawableTexture2D](../../classes/class_drawabletexture2d.md)
