---
title: "Ray Portal BSDF"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/ray_portal.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/ray_portal.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/ray_portal.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeBsdfRayPortal`. ^rst-74b16682a87d993e

# Ray Portal BSDF

Section anchor. ^rst-80b22ee37d902a4d

**Cycles Only**

The *Ray Portal BSDF* node transports rays that enter to another location
in the scene. It can be used to render portals for visual effects, and
other production rendering tricks.

It acts much like a [Transparent BSDF](transparent.md):
render passes are passed through,
and it is affected by light path max transparent bounces.

**Note**
- The *Ray Portal BSDF* only allows rays to pass through it in one direction. Add a
second portal at the target location to make rays go in the other direction as well.

- Light sampling does not work efficiently through portals. This can lead to increased
noise from lights on the other side of portals. Particularly small lights may be very
noisy, or not pass through at all.

## Inputs

Section anchor. ^rst-fdc0005dfe786d91

**Color**
Tint rays passing through the portal.
**Position**
Ray start position at new location. Defaults to the current position,
matching the Position output of the
[Geometry node](../input/geometry.md).
**Direction**
Ray direction at the new location. Defaults to the current view direction,
which is the same as the negation of the Incoming output of the
[Geometry node](../input/geometry.md).

## Properties

Section anchor. ^rst-2dfeacc64da3dc7f

This node has no properties.

## Outputs

Section anchor. ^rst-dd8fb767d710e375

**BSDF**
Standard shader output.

## Examples

Section anchor. ^rst-256c770cfa59f84a

One use case for the *Ray Portal BSDF* is to connect two spaces together to
create effects like a portal to an alternative dimension, or "impossible spaces"
where something is bigger or smaller on the inside than expected.

To set up a *Ray Portal BSDF* for a technique like this, augment the
*Position* and *Incoming* outputs of the
[Geometry node](../input/geometry.md) to set the exit point
and direction of the ray through the portal. Here are some examples:

### Simple Offset

Section anchor. ^rst-dc3bab61dc540edb

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_ray-portal-bsdf_simple-ray-offset-nodes.jpg).
This simple node setup offsets the ray position.
In this example, the ray is offset 0 units along the X axis,
4 units along the Y axis, and 5 units along the Z axis.

### Portal

Section anchor. ^rst-657b57994f4ebceb

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_ray-portal-bsdf_gateway-example.jpg).
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_ray-portal-bsdf_ray-augmentation-nodes.jpg).
In this example, the *Location of Portal Target* and *Rotation of Portal Target*
vectors are obtained from a target portal object using
[Drivers](../../../animation/drivers/introduction.md).

### Camera Feed

Section anchor. ^rst-ae849a684f6feea4

Along with augmenting rays, the ray position and ray direction can be replaced,
for effects like a camera feed on a screen.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_ray-portal-bsdf_portal-to-screen-example.jpg).
Using the Ray Portal BSDF to replicate the effect of a camera feed on a screen.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_ray-portal-bsdf_portal-to-screen-nodes.jpg).
Node setup for replicating a camera feed like effect on a screen.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/ray_portal.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/ray_portal.html)
