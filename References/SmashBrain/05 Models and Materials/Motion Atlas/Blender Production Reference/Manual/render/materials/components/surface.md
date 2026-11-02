---
title: "Surfaces"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/materials/components/surface.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/components/surface.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/components/surface.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Surfaces

Section anchor. ^rst-9699e156867d1ebc

The surface shader defines the light interaction at the surface of the mesh.
One or more BSDF (Bidirectional Scattering Distribution Function)\ s specify
if incoming light is reflected back, refracted into the mesh, or absorbed.

Emission defines how light is emitted from the surface,
allowing any surface to become a light source.

## Terminology

Section anchor. ^rst-2b23eb3f3a3d4c78

**BSDF**
Stands for Bidirectional Scattering Distribution Function.
It defines how light is reflected and refracted at a surface.
**Reflection**
BSDFs reflect an incoming ray on the same side of the surface.
**Transmission**
BSDFs transmit an incoming ray through the surface, leaving on the other side.
**Refraction**
BSDFs are a type of *Transmission*, transmitting an incoming ray and
changing its direction as it exits on the other side of the surface.

## BSDF Parameters

Section anchor. ^rst-10df20873bc3951d

A major difference from non-physically-based renderers is that direct light reflection from
lights and indirect light reflection of other surfaces are not decoupled, but rather handled
using a single BSDF (Bidirectional Scattering Distribution Function).
This limits the possibilities a bit, but we believe overall it is helpful in creating
consistent-looking renders with fewer parameters to tune.

**Roughness**
For the glossy BSDF (Bidirectional Scattering Distribution Function)\ s,
the *roughness* parameter controls the sharpness of the reflection, from 0.0 (perfectly sharp)
to 1.0 (very soft).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/components/surface.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/materials/components/surface.html)
