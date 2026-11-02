---
title: Rig a simple mesh — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/modeling/rig-a-simple-mesh.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/rig-a-simple-mesh.md
license: CC-BY-4.0 prose; MIT code samples
---

# Rig a simple mesh

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/rig-a-simple-mesh.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

You can create a **rigged mesh** using a third party modeling tool such as [Blender](https://www.blender.org) or [Maya](https://www.autodesk.com/products/maya/overview). You should rig a model after designing it, but prior to [exporting](export-requirements.md).

To rig a simple model in Blender:

- [Set up Blender](#set-up-blender) to Studio's relative scene units before importing a model to rig.
- [Create and reposition bones](#create-a-bone-structure) within the mesh object.
- [Parent the mesh to the armature](#parent-armature) to bind the bone armature to the mesh object.
- [Assign vertices to specific bones](#assign-vertices-to-bones) to define which parts of the mesh is driven by which bones.
- [Test your rigged mesh](#test) to ensure that the bones are properly positioned and influenced within the mesh.



  This guide uses a downloadable [example robot model](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/reference-files/shoebot-base-model.fbx) and [Blender version 3.0](https://www.blender.org/download/releases/3-0/). If you are using another version of Blender, there may be minor differences in UI and settings.
  


## Set up Blender

To start the process of creating a rigged mesh, first set up the following in your Blender project:

1. Open a new **General** project in Blender.
2. Select the default shape, camera, and lights, then press <kbd>Delete</kbd>.

### Import a model

For this example, import a [robot model](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/reference-files/shoebot-base-model.fbx) into Blender as your mesh object.

To import an existing `.fbx` model:

1. In the topbar, click **File**. A pop-up menu displays.
2. Select **Import**, then the file format of the model you're importing. For this example, select **FBX (.fbx)** and the `.fbx` reference model. The model displays on the 3D viewport.

   [Upstream media: Imported Model](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/rigging-simple/rigging-r1-imported.png)

## Create a bone structure

Now that your model is within Blender, you must add an **armature** and **bones** to your mesh object. An **armature** is a skeleton-like rigging object that acts as a container for bones, while **bones** are objects that control the movement and deformation of the group of vertices, or **vertex group**, that surround the bone.

### Add an armature

An armature is a structure required to add bones to your mesh. After you add in an armature, you can create and reposition any number of bones inside of your mesh object.

To add an armature:

1. At the top of the 3D viewport, select **Add** &rarr; **Armature**.

2. For better visualization of the bones, in the left-hand navigation of the **Properties Editor**, navigate to **Armature Object Properties**.

3. In the **Viewport Display** section, navigate to the **Show** property, then enable **In&nbsp;Front**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/rigging-simple/2-adding-armature.mp4)


### Add and position bones

When you add an armature to your project, Blender automatically adds one bone to the armature at a default position and scale which will act as the root bone.

To add and position two additional bones:

1. Click on the **bone** to highlight it.
2. At the top of the 3D viewport, click on the Mode dropdown, then switch to **Edit Mode**.
3. In the Viewport, click **Add** &rarr; **Single Bone**. Perform this step twice.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/rigging-simple/3.1-positioning-bones.mp4)


4. In the Viewport or Outliner, click on **a newly created bone** to highlight it.
5. Press <kbd>G</kbd> and use your mouse to drag the bone onto the **right arm**.
6. Click on the second bone and press <kbd>G</kbd> to drag the bone on the **left arm**.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/rigging-simple/3.2-positioning-bones.mp4)


7. Click on the top of the **right bone** so that the tip is highlighted. Press <kbd>G</kbd> to drag and orient the bone horizontally toward the right.
8. Click on the top of the **left bone** so that the tip is highlighted. Press <kbd>G</kbd> to drag and orient the bone horizontally toward the left.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/rigging-simple/3.3-positioning-bones.mp4)


9. In the Outliner, double-click and **rename** your bones so they can be easily referenced later.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/rigging-simple/4-rename-bones.mp4)


## Parent armature

After you create and position the bone structure, you need to connect the armature to the mesh object by parenting the armature to the mesh object.

In this guide, you should also use Blender's **Automatic Weights** function when you are parenting an armature, as it automatically adds weights and influences to your mesh.

To parent an armature to a mesh:

1. At the top of the 3D viewport, click on the Mode dropdown, then switch back to **Object Mode**.
2. Press <kbd>Alt</kbd><kbd>A</kbd> (Windows) or <kbd>⌥</kbd><kbd>A</kbd> (Mac) to deselect every object.
3. Hold <kbd>Shift</kbd> and select the **mesh object** and then the **armature**. The selection order is important.
4. In the **Viewport**, right-click on the mesh object. A pop-up menu displays.
5. Select **Parent**, then **With Automatic Weights**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/rigging-simple/5-parenting-armature.mp4)


## Assign vertices to bones

With your armature connected to the mesh object, you can now assign the mesh vertices of your limbs to be fully influenced by their corresponding
bones. As a rigid model, each limb will completely bend and articulate when the bones are rotated, which is ideal for a non-organic character like a robot.

To assign bone influence to the left and right arms:

1. In Object Mode, select the **robot mesh object**.
2. In the Mode dropdown, switch to **Edit Mode**.
3. At the top-right of the Viewport, switch to **X-Ray** view using the Material Preview options.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/rigging-simple/6.1-assigning-vertices.mp4)


4. Drag and select the vertices you want to move with the right bone.
5. Navigate to the **Object Properties** panel.
6. In the **Vertex Group** section, select the name of the bone you want to assign and click **Assign**.
7. **Repeat steps 4-6** for the other bone and arm vertices.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/rigging-simple/6.2-assigning-vertices.mp4)


8. Drag and select the rest of the vertices in the center of the robot.
9. Navigate to the **Object Properties** panel.
10. In the Vertex Group section, select the **Middle bone** and click **Assign**.

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/rigging-simple/6.3-assigning-vertices.mp4)


## Test

You can test your rig in different poses in Pose mode. It's important to test your rigs after applying or changing influences before exporting.

To test your applied influences:

1. In **Object Mode**, select any part of your model.
2. At the top of the 3D viewport, click on the Mode dropdown, then switch to **Pose** mode.
3. Hold <kbd>Shift</kbd> and click the bone you want to test to highlight it, then press <kbd>R</kbd> to test the rotation.
4. Press <kbd>Alt</kbd><kbd>A</kbd> (<kbd>⌥</kbd><kbd>A</kbd>) to deselect the current bone, then reselect and test another bone.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/rigging-simple/7-testing.mp4)




   To reset the rotation of a selected bone to neutral, press <KeyboardInput>Alt</KeyboardInput>+<KeyboardInput>R</KeyboardInput>. While rotating, you can also press your mouse's scroll wheel to change the axes of your rotation.



The robot model is now a rigged mesh and ready to [export](export-requirements.md) to Studio. For reference, you can download the [final export](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/reference-files/shoebot-rigged-model.fbx) (`.fbx`) of the model rigged in this guide.

Related: [Subject index](../../../Indexes/art.md) · [Reference home](../../../INDEX.md)
