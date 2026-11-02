---
title: "Collider"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/simulation/collider.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/collider.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/collider.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Collider
# Collider

Section anchor. ^rst-a380bbe0341a1697

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCollider.webp).
> Figure option: :align: right
> Figure option: :alt: Collider node.
Set up a mesh as an external collider for simulation nodes.

## Inputs

Section anchor. ^rst-086eab58d87b4f80

**Geometry**
The collider geometry.

**Deforming**
Should be enabled if the collider geometry is deforming over time.
In this case each point of the collider is interpolated individually.

If the geometry is not deforming then this option can be disabled for improved performance.
This is also possible when the surface is transformed as an instance without changing local
positions.

**Boundary**
Changes behavior such that colliding geometry is kept inside the collider instead of outside.

**Edge Contacts**
Enable contact detection between simulated geometry and collider mesh edges. This prevents
intersection in case of thin geometry and/or colliders with sharp angles.

Without edge contacts edges can pass through faces as long as the end points are outside the
collider. On smooth colliders this effect may not be noticeable. In this case edge contacts can
be disabled for improved performance.

**Warning**
Edge contacts are currently only supported for curve geometry (hair simulation).

**Margin**
Additional collision offset from the surface to avoid penetration.

**Friction**
Coefficient for static and dynamic friction. Small friction coefficients model a slippery
material while larger values create sticky behavior.

The exact meaning of the coefficient can be understood as the tangent of the *friction angle*
([wikipedia ](https://en.wikipedia.org/wiki/Friction#Role_of_the_normal_force)):
When the angle of the contact force to the surface normal is small the contact is in
*static friction* and sticks the surface. Once the contact force exceeds the friction angle it
enters *dynamic friction* and slows down proportional to the tangential velocity.

**Softness**
Allow soft collision by correcting positions proportional to penetration depth.

**Filter**
Comma-separated list of filter tags this collider should apply to. Only simulated geometries with
at least one matching tag will collide with it.

### Debug

Section anchor. ^rst-6a8b1bdf171fe1ff

**Error Threshold**
Threshold for computing relative error contribution. The relative error of a contact is 1 or less
when the contact penetration is less than this threshold after applying the solver.

## Outputs

Section anchor. ^rst-557910e2a907e745

**Geometry**
The input geometry with additional collider information attached.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/collider.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/simulation/collider.html)
