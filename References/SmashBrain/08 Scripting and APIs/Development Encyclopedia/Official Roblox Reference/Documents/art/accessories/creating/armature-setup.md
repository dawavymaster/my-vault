---
title: Armature setup — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/accessories/creating/armature-setup.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/armature-setup.md
license: CC-BY-4.0 prose; MIT code samples
---

# Armature setup

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/armature-setup.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

**Rigging** is the process that enables the clothing object to move and deform with a Roblox character's rigging armature. In this tutorial, you'll parent the t-shirt to Roblox's provided [standard R15 rig](../../../avatar/character-bodies/specifications.md#standard-r15-rigs) and verify the Automatic Skinning Transfer data. After rigging, be sure to test out some basic poses to ensure that your clothes move and stretch correctly with any character body.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Texturing-Complete.png)
    
Clothing mesh with no rigging data

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Rigging-Pose-Tests.png)
    
Clothing mesh with rigging data performing pose tests

  

</GridContainer>

The next two rigging sections cover the following processes:

1. Downloading and appending a standard R15 armature to your project.
1. Parenting the rig with Blender's automatic weights.
1. Testing poses.

## Transfer armature

Roblox provides base rigging armatures that you can import into your own project. While it is possible to create your own rigs, importing a premade rig with the proper configuration saves you time and reduces the potential for error.

To import a standard R15 rig into your file:

1. Download Roblox's [Rig_and_Attachments_Template.blend](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/reference-files/Rig_and_Attachments_Templates.zip), but do not open this project.
1. In your current clothing project, return to **Object** mode.
1. Navigate to **File** > **Append**, and select the saved **Rig_And_Attachments_Template.blend** file. An additional folder structure appears.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Rigging-Append-Browser.png)

1. Select **Armature** > **Armature** and press **Append**. An armature object is added to your workspace.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Rigging-Armature-Appended.png)

1. Reorient the armature:

   1. With the armature active, open the **Item tool** sidebar.
   1. Adjust the rotation so the armature is correctly aligned with your mesh.
   1. After alignment, navigate to **Object** > **Apply** > **All Transforms** to freeze your new rotation values.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Rigging-Freeze-Transforms.png)

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Rigging_01.mp4)


## Parent armature

With the armature rig in place, you can use Blender's **Parent with Automatic Weights** functionality to quickly set your t-shirt mesh as a child of the armature. This feature also applies vertex weighting, or **skinning**, automatically to your mesh, which can save you significant time over skinning your clothing manually.

To parent the t-shirt to the rig:

1. Select **LongSleeve**, then hold <kbd>Shift</kbd> and click the **Armature** object. Ensure that the armature object is the last object selected.
1. Right-click in the viewport, then select **Parent** > **With Automatic Weights** from the contextual menu.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Rigging-Auto-Weights.png)

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Rigging_02.mp4)

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
