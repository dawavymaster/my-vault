---
title: Inverse Kinematics — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: animation/inverse-kinematics.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/animation/inverse-kinematics.md
license: CC-BY-4.0 prose; MIT code samples
---

# Inverse Kinematics

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/animation/inverse-kinematics.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

[Inverse Kinematics](https://en.wikipedia.org/wiki/Inverse_kinematics) (IK) is a common technique in computer animation to efficiently make characters move and interact realistically with their environment. The process of creating a realistic movement for a character often requires many iterations and minor adjustments of the various joints. With IK, you can pose and animate multiple character parts by posing or adjusting a single object.

This animation technique can provide solutions to the following examples:

<GridContainer numColumns="3">
	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/IK-Place-Hand.mp4)

		
Grab and pose a character's hand while automatically adjusting the related limbs, such as the wrist, elbow, and shoulder.

	

	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/IK-Uneven-Surfaces.mp4)

		
Make a character's feet interact realistically on different surfaces and slopes.

	

   

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/IK-Drag-Accessory.mp4)

		
Grab and move a single target object to quickly create realistic interactions with your character and props.

	

</GridContainer>

## IKControl

You can use an [IKControl](../reference/engine/classes/IKControl.md) to procedurally add IK to your character rigs outside of the **Animation Editor**. Studio allows you to programmatically apply IK to all characters to create realistic movement and interactions in your game.

When adding an [IKControl](../reference/engine/classes/IKControl.md), set the [required properties](#required-properties) correctly to avoid unexpected and unnatural animation results. As with all animation, [test your IKControls](#test-ikcontrols) to ensure that you achieve the desired behavior.

### Required properties

When adding a [IKControl](../reference/engine/classes/IKControl.md) to your character's [Humanoid](../reference/engine/classes/Humanoid.md) or [AnimationController](../reference/engine/classes/AnimationController.md), you must set the following required properties to enable IK:

<table>
<thead>
  <tr>
    <th>Property</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[Type](../reference/engine/classes/IKControl.md)</td>
    <td>Specifies the behavior type of the IK control. See [IKControlType](../reference/engine/enums/IKControlType.md) for the list of behavior options. Common behavior types are `Position` or `Transform`.</td>
  </tr>
  <tr>
    <td>[EndEffector](../reference/engine/classes/IKControl.md)</td>
    <td>A [BasePart](../reference/engine/classes/BasePart.md) or [Bone](../reference/engine/classes/Bone.md) in your character rig that tracks toward the [Target](../reference/engine/classes/IKControl.md). For example, you can set a **LeftHand** bone as a [EndEffector](../reference/engine/classes/IKControl.md) to reach a doorknob object set as the [Target](../reference/engine/classes/IKControl.md).</td>
  </tr>
  <tr>
    <td>[Target](../reference/engine/classes/IKControl.md)</td>
    <td>The object the [EndEffector](../reference/engine/classes/IKControl.md) reaches or points toward. A [Target](../reference/engine/classes/IKControl.md) can be any object with a world position.</td>
  </tr>
  <tr>
    <td>[ChainRoot](../reference/engine/classes/IKControl.md)</td>
    <td>Defines the chain of [BaseParts](../reference/engine/classes/BasePart.md) or [Bones](../reference/engine/classes/Bone.md) that the [IKControl](../reference/engine/classes/IKControl.md) affects. All connected parts between the [ChainRoot](../reference/engine/classes/IKControl.md) and the [EndEffector](../reference/engine/classes/IKControl.md) are affected by the [IKControl](../reference/engine/classes/IKControl.md) using the behavior type defined. 

 For example, if your character's **LeftHand** is set as the [Target](../reference/engine/classes/IKControl.md), you can apply IK to the entire left arm by setting [ChainRoot](../reference/engine/classes/IKControl.md) to the **LeftUpperArm**. To apply IK just to the parts below the elbow, set [ChainRoot](../reference/engine/classes/IKControl.md) to the **LeftLowerArm**.</td>
  </tr>
</tbody>
</table>

### Test IKControls

You can add and edit [IKControl](../reference/engine/classes/IKControl.md) programmatically or directly through the **Explorer**. You can even add and make changes to [IKControl](../reference/engine/classes/IKControl.md) during a Play test to quickly check how various properties affect a character's movements.

To quickly test your [IKControl](../reference/engine/classes/IKControl.md) using an [Attachment](../reference/engine/classes/Attachment.md) as a target:

1. From Studio's mezzanine, [initiate a playtest](../studio/testing-modes.md#playtesting).
2. In the **Explorer** window, navigate to **Workspace** → your user's [Model](../reference/engine/classes/Model.md). This [Model](../reference/engine/classes/Model.md) instance is named as your current Roblox account.
3. Click the **⊕** icon next to your character model's `HumanoidRootPart` and add an **Attachment**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/IK-Add-Attachment.png)

4. Select the **Attachment** and use the **Move** tool to position the object in front of your character in the viewport.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/IK-Move-Attachment.png)

