---
title: "Light Settings (Cycles)"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/light_settings.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/light_settings.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/light_settings.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Light Settings (Cycles)

Section anchor. ^rst-8080319791aae991

**UI reference**
:Panel:     **Properties → Object Data**
and **Shader Editor → Sidebar → Options**

Next to lighting from the background and any object with an emission shader,
lights are another way to add light into the scene.
The difference is that they are not directly visible in the rendered image,
and can be more easily managed as objects of their own type.

## Light

Section anchor. ^rst-68b42e8f7a372d41

[Light settings](../lights/light_object.md) for all renderers.

### Beam Shape

Section anchor. ^rst-a4c1260d6542a72a

Reference anchor: `bpy.types.AreaLight.spread`. ^rst-c744c638bb121665

**Spread **Area Lights****
How wide the emitted light fans out controlling how diffused the area light is.
Larger values create soft shadows while smaller values create sharper light
simulating a [gridded softbox ](https://en.wikipedia.org/wiki/Softbox).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_lights_light-object-area-spread.png).
Example of Spread at different angles.

## Settings

Section anchor. ^rst-7eb650ce03cf53f2

Reference anchor: `bpy.types.CyclesLightSettings.max_bounces`. ^rst-312936958e234190

**Max Bounces**
Maximum number of times light from the light is allowed to [Bounce](../../glossary/index.md#^rst-3c03164056fc8d8f).
Limited by [scene-wide bounce settings](render_settings/light_paths.md#^rst-59e2cfaaf4b2f84e).

**Cast Shadow**
By disabling this option, light from lights will not be blocked by objects in between.
This can speed up rendering by not having to trace rays to the light source.

Reference anchor: `bpy.types.CyclesLightSettings.use_multiple_importance_sampling`. ^rst-f02ef3b9bfbbe8ea

**Multiple Importance Sample**
By default lights use only direct light sampling. For area lights and sharp glossy reflections, however,
this can be noisy,
and enabling this option will enable indirect light sampling to be used in addition to reduce noise.

Reference anchor: `bpy.types.CyclesLightSettings.is_caustics_light`. ^rst-26b548e7c5659e6b

**Shadow Caustics**
Mark a light as a refractive caustic caster. This setting can be used in conjunction with the
[Cast and Receive caustics object settings](object_settings/object_data.md#^rst-81ba1c4afe4d65c2)
to selectively speed up refractive caustic rendering of select objects.

Reference anchor: `render-cycles-lights-area-portals`. ^rst-bd0e3c3d774e2d0d

**Portals **Area Lights****
Area lights can also function as light portals to help sample the environment light,
and significantly reduce noise in interior scenes.
Note that rendering with portals is usually slower, but as it converges more quickly, less samples are required.

Light portals work by enabling the *Portal* option, and placing areas lights in
windows, door openings, and any place where light will enter the interior.

In outdoor scenes most rays do not bounce much and just fly off into the sky and therefore,
light portals are not helpful for outdoor scenes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_light-settings_portals2.jpg).
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_light-settings_portals.jpg).
White Room model by Jay Hardy.

Reference anchor: `cycles-light-nodes`. ^rst-052e6ab68836c274

## Nodes

Section anchor. ^rst-a353078acb187a1d

In Cycles, lights can be fully defined using shader nodes.
This allows creating complex, physically based light behavior that goes beyond
the basic light settings.

**Note**
The basic [Light settings](../lights/light_object.md)
are applied on top of the light output node.

Light shader nodes are edited in the [Shader Editor](../shader_nodes/index.md)
when the editor is set to *Light* context and a light object is selected.

### Emission Shader

Section anchor. ^rst-97163f99eb077e1e

Light objects use an [Emission](../shader_nodes/shader/emission.md) shader
to define their output.

The *Emission* shader controls:

- **Color**: The spectral color of the emitted light.
- **Strength**: The intensity of the emitted light.

The output of the *Emission* shader must be connected to the
[Light Output](../shader_nodes/output/light.md) node.

### Using Shader Nodes

Section anchor. ^rst-7d0ae13568fc1993

By default, lights use a simple node setup consisting of an *Emission* shader
connected directly to the *Light Output*.

More advanced setups can be created using additional shader and utility nodes, for example:

- Mixing multiple *Emission* shaders to create layered light colors.
- Using [Texture](../shader_nodes/textures/index.md) nodes to vary light color
or intensity across the light surface.
- Driving light intensity or color using math nodes or animation.

This makes it possible to create effects such as patterned lights, animated flicker,
or lights that change color based on time or other inputs.

### Light Output

Section anchor. ^rst-592006ae31e60147

The [Light Output](../shader_nodes/output/light.md) node defines the final
shader used by the light object.
Only shader nodes connected to this output affect the light's appearance in Cycles.

### Limitations

Section anchor. ^rst-6a612469350e23cf

- Shader-based light definitions are only supported in **Cycles**.
EEVEE uses simplified light models and ignores light shader node trees.
- Only *Emission*-based shading contributes to lighting.
Other shader types (such as *BSDF* shaders) have no effect when used on lights.

Using shader nodes for lights provides fine-grained control and enables procedural
lighting workflows that are not possible with standard light settings alone.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/light_settings.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/light_settings.html)
