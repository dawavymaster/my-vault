---
title: Mover constraints — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/mover-constraints.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/mover-constraints.md
license: CC-BY-4.0 prose; MIT code samples
---

# Mover constraints

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/mover-constraints.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import ConstraintVisualization from '../includes/studio/constraint-visualization.md'
import ConstraintSimulation from '../includes/studio/constraint-simulation.md'

The physics engine includes the following [Constraints](../reference/engine/classes/Constraint.md) that apply force or torque to move one or more assemblies. In addition, various [mechanical constraints](mechanical-constraints.md) are available which behave as conceptual mechanical connections, including hinges, springs, ropes, and more.










<Button href="../physics/constraints/linear-velocity.md" size="large"  variant="contained" fullWidth>Linear Velocity</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/LinearVelocity-Demo.mp4" />
<p></p>

[LinearVelocity](../reference/engine/classes/LinearVelocity.md) applies force on an assembly to maintain a constant velocity along a 3D vector, line, or 2D plane














<Button href="../physics/constraints/angular-velocity.md" size="large" variant="contained" fullWidth>Angular Velocity</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/AngularVelocity-Demo.mp4" />
<p></p>

[AngularVelocity](../reference/engine/classes/AngularVelocity.md) applies torque on an assembly to maintain a constant angular velocity














<Button href="../physics/constraints/align-position.md" size="large" variant="contained" fullWidth>Align Position</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/AlignPosition-Demo.mp4" />
<p></p>

[AlignPosition](../reference/engine/classes/AlignPosition.md) applies force to move two attachments together, or to move one attachment to a goal position














<Button href="../physics/constraints/align-orientation.md" size="large" variant="contained" fullWidth>Align Orientation</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/AlignOrientation-Demo.mp4" />
<p></p>

[AlignOrientation](../reference/engine/classes/AlignOrientation.md) applies torque to align two attachments, or to align one attachment with a goal orientation














<Button href="../physics/constraints/vector-force.md" size="large" variant="contained" fullWidth>Vector Force</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/VectorForce-Demo.mp4" />
<p></p>

[VectorForce](../reference/engine/classes/VectorForce.md) applies constant linear force on an assembly














<Button href="../physics/constraints/torque.md" size="large" variant="contained" fullWidth>Torque</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/Torque-Demo.mp4" />
<p></p>

[Torque](../reference/engine/classes/Torque.md) applies constant torque on an assembly from its center of mass














<Button href="../physics/constraints/line-force.md" size="large" variant="contained" fullWidth>Line Force</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/LineForce-Demo.mp4" />
<p></p>

[LineForce](../reference/engine/classes/LineForce.md) applies force along the theoretical line connecting its two attachments














<Button href="../physics/constraints/animation.md" size="large" variant="contained" fullWidth>Animation Constraint</Button>
<p></p>
<CardMedia component="video" controls src="../assets/physics/constraints/AnimationConstraint-Demo.mp4" />
<p></p>

[AnimationConstraint](../reference/engine/classes/AnimationConstraint.md) constrains its [Attachments](../reference/engine/classes/Attachment.md) by an offset transform [CFrame](../reference/engine/datatypes/CFrame.md).











## Constraint visualization

<ConstraintVisualization components={props.components} />

## Create constraints

Mover constraints typically connect one or two [Attachments](../reference/engine/classes/Attachment.md) or [Bones](../reference/engine/classes/Bone.md). When connected to [Bones](../reference/engine/classes/Bone.md), the constraint will use their animated position and orientation.

To create a mechanical constraint, you can either insert one from the **Constraint** picker/button or through the [Explorer](../studio/explorer.md) window.





### Constraint Picker



1. In Studio's **Model** tab toolbar, click‑hold over the small corner arrow on a constraint button to open its picker menu, then select the desired constraint.

   [Upstream media: Constraint pickers indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Constraint-Pickers.png)

2. In the 3D viewport, hover over any [Part](../reference/engine/classes/Part.md) or [MeshPart](../reference/engine/classes/MeshPart.md) and click to add a new [Attachment](../reference/engine/classes/Attachment.md) to the part at the visualized point. Alternatively, hover over and click an existing [Attachment](../reference/engine/classes/Attachment.md) or [Bone](../reference/engine/classes/Bone.md) to use it for the constraint.

3. Some mover constraints utilize or support a **secondary** attachment in their functionality, so the tool might prompt you to repeat the previous step on another [Part](../reference/engine/classes/Part.md), [MeshPart](../reference/engine/classes/MeshPart.md), or [Attachment](../reference/engine/classes/Attachment.md), or [Bone](../reference/engine/classes/Bone.md).

   <GridContainer numColumns="2">
   

   [Upstream media: AngularVelocity using one attachment](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Constraint-AngularVelocity-Labeled.jpg)
   
