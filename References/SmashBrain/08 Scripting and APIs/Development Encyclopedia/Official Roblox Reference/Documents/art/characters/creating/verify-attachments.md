---
title: Verify attachment placement — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/characters/creating/verify-attachments.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/verify-attachments.md
license: CC-BY-4.0 prose; MIT code samples
---

# Verify attachment placement

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/verify-attachments.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Attachment points are non-rendered objects of your avatar where rigid accessories attach to. Each template includes the required attachments at their expected locations ending with **\_Att**. Before exporting, it's important to verify the attachment position and, if necessary, adjust the location if you made any changes to the shape of your model.

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Pre-Attachment.png)  
Original template attachment positions



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Post-Attachment.png)
Attachments after adjustment


</GridContainer>

Center attachment points at their respective locations. Each attachment should overlap approximately halfway with the character's mesh.

This tutorial only changes the head of your model, so you only need to adjust the **Hat**, **Hair** and **FaceFront** attachments. To enable visibility and verify your head attachment point:

1. If you haven't already, enable [disabled objects](index.md#disabled-objects) in your Outliner.
1. In the Outliner, find the `Joints` parent object.
1. Hold <kbd>Shift</kbd> and click the **Hide** icon for the `Joints` object to hide everything.
1. Expand the `Joints` object's hierarchy and unhide `Head_Geo`, `Hat_Att`, `Hair_Att`, and `FaceFront_Att`.
   1. If required, disable **Disable In Viewport** [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/blender-ui/Disabled-Icon.png) next to the \_Att objects.
1. In the viewport, verify the placement of the attachments. The goblin's head is shorter than the starting template, so the attachments require minor vertical adjustment.
1. Select the attachments, then switch to **Edit** mode.
1. Using the **Grab** tool, position the attachments vertically along the y-axis until they are about halfway embedded in the head.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Cleanup_02.mp4)

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