5. In the **Explorer** window, select the **⊕** icon next to your character's [Humanoid](../reference/engine/classes/Humanoid.md) and add an **IKControl**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/IK-Humanoid-Add.png)

6. Select the [IKControl](../reference/engine/classes/IKControl.md) and set the following property values in the **Properties** window:

   1. **Type**: Select `Transform` from the dropdown.
   2. **EndEffector**: Select your model's **LeftHand** [MeshPart](../reference/engine/classes/MeshPart.md) in the **Explorer**.
   3. **Target**: Select the newly created **Attachment** object in the **Explorer**.
   4. **ChainRoot**: Select your model's **LeftUpperArm** [MeshPart](../reference/engine/classes/MeshPart.md) in the **Explorer**.

   <GridContainer numColumns="2">
     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/IK-IKControl-Property.png)
       
IKControl Properties

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/IK-Explorer-Humanoid.png)
       
Explorer - Character Model

     

   </GridContainer>

   Your character's left arm should now reach for the target [Attachment](../reference/engine/classes/Attachment.md). You can experiment with moving the [Attachment](../reference/engine/classes/Attachment.md) or editing the [IKControl](../reference/engine/classes/IKControl.md) properties to achieve different results.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/IK-Drag-Hand.mp4)


### Add constraints

You can use [Constraints](../reference/engine/classes/Constraint.md) to restrict how joints can move when reaching its target. Constraints can ensure joints like the elbows and knees bend naturally, or to make the mechanical joints rotate in a specific orientation.

<GridContainer numColumns="2">


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/elbow-unnatural-pose.png)

Elbow bending unnaturally






[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/elbow-natural-pose.png)

Elbow bending correctly



</GridContainer>

To add constraints to your character using [IKControl](../reference/engine/classes/IKControl.md), your [IKControl](../reference/engine/classes/IKControl.md) and constraint must meet the following conditions:

- The attachments referenced in the constraint's [Attachment0](https://create.roblox.com/docs/reference/engine/classes/Constraint.md%29/%5BAttachment1%5D%28../reference/engine/classes/Constraint) properties attaches to the same parts as the [Motor6D](../reference/engine/classes/Motor6D.md) [Part0](https://create.roblox.com/docs/reference/engine/classes/Motor6D.md%29/%5BPart1%5D%28../reference/engine/classes/Motor6D).
- The relative positions of [Attachment0](https://create.roblox.com/docs/reference/engine/classes/Constraint.md%29/%5BAttachment1%5D%28../reference/engine/classes/Constraint) must equal the corresponding positions of the [Motor6D](../reference/engine/classes/Motor6D.md) [C0](https://create.roblox.com/docs/reference/engine/classes/Motor6D.md%29/%5BC1%5D%28../reference/engine/classes/Motor6D) CFrames.
- The constraint and the IKControl share the same parent [Model](../reference/engine/classes/Model.md).

The following instructions describe the process of adding a [HingeConstraint](../reference/engine/classes/HingeConstraint.md) to restrict the rotation of a character's elbow and adding a [BallSocketConstraint](../reference/engine/classes/BallSocketConstraint.md) to the wrist to limit the rotation angle.

#### Elbow

Characters with [R15 rigs](../avatar/character-bodies/specifications.md#rigging) already include attachments in their joints that you can use to apply the elbow constraint. For the elbow, both the LeftUpperArm and the LeftLowerArm include a `LeftElbowRigAttachment`. Along with adding a constraint, you also need to add additional child attachments to each part's `LeftElbowRigAttachment` to specify which axis the elbow can rotate about.

To add the [HingeConstraint](../reference/engine/classes/HingeConstraint.md) and child attachments:

1. In the **Explorer** window, locate your model's **LeftLowerArm** and click the **⊕ button**.
2. Add a **HingeConstraint** with the name `LeftElbowConstraint`.
3. In the **Explorer** window, navigate to the **LeftUpperArm.LeftElbowRigAttachment** and add an attachment:

   1. Click the **⊕ button** to add an **Attachment** with the name `LeftElbowConstraintAttachment0`.
   2. In the viewport, select the attachment and use the **Rotate tool** to rotate the attachment so the yellow **PrimaryAxis** is the axis of your elbow's expected rotation.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/elbow-primary-axis.png)

   3. Set the **LeftElbowConstraint.Attachment0** property to this new attachment.

4. In the **Explorer** window, navigate to your model's **LeftLowerArm.LeftElbowRigAttachment** add an attachment:

   1. Click the **⊕ button** and add an **Attachment** with the name `LeftElbowConstraintAttachment1`.
   2. Set the **LeftUpperArm.LeftElbowConstraint.Attachment1** property to this new attachment.
   3. Copy the **LeftElbowConstraintAttachment0.CFrameOrientation** property and paste it as the **LeftElbowConstraint.Attachment1.CFrameOrientation** value.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/elbow-natural-pose.png)



If you see a red arrow on the constraint's visualization, that means your attachment orientations are violating the hinge constraint. Go back and make sure the **LeftElbowConstraintAttachment1** has the same orientation as the **LeftElbowConstraintAttachment0**.



Test your IKControl to verify the elbow only rotates about its hinge axis:
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/hinge-constraint.mp4)


