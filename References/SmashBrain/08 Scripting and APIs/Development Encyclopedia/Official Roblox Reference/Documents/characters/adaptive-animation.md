---
title: Adaptive Animation — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: characters/adaptive-animation.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/characters/adaptive-animation.md
license: CC-BY-4.0 prose; MIT code samples
---

# Adaptive Animation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/characters/adaptive-animation.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Roblox's **Adaptive Animation** system allows animations to play seamlessly between custom characters with unique body types, rigs, and proportions. This feature utilizes [HumanoidRigDescription](../reference/engine/classes/HumanoidRigDescription.md) and [DigitsRigDescription](../reference/engine/classes/DigitsRigDescription.md) objects within your character model so that you can customize, modify, and map the internal joints of your custom character for universal animation support.

After importing a character rig, you can access several Studio tools to help you remap your joints and set a baseline T-pose reference to better support animations. After configuring your rig, your custom character can playback any R15 animation, or any animation that has been published from a character with [HumanoidRigDescription](../reference/engine/classes/HumanoidRigDescription.md) and [DigitsRigDescription](../reference/engine/classes/DigitsRigDescription.md) objects.

<GridContainer numColumns="2">
  

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/adaptive-animation/Import-Custom-Humanoid.png)
  
Seamlessly import custom characters into Studio as a `Custom Humanoid` rig type.

  

  

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/adaptive-animation/Assign-Joints-A.png)
  
Modify and adjust the generated [HumanoidRigDescription](../reference/engine/classes/HumanoidRigDescription.md) to ensure compatibility with universal animations.

  

</GridContainer>

## Modify custom character rig

When importing a rig as a `Custom Humanoid`, Studio attempts to automatically configure the model's [HumanoidRigDescription](../reference/engine/classes/HumanoidRigDescription.md) and [DigitsRigDescription](../reference/engine/classes/DigitsRigDescription.md) objects. When necessary, you can use the joint assignment and T-pose tools to fine-tune or adjust the automated changes.



You can follow along with your own custom character or the [reference character](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/reference-files/Snow.fbx) featured within this guide. The reference character is a modified version of Blender Studio's [Snow](https://studio.blender.org/characters/snow/v4/) character combined with Blender's [base mesh](https://www.blender.org/download/demo-files/) assets.



### Import model

Use the 3D Importer to import a character model, then use the Adaptive Animation system to add [HumanoidRigDescription](../reference/engine/classes/HumanoidRigDescription.md) and [DigitsRigDescription](../reference/engine/classes/DigitsRigDescription.md) objects:

1. In the **Home** tab, click the **Import** button to open the 3D Importer. A file browser opens.
2. Select your rigged character's `.fbx` or `.gltf` file. The 3D Importer loads a preview of the character model.
3. In the **Rig General** section, set **Rig Type** to **Custom**.
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/adaptive-animation/Import-Custom-Humanoid.png)
4. Select the **Import** button. The character displays in your workspace as a [Model](../reference/engine/classes/Model.md).
5. In the **Avatar** tab, click the **Adaptive Animation** button. The **Remap Rig** panel displays.
6. In the **Remap Rig** panel, click the **Create** button. The Adaptive Animation systems generates a [HumanoidRigDescription](../reference/engine/classes/HumanoidRigDescription.md) object and a [DigitsRigDescription](../reference/engine/classes/DigitsRigDescription.md) for each hand.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/adaptive-animation/Rig-DataModel.png)

### Assign joints

The Adaptive Animation system requires at least 15 of your character's joints to map to Roblox's [standardized 15 joints skeleton](../avatar/character-bodies/specifications.md). While the automated import process attempts to make this assignment automatically, you can verify and reassign joints by using the joint assignment tool.