[AngularVelocity](constraints/angular-velocity.md) using one attachment

   

   

   [Upstream media: AlignPosition using two attachments](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Constraint-AlignPosition-Labeled.jpg)
   
[AlignPosition](constraints/align-position.md) using two attachments

   

   </GridContainer>





### Explorer



1. In the [Explorer](../studio/explorer.md) hierarchy, hover over the intended parent, click the **&CirclePlus;** button, and insert the desired constraint from the dropdown menu, such as a [LinearVelocity](constraints/linear-velocity.md) constraint.

   [Upstream media: New LinearVelocity in Explorer window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/LinearVelocity.png)

1. With the new constraint selected, locate its currently empty **Attachment0** property in the [Properties](../studio/properties.md) window.

   [Upstream media: Constraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/LinearVelocity-Attachment0-Unassigned.png)

1. Link the **Attachment0** property to an [Attachment](../reference/engine/classes/Attachment.md) or [Bone](../reference/engine/classes/Bone.md) in two consecutive steps:

   1. In the [Properties](../studio/properties.md) window, click in the **Attachment0** row to reveal the selection cursor.

   2. In the [Explorer](../studio/explorer.md) hierarchy, click on the target [Attachment](../reference/engine/classes/Attachment.md) or [Bone](../reference/engine/classes/Bone.md).

   

   

   [Upstream media: Mouse pointer hovering over Attachment0 property in Properties window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/LinearVelocity-Link-Attachment0-1.png)
   

   

   [Upstream media: Target attachment indicated in Explorer window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/LinearVelocity-Link-Attachment0-2.png)
   

   


1. Some mover constraints use or support a **secondary** [Attachment](../reference/engine/classes/Attachment.md) or [Bone](../reference/engine/classes/Bone.md) in their functionality. If necessary, repeat the previous step on the **Attachment1** property in the **Properties** window. For instance:

   - By default, [AlignPosition](constraints/align-position.md) and [AlignOrientation](constraints/align-orientation.md) align their primary attachment (**Attachment0**) with a secondary attachment (**Attachment1**).
   - [LineForce](constraints/line-force.md) **requires** two attachments to apply force along the theoretical line connecting them.






## Physical simulation

<ConstraintSimulation components={props.components} />

## Legacy mover conversion

If your game relies on legacy [BodyMover](../reference/engine/classes/BodyMover.md)‑based constraints, review the following notes when converting to modern mover constraints.

<BaseAccordion>

`BodyPosition` &nbsp;⟩&nbsp; `AlignPosition`



[AlignPosition](../reference/engine/classes/AlignPosition.md) satisfies the majority of use cases covered by the deprecated [BodyPosition](../reference/engine/classes/BodyPosition.md) mover. To sync with how the legacy mover treated each component independently and allowed a different force along each dimension, the [ForceLimitMode](../reference/engine/classes/AlignPosition.md) property of [AlignPosition](../reference/engine/classes/AlignPosition.md) allows the constraint to operate in [Magnitude](../reference/engine/enums/ForceLimitMode.md) mode or [PerAxis](../reference/engine/enums/ForceLimitMode.md) mode:

- In [Magnitude](../reference/engine/enums/ForceLimitMode.md) mode, the existing behavior is preserved and [MaxForce](../reference/engine/classes/AlignPosition.md) is interpreted as a magnitude.

- In [PerAxis](../reference/engine/enums/ForceLimitMode.md) mode, the force along each axis can be specified independently. Because the maximum force is specified as a vector, the reference frame of the force can also be specified through the [ForceRelativeTo](../reference/engine/classes/AlignPosition.md) property with [World](../reference/engine/enums/ActuatorRelativeTo.md), [Attachment0](../reference/engine/enums/ActuatorRelativeTo.md), and [Attachment1](../reference/engine/enums/ActuatorRelativeTo.md) options. Additionally, the formulation for the internal controller is modified to match that of [BodyPosition](../reference/engine/classes/BodyPosition.md).


</BaseAccordion>

<BaseAccordion>

`BodyGyro` &nbsp;⟩&nbsp; `AlignOrientation`