#### Wrists

Even with the elbow constraint, the IKControl can still produce unrealistic poses with the wrists.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/wrist-unnatural-pose.png)

The wrist bends unnaturally at certain orientations




You can improve this by adding a [BallSocketConstraint](../reference/engine/classes/BallSocketConstraint.md) to limit the rotation of the wrist. While this is similar to the process for adding a [HingeConstraint](../reference/engine/classes/HingeConstraint.md) to the elbow, you can use the [LimitsEnabled](../reference/engine/classes/BallSocketConstraint.md) property on this constraint to further control the range of motion of the wrist.

To add a [BallSocketConstraint](../reference/engine/classes/BallSocketConstraint.md) for the wrist:

1. In the **Explorer** window, locate your model's **LeftHand** and click the **⊕ button**.
   1. Add a **BallSocketConstraint** with the name `LeftWristConstraint`.
2. Locate your model's **LeftLowerArm.LeftWristRigAttachment** and add an attachment:
   1. Click the **⊕ button** and add an **Attachment** with the name `LeftWristConstraintAttachment0`.
   2. In the viewport, select the attachment and use the **Rotate tool** to rotate the attachment so the yellow PrimaryAxis points toward the model's fingertips.
      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/wrist-primary-axis.png)
   3. Set the **LeftWristConstraint.Attachment0** property to the new `LeftWristConstraintAttachment0`.
3. Locate your model's **LeftHand.LeftWristRigAttachment** and add an attachment:
   1. Click the **⊕ button** and add an **Attachment** with the name `LeftWristConstraintAttachment1`.
   2. Copy the **LeftWristConstraintAttachment0.CFrameOrientation** property and paste it as the **LeftWristConstraintAttachment1.CFrameOrientation** property.
   3. Set the **LeftWristConstraint.Attachment1** property to this new **LeftWristConstraintAttachment1**.
4. In the **Explorer** window, select the **LeftWristConstraint**.
5. In the **Properties** window, set the following:
   1. Enable **LimitsEnabled**.
   2. Set **UpperAngle** to `80`. This controls how much the constraint's axis can rotate, and 80 degrees is approximately how much the wrist should be able to bend.
6. Depending on your character you may want to tweak the direction the cone is pointing in. You can do this by using the **Rotate tool** to rotate the constraint's **Attachment0**.

When selecting the **LeftWristConstraint**, a green cone appears visualizing the wrist's range of motion.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/wrist-cone.png)

With the constraint set up, test the IKControl with the hand pointing down in front of the character and the wrist should rotate and bend more realistically.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/ball-socket-constraint.mp4)

Related: [Subject index](../../Indexes/animation.md) · [Reference home](../../INDEX.md)
