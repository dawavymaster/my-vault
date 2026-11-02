---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Nodes; Shader Nodes
# Introduction

Section anchor. ^rst-c6786ff71aeb56f1

Materials, lights and backgrounds are all defined using a network of shading nodes.
These nodes output values, vectors, colors and shaders.

## Shaders

Section anchor. ^rst-5f7b24db405eae5c

An important concept to understand when building node setups is
that of the *shader socket*. The output of all surface and
volume shaders is a shader, describing lighting interaction at the surface or of the volume,
rather than the color of the surface.

There are a few types of shaders available as nodes:

**BSDF (Bidirectional Scattering Distribution Function) shader**
Describe light reflection, refraction and absorption at an object surface.
**Emission shader**
Describe light emission at an object surface or in a volume.
**Volume shader**
Describe light scattering inside a volume.
**Background shader**
Describe light emission from the environment.

Each shader node has a color input, and outputs a shader.
These can then be mixed and added together using Mix and Add Shader nodes.
No other operations are permitted.
The resulting output can then be used by the renderer to compute all light interactions,
for direct lighting or global illumination.

**See also**
[Shaders](shader/index.md)
## Textures

Section anchor. ^rst-2507db4ab3cbfa98

Blender has various built in procedural texture nodes,
with texture coordinates and various parameters as input, and a color or value as output.
No texture data-blocks are needed; instead node groups can be used for reusing texture setups.

For UV mapping and texture painting in the 3D Viewport, the Image Texture node must be used.
When setting such a node as active, it will be displayed in the 3D Viewport
while using [Texture color](../workbench/color.md) mode.
This method can be used to preview painted textures while texture painting.

The default texture coordinates for all nodes are Generated coordinates,
except for Image textures that use UV coordinates by default.
Each node includes some options to modify the texture mapping and resulting color,
and these can be edited in the texture properties.

**See also**
[Textures](textures/index.md)
## More

Section anchor. ^rst-bdacf6924c2fa7ea

Nodes for geometric data, texture coordinates,
layering shaders and non-physically-based tricks can be found in:

- [Vector Nodes](utilities/vector/index.md)
- [Color Nodes](color/index.md)
- [Utilities Nodes](utilities/index.md)

## Open Shading Language

Section anchor. ^rst-c0dc1a4fedeef6f5

In Cycles, custom nodes can be written using the [Open Shading Language](../cycles/osl/index.md)

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/introduction.html)
