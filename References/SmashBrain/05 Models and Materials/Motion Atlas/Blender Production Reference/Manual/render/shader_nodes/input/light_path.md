---
title: "Light Path Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/light_path.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/light_path.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/light_path.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeLightPath`. ^rst-724baefb58ec7380

# Light Path Node

Section anchor. ^rst-b1247e568b9328fe

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeLightPath.webp).
> Figure option: :align: right
> Figure option: :alt: Light Path Node.
The *Light Path* node is used to find out for which kind of incoming ray the shader is being executed;
particularly useful for non-physically-based tricks. More information about the meaning of each type
is in the [Light Paths](../../cycles/render_settings/light_paths.md) documentation.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

This node has no inputs.

## Properties

Section anchor. ^rst-46f4fccb20c2a7dd

This node has no properties.

## Outputs

Section anchor. ^rst-0bd61353978ea2af

**Is Camera Ray**
1.0 if shading is executed for a camera ray, otherwise 0.0.
**Is Shadow Ray**
1.0 if shading is executed for a shadow ray, otherwise 0.0.
**Is Diffuse Ray**
1.0 if shading is executed for a diffuse ray, otherwise 0.0.
**Is Glossy Ray**
1.0 if shading is executed for a glossy ray, otherwise 0.0.
**Is Singular Ray **Cycles Only****
1.0 if shading is executed for a singular ray, otherwise 0.0.
**Is Reflection Ray **Cycles Only****
1.0 if shading is executed for a reflection ray, otherwise 0.0.
**Is Transmission Ray **Cycles Only****
1.0 if shading is executed for a transmission ray, otherwise 0.0.
**Is Volume Scatter Ray **Cycles Only****
1.0 if shading is executed for a volume scatter ray, otherwise 0.0.
**Ray Length **Cycles Only****
Distance traveled by the light ray from the last bounce or camera.
**Ray Depth**
Number of times the ray has been reflected or transmitted on interaction with a surface.

**Note**
Passing through a
[transparent](../../cycles/render_settings/light_paths.md#^rst-7cf10c1c9004b544)
shader does not count as a normal "bounce".

**Diffuse Depth **Cycles Only****
Number of times the ray has gone through diffuse reflection or transmission.
**Glossy Depth **Cycles Only****
Number of times the ray has gone through glossy reflection or transmission.
**Transparent Depth **Cycles Only****
Number of times the ray has gone through a transparent surface.
**Transmission Depth **Cycles Only****
Number of times the ray has gone through a transmissive surface.
A typical use case is to avoid black spots in the render (caused by rays hitting
the bounce limit) by switching from a transmissive to a diffuse shader past a
certain point. See [Mix Shader](../shader/mix.md).
**Portal Depth: **Cycles Only****
Number of times the ray has passed through a [Ray Portal BSDF](../shader/ray_portal.md).

## EEVEE Support

Section anchor. ^rst-5002d9d84bd85c01

EEVEE has no real concept of rays, but in order to ease the workflow between Cycles and EEVEE,
some of the outputs are supported in particular cases.

- *Is Camera*: Supported.
- *Is Shadow*: Supported.
- *Is Diffuse*: Supported.
- *Is Glossy*: Supported.
- *Is Singular*: Not supported. Same as *Is Glossy*.
- *Is Reflection*: Not supported. Same as *Is Glossy*.
- *Is Transmission*: Not supported. Same as *Is Glossy*.
- *Ray Length*: Distance from the camera to the shading point.
- *Ray Depth*: Indicates the current bounce when baking the light cache.
- *Diffuse Depth*: Same as Ray Depth but only when baking diffuse light.
- *Glossy Depth*: Same as Ray Depth but only when baking specular light.
- *Transparent Depth*: Not supported. Defaults to 0.
- *Transmission Depth*: Not supported. Same as *Glossy Depth*.

**Note**
*Is Glossy* does not work with Screen Space Reflections/Refractions
but does work with reflection planes (whether used with SSR or not).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/light_path.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/light_path.html)