When you select your model's [HumanoidRigDescription](../reference/engine/classes/HumanoidRigDescription.md) or [DigitsRigDescription](../reference/engine/classes/DigitsRigDescription.md) objects, the joint assignment tool's **visual picker** displays in the top right of the 3D viewport with a view of the standard Roblox skeleton. To assign joints, you can either click the joints in the 3D viewport or visual picker, then click the corresponding joint in the other view. When a joint is assigned, the joint icon **turns orange** in both the 3D viewport and the visual picker.

When using the joint assignment tool, the visual picker displays:

- All 15 standard joint assignments that you are required to assign to your character's rig as a filled-in gray circle.
- All additonal joint assignments that you are not required to assign to your character's rig as empty circle outlines. If your rig is compatible with these extra joints, you can assign them appropriately to help improve animation quality.

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/adaptive-animation/Assign-Joints-B.png)
  
Joints that are not assigned appear as a grey indicator on both the visual picker and the 3D viewport mannequins.

  

  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/adaptive-animation/Assign-Joints-A.png)
  
When assigned, joint indicators turn orange in both the visual picker and the 3D viewport.

  

</GridContainer>

To access and use the joint assignment tool:

1. In the **Explorer** window, expand the model you just imported and select the child [HumanoidRigDescription](../reference/engine/classes/HumanoidRigDescription.md). The Adaptive Animation toolbar displays with the joint assignment tool active, and your character's mesh objects become semi-translucent so you can view its internal joints.
1. In the 3D viewport, click a joint within the character's body, then in the visual picker, select the corresponding joint. The joint indicator turns orange to indicate that it has been assigned.
1. If your character's rig includes optional joints in its hands,
   1. Navigate back to the **Explorer** window, then select one of your model's child [DigitsRigDescription](../reference/engine/classes/DigitsRigDescription.md) objects. The visual picker updates to display a view of your character's left or right hand.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/adaptive-animation/Hand-Rig-View.png)

   1. Assign each optional joint by clicking a joint on the hand, then selecting the corresponding joint in the visual picker.
   1. Repeat this process for the character's other child [DigitsRigDescription](../reference/engine/classes/DigitsRigDescription.md) object.

### Create t-pose

To ensure universal animation support, it's important to set up a standard T-pose configuration as a baseline reference for your character. The Adaptive Animation toolbar offers a T-pose mode with tooling to either automatically position your character to match T-pose requirements, or modify the position and rotation of your joints to ensure the best animation results.



<GridContainer numColumns = "2">
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/adaptive-animation/Tpose-Rotation-A.png)
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/adaptive-animation/Tpose-Rotation-B.png)
</GridContainer>

 <center>To move joints, select the joint while T-pose tooling is active, then use the multi-transform tool to apply a positional or rotational change.</center>




To create a T-pose using T-pose mode:

1. In the Adaptive Animation toolbar, select the **T-pose mode** button to switch to T-pose mode.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/adaptive-animation/T-pose-mode.png)

1. Select the **Enforce T-pose** button to automatically position your character for T-pose requirements.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/adaptive-animation/Enforce-tpose.png)

1. If you need to make adjustments to your character's T-pose,

   1. If you want to rotate both left and right limbs simultaneously, enable the left and right symmetry icon.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/adaptive-animation/Symmetry-Tool.png)

   1. Select one of the upper arm joints near the shoulder. The joint turns blue to indicate that it is selected.
   1. Use the **Rotate** tool to rotate the joint into a T-pose.
   1. If necessary, position the legs and other areas of the body until your rig is in a T-pose.
1. To test your rig's T-pose,
   1. Navigate to the Adaptive Animation toolbar, then use the dropdown to select an animation.
   1. Press the play icon. If an animation doesn't animate correctly, you may need to remap or re-pose your character's rig.



Once your character's rig is configured and saved, that character can [support playback](../animation/index.md) of any R15 animation or animations published from a custom character with a [HumanoidRigDescription](../reference/engine/classes/HumanoidRigDescription.md).

Related: [Subject index](../../Indexes/characters.md) · [Reference home](../../INDEX.md)
