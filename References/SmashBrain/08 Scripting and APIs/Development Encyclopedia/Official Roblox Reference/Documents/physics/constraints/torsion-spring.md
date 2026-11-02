---
title: TorsionSpring — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/torsion-spring.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/torsion-spring.md
license: CC-BY-4.0 prose; MIT code samples
---

# TorsionSpring

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/torsion-spring.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mechanical constraints, including [TorsionSpringConstraint](../../reference/engine/classes/TorsionSpringConstraint.md), see [Mechanical constraints](../mechanical-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



A [TorsionSpringConstraint](../../reference/engine/classes/TorsionSpringConstraint.md) applies torque based on a relative angle and relative angular velocity. It attempts to bring two axes from two parts together and is useful for [hinged](hinge.md) swinging doors with a spring-back effect.

[Upstream media: Demo video of TorsionSpringConstraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/TorsionSpring-Demo.mp4)




Correct orientation of a torsion spring's attachments is important. The constraint will attempt to bring the [SecondaryAxis](../../reference/engine/classes/Attachment.md) of each attachment, visualized by the orange arrows, into alignment. When building mechanisms like swinging doors, ensure that the secondary axes are **perpendicular** to the intended axis of rotation.



## Damping

The [Damping](../../reference/engine/classes/TorsionSpringConstraint.md) value controls how fast the spring's oscillation dies down. A value of 0 allows the spring to oscillate endlessly, while higher values bring the spring to a rest more quickly.

<GridContainer numColumns="2">
  

    [Upstream media: Video showing Damping set to 0](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/TorsionSpring-Damping-0.mp4)

    
Damping = **0**

  

  

    [Upstream media: Video showing Damping set to 50](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/TorsionSpring-Damping-50.mp4)

    
Damping = **50**

  

</GridContainer>

## Stiffness

[Stiffness](../../reference/engine/classes/TorsionSpringConstraint.md) sets the torsional strength of the spring. Higher values create a spring that responds with more force.

## Limits

Enabling the [LimitsEnabled](../../reference/engine/classes/TorsionSpringConstraint.md) property exposes the [MaxAngle](../../reference/engine/classes/TorsionSpringConstraint.md) value to restrict the spring's range within a cone; it also exposes the [Restitution](../../reference/engine/classes/TorsionSpringConstraint.md) value which defines the elasticity of the attachments when they reach their limit.

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
