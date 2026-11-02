---
title: "Godot 4.7 - Creating a 3D particle system"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "3d"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/3d/particles/creating_a_3d_particle_system.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/3d/particles/creating_a_3d_particle_system.rst) · [Unmodified local source](../../../../Source%20Files/tutorials/3d/particles/creating_a_3d_particle_system.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

## Creating a 3D particle system



[Source figure: particle_node_new.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/3d/particles/img/particle_node_new.webp)


   Required particle node properties

To get started with particles, the first thing we need to do is add a `GPUParticles3D`
node to the scene. Before we can actually see any particles, we have to set up two parameters on the node:
the `Process Material` and at least one `Draw Pass`.


### The process material


To add a process material to your particles node, go to `Process Material` in the inspector panel.
Click on the box next to `Process Material` and from the dropdown menu select `New ParticleProcessMaterial`.


[Source figure: particle_new_process_material.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/3d/particles/img/particle_new_process_material.webp)


   Creating a process material

We use it to update particle data and behavior on the GPU instead of the CPU, which comes with a massive performance
boost. A click on the newly added material displays a long list of properties that you can set to
control each particle's behavior.


### Draw passes



[Source figure: particle_first_draw_pass.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/3d/particles/img/particle_first_draw_pass.webp)


   At least one draw pass is required

In order to render any particles, at least one draw pass needs to be defined. To do that, go to
`Draw Passes` in the inspector panel. Click on the box next to `Pass 1` and select `New QuadMesh`
from the dropdown menu. After that, click on the mesh and set its `Size` to 0.1 for both `x`
and `y`. Reducing the mesh's size makes it a little easier to tell the individual particle
meshes apart at this stage.

You can use up to 4 draw passes per particle system. Each pass can render a different
mesh with its own unique material. All draw passes use the data that is computed by the process material,
which is an efficient method for composing complex effects: Compute particle
behavior once and feed it to multiple render passes.


[Source figure: particle_two_draw_passes.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/3d/particles/img/particle_two_draw_passes.webp)


   Using multiple draw passes: yellow rectangles (pass1) and blue spheres (pass 2)

If you followed the steps above, your particle system should now be emitting particles in a waterfall-like fashion,
making them move downwards and disappear after a few seconds. This is the foundation for all
particle effects. Take a look at the documentation for [particle](properties.md) and
learn how to make particle effects more interesting.


[Source figure: particle_basic_system.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/3d/particles/img/particle_basic_system.webp)



### Particle conversion



[Source figure: particle_convert_cpu.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/3d/particles/img/particle_convert_cpu.webp)


   Turning GPU into CPU particles

You can convert GPU particles to CPU particles at any time using the entry in the viewport
menu. When you do so, keep in mind that not every feature of GPU particles is available for
CPU particles, so the resulting particle system will look and behave differently from the
original.

You can also convert CPU particles to GPU particles if you no longer need to use CPU particles.
This is also done from the viewport menu.

Some of the most notable features that are lost during the conversion include:

- multiple draw passes
- turbulence
- sub-emitters
- trails
- attractors
- collision

You also lose the following properties:

- `Amount Ratio`
- `Interp to End`
- `Damping as Friction`
- `Emission Shape Offset`
- `Emission Shape Scale`
- `Inherit Velocity Ratio`
- `Velocity Pivot`
- `Directional Velocity`
- `Radial Velocity`
- `Velocity Limit`
- `Scale Over Velocity`

Converting GPU particles to CPU particles can become necessary when you want to release a game
on older devices that don't support modern graphics APIs.

Related: [3D hub](../../../../Topic%20Hubs/3D.md) · [Library index](../../../../INDEX.md) · [ParticleProcessMaterial](../../../classes/class_particleprocessmaterial.md) · [3D Particle system properties](properties.md) · [Process material properties](process_material_properties.md)
