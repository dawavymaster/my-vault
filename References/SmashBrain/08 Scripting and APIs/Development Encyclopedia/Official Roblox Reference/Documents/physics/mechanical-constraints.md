---
title: Mechanical constraints — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/mechanical-constraints.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/mechanical-constraints.md
license: CC-BY-4.0 prose; MIT code samples
---

# Mechanical constraints

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/mechanical-constraints.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import ConstraintVisualization from '../includes/studio/constraint-visualization.md'
import ConstraintSimulation from '../includes/studio/constraint-simulation.md'

The physics engine includes the following [Constraints](../reference/engine/classes/Constraint.md) that behave as conceptual mechanical connections, including hinges, springs, ropes, and more. In addition, various [mover constraints](mover-constraints.md) are available to exert directional or rotational force upon [assemblies](assemblies.md).










<Button href="../physics/constraints/ball-socket.md" size="large" variant="contained" fullWidth>Ball Socket</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/BallSocket-Demo.mp4" />
<p></p>

[BallSocketConstraint](../reference/engine/classes/BallSocketConstraint.md) forces its two attachments into the same position and allows them to freely rotate about all three axes, with optional limits to restrict both tilt and twist














<Button href="../physics/constraints/hinge.md" size="large" variant="contained" fullWidth>Hinge</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/Hinge-Demo.mp4" />
<p></p>

[HingeConstraint](../reference/engine/classes/HingeConstraint.md) allows its two attachments to rotate about one axis, with optional assigned power for motor or servo behavior














<Button href="../physics/constraints/prismatic.md" size="large" variant="contained" fullWidth>Prismatic</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/Prismatic-Demo.mp4" />
<p></p>

[PrismaticConstraint](../reference/engine/classes/PrismaticConstraint.md) allows two attachments to slide along one axis but not rotate, with optional assigned power for mechanisms like sliding doors and elevator platforms














<Button href="../physics/constraints/cylindrical.md" size="large" variant="contained" fullWidth>Cylindrical</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/Cylindrical-Demo.mp4" />
<p></p>

[CylindricalConstraint](../reference/engine/classes/CylindricalConstraint.md) allows its attachments to slide along one axis and rotate about another axis, with optional assigned angular and/or linear power














<Button href="../physics/constraints/spring.md" size="large" variant="contained" fullWidth>Spring</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/Spring-Demo.mp4" />
<p></p>

[SpringConstraint](../reference/engine/classes/SpringConstraint.md) applies a force on its attachments based on spring and damper behavior, with an optional minimum/maximum length














<Button href="../physics/constraints/torsion-spring.md" size="large" variant="contained" fullWidth>Torsion Spring</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/TorsionSpring-Demo.mp4" />
<p></p>

[TorsionSpringConstraint](../reference/engine/classes/TorsionSpringConstraint.md) applies torque based on a relative angle and relative angular velocity, in an attempt to bring two axes from two parts together














<Button href="../physics/constraints/universal.md" size="large" variant="contained" fullWidth>Universal</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/Universal-Demo.mp4" />
<p></p>

[UniversalConstraint](../reference/engine/classes/UniversalConstraint.md) ensures two axes on two assemblies remain perpendicular, useful for applications such as vehicle power transmission to rear drive shafts, robotics, and more














<Button href="../physics/constraints/rope.md" size="large" variant="contained" fullWidth>Rope</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/Rope-Demo.mp4" />
<p></p>

[RopeConstraint](../reference/engine/classes/RopeConstraint.md) prevents two attachments from separating further than a defined length, with optional behavior as an extending or contracting winch














<Button href="../physics/constraints/rod.md" size="large" variant="contained" fullWidth>Rod</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/Rod-Demo.mp4" />
<p></p>

[RodConstraint](../reference/engine/classes/RodConstraint.md) keeps two attachments separated by a defined length, with optional limits on rotational tilt














<Button href="../physics/constraints/plane.md" size="large" variant="contained" fullWidth>Plane</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/Plane-Demo.mp4" />
<p></p>

[PlaneConstraint](../reference/engine/classes/PlaneConstraint.md) moves two attachments into a position/orientation along a plane, and both attachments remain free to translate and rotate unless otherwise constrained














<Button href="../physics/constraints/weld.md" size="large" variant="contained" fullWidth>Weld</Button>
<p></p>

[WeldConstraint](../reference/engine/classes/WeldConstraint.md) connects two [BaseParts](../reference/engine/classes/BasePart.md) and ensures they stay in the same relative position and orientation to each other, even if they are not touching














<Button href="../physics/constraints/rigid.md" size="large" variant="contained" fullWidth>Rigid</Button>
<p></p>

