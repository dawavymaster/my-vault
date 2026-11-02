---
title: Test poses — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/accessories/creating/test-poses.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/test-poses.md
license: CC-BY-4.0 prose; MIT code samples
---

# Test poses

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/test-poses.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

With the clothing mesh parented to an armature, you can now perform quick tests to verify that your t-shirt deforms correctly.



If you see issues with the deformation of your clothing, you may need to correct the issue with weight-painting, a technique for manually applying skinning data to your meshes.

This tutorial doesn't cover the process of weight-painting. For additional resources on manually weight painting and instructions on updating skinning data on meshes, see the following resources:

- [Skin a simple mesh](../../modeling/skin-a-simple-mesh.md)
- [Skin a humanoid mesh](../../modeling/skin-a-humanoid-model.md)




To test your t-shirt's movement:

1. With your armature active, navigate to the Properties Editor > **Armature Properties** tab.
1. In **Viewport Display** > **Show**, enable **In Front**. The **In Front** property enables you to easily see and access the bones for posing.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Rigging-Bones-In-Front.png)

1. Switch to **Pose** mode, then click on various bones and press <kbd>R</kbd> to rotate and set a pose. After pressing <kbd>R</kbd>:

   1. Click to save the rotation.
   1. Right-click to cancel an unsaved rotation.
   1. If you have saved a rotation, reset your pose in the viewport with right-click and select **Clear User Transforms**.

1. Try various natural poses of your character to ensure that your clothing stretches and fits correctly. When you are done, do **not** delete the armature as it is a vital component for your t-shirt to layer correctly in Studio.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Rigging_03.mp4)




You've completed the rigging section of this tutorial. If desired, download a [reference sample](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/reference-files/checkpoint/3_LongSleeve-Rigging-Complete.blend) of this project for comparison.

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
