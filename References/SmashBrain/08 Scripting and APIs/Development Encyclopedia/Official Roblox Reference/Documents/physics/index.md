---
title: Physics — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Physics

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/index.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Roblox uses a rigid body physics engine. [BaseParts](../reference/engine/classes/BasePart.md) are subject to physical forces as long as they are not [Anchored](../reference/engine/classes/BasePart.md). You can create physical [assemblies](#assemblies) using attachments and constraints, and you can detect and control [collisions](#collisions) between objects using events and collision filtering.

## Assemblies

An [assembly](assemblies.md) is one or more [BaseParts](../reference/engine/classes/BasePart.md) connected by rigid constraints or motors (animated rigid joints). Assemblies can be set to an initial linear or angular velocity, or their behavior can be affected through [constraints](#constraints).



  

    [Upstream media: A light blue cube against a dark blue background that represents an assembly of 1 part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/assemblies/Assembly-Example-Block.png)
    
1&nbsp;assembly; 1&nbsp;part

  

  

    [Upstream media: A humanoid character model against a dark blue background that represents an assembly of 18 parts.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/assemblies/Assembly-Example-Avatar.png)
    
1&nbsp;assembly; 18&nbsp;parts

  

  

    [Upstream media: A pirate that represents an assemble of 179 parts.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/assemblies/Assembly-Example-Ship.png)
    
1&nbsp;assembly; 179&nbsp;parts

  




## Constraints

Non-anchored assemblies react to force from gravity and collisions, but physical force can also be applied and simulated through [mechanical&nbsp;constraints](mechanical-constraints.md) or [mover&nbsp;constraints](mover-constraints.md).





### Mechanical


Mechanical constraints include familiar objects like [hinges](constraints/hinge.md), [springs](constraints/spring.md), and [ropes](constraints/rope.md) which can be used to build mechanisms. Each is summarized in the [mechanical&nbsp;constraints](mechanical-constraints.md) guide.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Spring-Demo.mp4)





### Mover


Mover constraints apply velocity, force, or torque to assemblies, align assemblies by position or orientation, and more. Each is summarized in the [mover&nbsp;constraints](mover-constraints.md) guide.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Torque-RelativeTo-Attachment0.mp4)






## Collisions

Collision events automatically occur when two [BaseParts](../reference/engine/classes/BasePart.md) touch or stop touching in the 3D world. You can [detect](../workspace/collisions.md) these collisions through the [Touched](../reference/engine/classes/BasePart.md) and [TouchEnded](../reference/engine/classes/BasePart.md) events which occur regardless of either part's [CanCollide](../reference/engine/classes/BasePart.md) property value.

Through [collision filtering](../workspace/collisions.md#collision-filtering) techniques such as collision groups or part‑to‑part filtering, you can control which physical assemblies collide with others.

See the [collisions](../workspace/collisions.md) guide for more details on detecting and filtering collisions.

## Network ownership

In order to support complex physical mechanisms while also aiming for a smooth and responsive experience for players, the Roblox physics engine utilizes a **distributed physics** system in which computations are distributed between the server and all connected clients. Within this system, the engine assigns **network ownership** of physically simulated [BaseParts](../reference/engine/classes/BasePart.md) to either a client or server to divide the work of calculating physics. See the [network ownership](network-ownership.md) guide for further details.

## Adaptive timestepping

The engine emphasizes best performance by automatically assigning assemblies to one of three simulation rates. For scenarios featuring complex mechanisms like tanks, you can improve stability by setting a fixed timestep. See the [adaptive timestepping](adaptive-timestepping.md) guide for more information.

## Sleep system

When an assembly is not moving or accelerating, the Roblox physics engine improves performance by automatically stops simulating the assembly. See the [sleep system](sleep-system.md) guide for details.

Related: [Subject index](../../Indexes/physics.md) · [Reference home](../../INDEX.md)
