---
title: LineForce — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/line-force.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/line-force.md
license: CC-BY-4.0 prose; MIT code samples
---

# LineForce

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/line-force.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mover constraints, including [LineForce](../../reference/engine/classes/LineForce.md), see [mover constraints](../mover-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



The [LineForce](../../reference/engine/classes/LineForce.md) constraint applies force along the theoretical line connecting its two [Attachments](../../reference/engine/classes/Attachment.md). As the end points (attachments) move, the direction of force will change accordingly.

[Upstream media: Demo video of LineForce constraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/LineForce-Demo.mp4)


## Force location

By default, force is applied to either parent at its attachment location. If desired, force can be focused at each parent's center of mass by toggling on [ApplyAtCenterOfMass](../../reference/engine/classes/LineForce.md).

<GridContainer numColumns="2">
  

    [Upstream media: Video showing ApplyAtCenterOfMass set to false](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/LineForce-ApplyAtCenterOfMass-False.mp4)

    
ApplyAtCenterOfMass = **false**

  

  

    [Upstream media: Video showing ApplyAtCenterOfMass set to true](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/LineForce-ApplyAtCenterOfMass-True.mp4)

    
ApplyAtCenterOfMass = **true**

  

</GridContainer>

## Inverse square law

When [InverseSquareLaw](../../reference/engine/classes/LineForce.md) is true, the force magnitude is multiplied by the inverse square of the distance, meaning the force will increase exponentially as the two attachments get closer together, like magnets. When using this setting, it's recommended that you set a [MaxForce](../../reference/engine/classes/LineForce.md) threshold to prevent infinite force if the attachments align precisely.

<GridContainer numColumns="2">
  

    [Upstream media: Video showing InverseSquareLaw set to false](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/LineForce-InverseSquareLaw-False.mp4)

    
InverseSquareLaw = **false**

  

  

    [Upstream media: Video showing InverseSquareLaw set to true](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/LineForce-InverseSquareLaw-True.mp4)

    
InverseSquareLaw = **true**

  

</GridContainer>

## Reactionary force

By default, the constraint only applies force to [Attachment0](../../reference/engine/classes/Constraint.md), while [Attachment1](../../reference/engine/classes/Constraint.md) remains unaffected. However, force can be applied to both attachments in **equal and opposite directions** by enabling [ReactionForceEnabled](../../reference/engine/classes/LineForce.md).

<GridContainer numColumns="2">
  

    [Upstream media: Video showing ReactionForceEnabled set to false](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/LineForce-ReactionForceEnabled-False.mp4)

    
ReactionForceEnabled = **false**

  

  

    [Upstream media: Video showing ReactionForceEnabled set to true](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/LineForce-ReactionForceEnabled-True.mp4)

    
ReactionForceEnabled = **true**

  

</GridContainer>

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
