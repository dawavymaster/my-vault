---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/materials/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Materials control the appearance of meshes, curves, volumes and other objects.
They define the substance that the object is made of, its color and texture,
and how light interacts with it.

Physically based materials can be created using
the [Principled BSDF](../shader_nodes/shader/principled.md),
[Principled Hair](../shader_nodes/shader/hair_principled.md),
and [Principled Volume](../shader_nodes/shader/volume_principled.md) shaders.
With these uber shaders, a wide variety of materials including
plastic, glass, metal, cloth, skin, hair, smoke and fire can be created.

A flexible [shading nodes](../shader_nodes/introduction.md) system is used
to set up textures and create entirely different types of materials like toon shading.

## Setting up Materials

Section anchor. ^rst-41313b2053651299

Materials can be created in either the [Material properties](../../editors/properties_editor.md),
or in the [Shader Editor](../../editors/shader_editor.md).
These provide a different view of the same shader nodes and material settings.

The default Shading workspace has a Shader Editor and a 3D Viewport that can be set to
Material Preview or Rendered shading, to interactively preview how the material interacts
with objects and lights in the scene.

Materials are data-blocks that can be [assigned](assignment.md)
to one or more objects, and different materials can be assigned to different parts of meshes.

Image textures can be created from scratch in [Texture Paint Mode](../../sculpt_paint/texture_paint/index.md),
or by loading in existing images with the [Image Texture node](../shader_nodes/textures/image.md).
A variety of [procedural texture nodes](../shader_nodes/textures/index.md) is also available.

## Components

Section anchor. ^rst-72766268b2d23e52

Materials consist of three shaders, defining the appearance of the surface,
the volume inside the object, and the displacement of the surface.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_introduction_shaders.svg).
> Figure option: :align: center
### Surface Shader

Section anchor. ^rst-c94e5be15d380434

The [surface shader](components/surface.md) controls the textures
and light interaction at the surface of the mesh.

### Volume Shader

Section anchor. ^rst-91c4c2620f6823c9

The [volume shader](components/volume.md) defines the interior of the mesh.
A material can have just a volume shader for cases like smoke and fire,
or it can be combined with a surface shader for materials like cloudy glass.

### Displacement

Section anchor. ^rst-7feb74efdf5fee98

The shape of the surface and the volume inside it may be altered by
[displacement](components/displacement.md).
This way, textures can then be used to make the mesh surface more detailed.

Depending on the settings, the displacement may be virtual,
only modifying the surface normals to give the impression of displacement,
which is known as bump mapping, or a combination of real and virtual displacement.

## Physically Based Shading

Section anchor. ^rst-747400d6ba0f167c

The material system is built with physically-based rendering in mind,
separating how a material looks and which rendering algorithm is used to render it.
This makes it easier to achieve realistic results and balanced lighting,
though there are a few things to keep in mind.

In order for materials to work well with global illumination, they should be energy conserving.
That means they cannot reflect more light than comes in.
This property is not strictly enforced, but if colors are in the range 0.0 to 1.0, and
BSDF (Bidirectional Scattering Distribution Function)\ s are only mixed together with
the Mix Shader node, this will automatically be true.

It is however, possible to break this,
with color values higher than 1.0 or using the Add Shader node, but one must be careful when
doing this to keep materials behaving predictably under various lighting conditions.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/materials/introduction.html)