[AlignOrientation](../reference/engine/classes/AlignOrientation.md) satisfies the majority of use cases covered by the deprecated [BodyGyro](../reference/engine/classes/BodyGyro.md) mover. The [AlignType](../reference/engine/classes/AlignOrientation.md) modes of [AlignOrientation](../reference/engine/classes/AlignOrientation.md)  provide sufficient freedom for most applications and the combination of multiple constraints can replicate the vector torque limit. Additionally, the [PrimaryAxisLookAt](../reference/engine/enums/AlignType.md) mode forces the primary axis of the constraint's first attachment ([Attachment0](https://create.roblox.com/docs/reference/engine/classes/AlignOrientation.md%29) to always point towards the second attachment ([Attachment1](https://create.roblox.com/docs/reference/engine/classes/AlignOrientation.md%29), making it a lot easier to add things such as motion tracking security cameras or guided missiles.


</BaseAccordion>

<BaseAccordion>

`BodyVelocity` &nbsp;⟩&nbsp; `LinearVelocity`



[LinearVelocity](../reference/engine/classes/LinearVelocity.md) satisfies the majority of use cases covered by the deprecated [BodyVelocity](../reference/engine/classes/BodyVelocity.md) mover. Although the legacy mover allows for a [MaxForce](../reference/engine/classes/BodyVelocity.md) vector, the typical application of that vector force was to zero a particular component, allowing the constraint to be disabled along that dimension. [LinearVelocity](../reference/engine/classes/LinearVelocity.md) achieves a similar effect by operating in distinct [VelocityConstraintMode](../reference/engine/classes/LinearVelocity.md) modes that corresponded to one ([Line](https://create.roblox.com/docs/reference/engine/enums/VelocityConstraintMode.md%29), two ([Plane](https://create.roblox.com/docs/reference/engine/enums/VelocityConstraintMode.md%29), and three ([Vector](https://create.roblox.com/docs/reference/engine/enums/VelocityConstraintMode.md%29) dimensions.

Additionally, the [ForceLimitMode](../reference/engine/classes/LinearVelocity.md) property with the option of [PerAxis](../reference/engine/enums/ForceLimitMode.md) accommodates any applications of the vector force with all non‑zero components, such as an increase in the force along a single axis to counteract gravity.


</BaseAccordion>

<BaseAccordion>

`BodyAngularVelocity` &nbsp;⟩&nbsp; `AngularVelocity`



Although [AngularVelocity](../reference/engine/classes/AngularVelocity.md) has some discrepancies with the deprecated [BodyAngularVelocity](../reference/engine/classes/BodyAngularVelocity.md) mover, specific cases related to those discrepancies have not been highlighted by the community, nor internally.

As a separate improvement, [AngularVelocity](../reference/engine/classes/AngularVelocity.md) works with [Attachments](../reference/engine/classes/Attachment.md) and the [RelativeTo](../reference/engine/classes/AngularVelocity.md) property lets you specify the [CFrame](../reference/engine/datatypes/CFrame.md) in which the force is specified, for example [World](../reference/engine/enums/ActuatorRelativeTo.md) or [Attachment1](../reference/engine/enums/ActuatorRelativeTo.md).


</BaseAccordion>

<BaseAccordion>

`BodyForce`/`BodyThrust` &nbsp;⟩&nbsp; `VectorForce`



[VectorForce](../reference/engine/classes/VectorForce.md) satisfies all use cases offered by the deprecated [BodyForce](../reference/engine/classes/BodyForce.md) and [BodyThrust](../reference/engine/classes/BodyThrust.md) movers. The modern constraint works with [Attachments](../reference/engine/classes/Attachment.md) and its [RelativeTo](../reference/engine/classes/VectorForce.md) property lets you apply force to a relative offset from center, similar to how [BodyThrust.Location](../reference/engine/classes/BodyThrust.md) worked.


</BaseAccordion>

<BaseAccordion>

`RocketPropulsion` &nbsp;⟩&nbsp; `LineForce`/`AlignOrientation`



A combination of [LineForce](../reference/engine/classes/LineForce.md) and [AlignOrientation](../reference/engine/classes/AlignOrientation.md) satisfies the majority of use cases covered by the deprecated [RocketPropulsion](../reference/engine/classes/RocketPropulsion.md) mover. In the example of a guided missile, [LineForce](../reference/engine/classes/LineForce.md) can be used to control the "follow&nbsp;target" behavior of [RocketPropulsion](../reference/engine/classes/RocketPropulsion.md) while [AlignOrientation](../reference/engine/classes/AlignOrientation.md) and its [LookAtPosition](../reference/engine/classes/AlignOrientation.md) property can be used to control the "face&nbsp;target" behavior.


</BaseAccordion>

Related: [Subject index](../../Indexes/physics.md) · [Reference home](../../INDEX.md)
