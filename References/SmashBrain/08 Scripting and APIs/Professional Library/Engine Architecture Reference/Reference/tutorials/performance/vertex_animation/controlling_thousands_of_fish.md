---
title: "Godot 4.7 - Controlling thousands of fish with Particles"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "performance"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/performance/vertex_animation/controlling_thousands_of_fish.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: true
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

> **Upstream marks this article outdated.** Verify current behavior before using its advice.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/performance/vertex_animation/controlling_thousands_of_fish.rst) · [Unmodified local source](../../../../Source%20Files/tutorials/performance/vertex_animation/controlling_thousands_of_fish.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Controlling thousands of fish with Particles


The problem with [MeshInstance3D](../../../classes/class_meshinstance3d.md) is that it is expensive to
update their transform array. It is great for placing many static objects around the
scene. But it is still difficult to move the objects around the scene.

To make each instance move in an interesting way, we will use a
by computing and setting the per-instance information in a [Shader](../../../classes/class_shader.md).

First create a Particles node. Then, under "Draw Passes" set the Particle's "Draw Pass 1" to your

Set the `shader_type` to `particles`.


```glsl
shader_type particles
```

Then add the following two functions:


```glsl
float rand_from_seed(in uint seed) {
  int k;
  int s = int(seed);
  if (s == 0)
    s = 305420679;
  k = s / 127773;
  s = 16807 * (s - k * 127773) - 2836 * k;
  if (s < 0)
    s += 2147483647;
  seed = uint(s);
  return float(seed % uint(65536)) / 65535.0;
}

uint hash(uint x) {
  x = ((x >> uint(16)) ^ x) * uint(73244475);
  x = ((x >> uint(16)) ^ x) * uint(73244475);
  x = (x >> uint(16)) ^ x;
  return x;
}
```

These functions come from the default [ParticleProcessMaterial](../../../classes/class_particleprocessmaterial.md).
They are used to generate a random number from each particle's `RANDOM_SEED`.

A unique thing about particle shaders is that some built-in variables are saved across frames.
`TRANSFORM`, `COLOR`, and `CUSTOM` can all be accessed in the shader of the mesh, and
also in the particle shader the next time it is run.

Next, setup your `start()` function. Particles shaders contain a `start()` function and a
`process()` function.

The code in the `start()` function only runs when the particle system starts.
The code in the `process()` function will always run.

We need to generate 4 random numbers: 3 to create a random position and one for the random
offset of the swim cycle.

First, generate 4 seeds inside the `start()` function using the `hash()` function provided above:


```glsl
uint alt_seed1 = hash(NUMBER + uint(1) + RANDOM_SEED);
uint alt_seed2 = hash(NUMBER + uint(27) + RANDOM_SEED);
uint alt_seed3 = hash(NUMBER + uint(43) + RANDOM_SEED);
uint alt_seed4 = hash(NUMBER + uint(111) + RANDOM_SEED);
```

Then, use those seeds to generate random numbers using `rand_from_seed`:


```glsl
CUSTOM.x = rand_from_seed(alt_seed1);
vec3 position = vec3(rand_from_seed(alt_seed2) * 2.0 - 1.0,
                     rand_from_seed(alt_seed3) * 2.0 - 1.0,
                     rand_from_seed(alt_seed4) * 2.0 - 1.0);
```

Finally, assign `position` to `TRANSFORM[3].xyz`, which is the part of the transform that holds
the position information.


```glsl
TRANSFORM[3].xyz = position * 20.0;
```

Remember, all this code so far goes inside the `start()` function.

The vertex shader for your mesh can stay the exact same as it was in the previous tutorial.

Now you can move each fish individually each frame, either by adding to the `TRANSFORM` directly
or by writing to `VELOCITY`.

Let's transform the fish by setting their `VELOCITY` in the `start()` function.


```glsl
VELOCITY.z = 10.0;
```

This is the most basic way to set `VELOCITY` every particle (or fish) will have the same velocity.

Just by setting `VELOCITY` you can make the fish swim however you want. For example, try the code
below.


```glsl
VELOCITY.z = cos(TIME + CUSTOM.x * 6.28) * 4.0 + 6.0;
```

This will give each fish a unique speed between `2` and `10`.

You can also let each fish change its velocity over time if you set the velocity in the `process()`
function.

If you used `CUSTOM.y` in the last tutorial, you can also set the speed of the swim animation based
on the `VELOCITY`. Just use `CUSTOM.y`.


```glsl
CUSTOM.y = VELOCITY.z * 0.1;
```

This code gives you the following behavior:


[Source image: scene.gif](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/performance/vertex_animation/img/scene.gif)


Using a ParticleProcessMaterial you can make the fish behavior as simple or complex as you like. In this
tutorial we only set Velocity, but in your own Shaders you can also set `COLOR`, rotation, scale
(through `TRANSFORM`). Please refer to the [Particles Shader Reference](../../shaders/shader_reference/particle_shader.md)
for more information on particle shaders.

Related: [Performance hub](../../../../Topic%20Hubs/Performance.md) · [Library index](../../../../INDEX.md) · [MeshInstance3D](../../../classes/class_meshinstance3d.md) · [GPUParticles3D](../../../classes/class_gpuparticles3d.md) · [Shader](../../../classes/class_shader.md) · [Mesh](../../../classes/class_mesh.md) · [ShaderMaterial](../../../classes/class_shadermaterial.md) · [ParticleProcessMaterial](../../../classes/class_particleprocessmaterial.md) · [Particle shaders](../../shaders/shader_reference/particle_shader.md)
