---
title: Spring — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/spring.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/spring.md
license: CC-BY-4.0 prose; MIT code samples
---

# Spring

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/spring.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mechanical constraints, including [SpringConstraint](../../reference/engine/classes/SpringConstraint.md), see [Mechanical constraints](../mechanical-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



A [SpringConstraint](../../reference/engine/classes/SpringConstraint.md) applies a force on its attachments based on spring and damper behavior. You can customize a spring's [damping](#damping) and [stiffness](#stiffness), as well as set minimum and maximum [limits](#limits) on the spring's length.

[Upstream media: Demo video of SpringConstraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Spring-Demo.mp4)


## Free length

[FreeLength](../../reference/engine/classes/SpringConstraint.md) defines the natural resting length of the spring. If the attachments are further apart than the free length, they are forced together; if the attachments are closer together than the free length, they are forced apart.

## Damping

The [Damping](../../reference/engine/classes/SpringConstraint.md) value controls how fast the spring's oscillation dies down. A value of 0 allows the spring to oscillate endlessly, while higher values bring the spring to a rest more quickly.

## Stiffness

[Stiffness](../../reference/engine/classes/SpringConstraint.md) sets the strength of the spring. Higher values create a spring that responds with more force when its attachments are closer together or further apart than [FreeLength](../../reference/engine/classes/SpringConstraint.md).

<GridContainer numColumns="2">
  

    [Upstream media: Video showing Stiffness set to 25](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Spring-Stiffness-25.mp4)

    
Stiffness = **25**

  

  

    [Upstream media: Video showing Stiffness set to 500](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Spring-Stiffness-500.mp4)

    
Stiffness = **500**

  

</GridContainer>

## Limits

Enabling the [LimitsEnabled](../../reference/engine/classes/SpringConstraint.md) property exposes the [MinLength](../../reference/engine/classes/SpringConstraint.md) and [MaxLength](../../reference/engine/classes/SpringConstraint.md) values for setting the minimum and maximum length of the spring. If the spring's attachments reach these limits, they stop moving apart from one another without restitution.

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
