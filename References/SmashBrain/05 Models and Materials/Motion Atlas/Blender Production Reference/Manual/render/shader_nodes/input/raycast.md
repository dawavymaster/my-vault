---
title: "Raycast Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/raycast.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/raycast.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/raycast.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeRaycast`. ^rst-5bedd290997a101e

# Raycast Node

Section anchor. ^rst-750cb376be1b117a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeRaycast.webp).
> Figure option: :align: right
> Figure option: :alt: Raycast node.
The *Raycast* node traces a ray in the Scene and reports information from the first surface it hits (if any).

This is an expensive node and can significantly slow down renders.
You can [bake](../../cycles/baking.md) the results to improve render times.

**Cycles Only**
The Raycast node interprets all scene geometry as opaque.
It doesn't take transparency into account to discard hits.

**EEVEE Only**
The Raycast node has the usual [Screen-Space Effects limitations](../../eevee/limitations/limitations.md#^rst-6de93e2530e970de).

**Tip**
Objects can be excluded from ray cast intersections by disabling
[Raycast](../../eevee/object_settings/object_data.md#^rst-b700ee664b6dbe18) in the object's
visibility settings.

This can be useful to prevent helper geometry or other objects from
being detected by the Raycast node.

## Inputs

Section anchor. ^rst-ebb1e8a2fd9c394e

**Position**
The starting position of the ray.
When not connected, the surface position is used.

**Direction**
The direction the ray goes towards.
When not connected, the surface normal is used.

**Length**
The maximum distance the ray can travel before being considered "no hit".

## Properties

Section anchor. ^rst-d1f3ef39ac14d999

**Only Local**
Only report hits against the object itself, not other objects.

## Outputs

Section anchor. ^rst-b3ebc2cd1c4bb34a

**Is Hit**
One if a hit was detected, zero otherwise.

**Self Hit**
One if the detected hit was against the object itself, zero otherwise.

**Hit Distance**
The distance the ray has traveled before the hit.
If no hit is found, the ray *Length* is returned.

**Hit Position**
The hit location.
If no hit is found, a zero vector is returned.

**Hit Normal**
The geometry *Normal* of the hit surface.
If no hit is found, a zero vector is returned.

## Attributes

Section anchor. ^rst-8be1ceedb14a007e

**Cycles Only**

Geometry attributes at the intersection point can be accessed.
Add attributes in the Sample Attributes panel in the node editor sidebar,
and new attribute sockets appear on the node.
Fill in the attribute name and link the new output socket to use the value.
When no intersection is found, the attribute output is zero.

EEVEE does not support attribute access, and outputs attributes as zero.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/raycast.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/raycast.html)