[RigidConstraint](../reference/engine/classes/RigidConstraint.md) connects two [Attachments](../reference/engine/classes/Attachment.md) or [Bones](../reference/engine/classes/Bone.md) and ensures they stay in the same relative position/orientation to each other, even if they are not touching














<Button href="../physics/constraints/no-collision.md" size="large" variant="contained" fullWidth>No Collision</Button>
<p></p>

[NoCollisionConstraint](../reference/engine/classes/NoCollisionConstraint.md) prevents collisions between two specific parts, but those parts may still register collisions with the rest of the world











## Constraint visualization

<ConstraintVisualization components={props.components} />

## Create constraints

All mechanical constraints must connect one or two [Attachments](../reference/engine/classes/Attachment.md) or [Bones](../reference/engine/classes/Bone.md), except for [WeldConstraint](constraints/weld.md) and [NoCollisionConstraint](constraints/no-collision.md). When connected to [Bones](../reference/engine/classes/Bone.md), the constraint will use their animated position and orientation.

To create a mechanical constraint, you can either insert one from the **Constraint** picker/button or through the [Explorer](../studio/explorer.md) window.





### Constraint Picker



1. In Studio's **Model** tab toolbar, click‑hold over the small corner arrow on a constraint button to open its picker menu, then select the desired constraint.

   [Upstream media: Constraint pickers indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Constraint-Pickers.png)

2. In the 3D viewport, hover over any [Part](../reference/engine/classes/Part.md) or [MeshPart](../reference/engine/classes/MeshPart.md) and click to add a new [Attachment](../reference/engine/classes/Attachment.md) to the part at the visualized point. Alternatively, hover over and click an existing [Attachment](../reference/engine/classes/Attachment.md) or [Bone](../reference/engine/classes/Bone.md) to use it for the constraint.

3. Most mechanical constraints require a **secondary** attachment in their functionality, so the tool will typically prompt you to repeat the previous step on another [Part](../reference/engine/classes/Part.md), [MeshPart](../reference/engine/classes/MeshPart.md), [Attachment](../reference/engine/classes/Attachment.md), or [Bone](../reference/engine/classes/Bone.md).

   

   [Upstream media: SpringConstraint connecting two attachments on separate blocks. One block is green and the other is blue.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Creation-Diagram.jpg)
   
Completed [SpringConstraint](constraints/spring.md) connecting two attachments

   






### Explorer




Note that [WeldConstraint](constraints/weld.md) and [NoCollisionConstraint](constraints/no-collision.md) do not utilize [Attachments](../reference/engine/classes/Attachment.md) or [Bones](../reference/engine/classes/Bone.md), so their linking properties in the following steps are **Part0**/**Part1**, not **Attachment0**/**Attachment1**. Similarly, you'll need to select a [Part](../reference/engine/classes/Part.md) or [MeshPart](../reference/engine/classes/MeshPart.md) to complete the link, not an [Attachment](../reference/engine/classes/Attachment.md) or [Bone](../reference/engine/classes/Bone.md).



1. In the [Explorer](../studio/explorer.md) hierarchy, hover over the intended parent, click the **&CirclePlus;** button, and insert the desired constraint from the dropdown menu, such as a [SpringConstraint](constraints/spring.md).

   [Upstream media: New SpringConstraint in Explorer hierarchy.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/SpringConstraint.png)

1. With the new constraint selected, locate its currently empty **Attachment0** property in the [Properties](../studio/properties.md) window.

   [Upstream media: Constraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/SpringConstraint-Attachment0-Unassigned.png)

1. Link the **Attachment0** property to an [Attachment](../reference/engine/classes/Attachment.md) or [Bone](../reference/engine/classes/Bone.md) in two consecutive steps:

   1. In the [Properties](../studio/properties.md) window, click in the **Attachment0** row to reveal the selection cursor.

   2. In the [Explorer](../studio/explorer.md) hierarchy, click on the target [Attachment](../reference/engine/classes/Attachment.md) or [Bone](../reference/engine/classes/Bone.md).

   

   

   [Upstream media: Mouse pointer hovering over Attachment0 property in the Properties window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/SpringConstraint-Link-Attachment0-1.png)
   

   

   [Upstream media: Target attachment indicated in Explorer hierarchy.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/SpringConstraint-Link-Attachment0-2.png)
   

   


1. Most mechanical constraints require a **secondary** [Attachment](../reference/engine/classes/Attachment.md) or [Bone](../reference/engine/classes/Bone.md) in their functionality. If necessary, repeat the previous step on the **Attachment1** property in the [Properties](../studio/properties.md) window.






## Physical simulation

<ConstraintSimulation components={props.components} />

Related: [Subject index](../../Indexes/physics.md) · [Reference home](../../INDEX.md)
