---
title: Work with parts — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/curriculums/building/work-with-parts.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/building/work-with-parts.md
license: CC-BY-4.0 prose; MIT code samples
---

# Work with parts

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/building/work-with-parts.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

**Parts** are basic 3D shapes that Roblox provides out-of-the-box for building in the 3D space. In this chapter, let's explore how to insert parts of all shapes and sizes, change their position and rotation for your obby, then anchor them in the air so that they don't fall due to Studio's gravity.

## Insert parts

There are five different part shapes that you can insert from the toolbar to build environments in your games: **block**, **sphere**, **cylinder**, **wedge**, and **corner wedge**. While you can join these part shapes together in unique ways to form more complex shapes, this lesson focuses on keeping the shapes as-is for your obby's platforms.





	

	[Upstream media: A single Block part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Block.png)
	
<center>Block</center>

	





	

	[Upstream media: A single Sphere part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Sphere.png)
	
<center>Sphere</center>

	





	

	[Upstream media: A single Cylinder part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Cylinder.png)
	
<center>Cylinder</center>

	





	

	[Upstream media: A single Wedge part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Wedge.png)
	
<center>Wedge</center>

	





	

	[Upstream media: A single Corner Wedge part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Corner-Wedge.png)
	
<center>Corner Wedge</center>

	






To insert a part for your first platform:

1. <Chip label="OPTIONAL" size="small" variant="outlined" /> When you insert parts, they appear at the exact center of your camera view. Select the **START** platform, then press <kbd>F</kbd> to focus the camera on this part so your additional platforms insert near the start of the obby.

   

   If you want more control over where the part inserts into the 3D space, use your mouse to zoom in and center your view where you want to insert your part.
   


1. In the **Home** or **Model** tab's toolbar, click the small arrow next to the **Part** inserter tool to reveal the dropdown.

   [Upstream media: A close-up view of the part picker.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/building-lesson/part-picker.png)

1. From the dropdown menu, select the part shape you want for your first platform. The part displays at the exact center of your camera view.

   [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/building-lesson/insert-2.png)

1. Using this process, insert additional shape types until you have as many platforms as you want for your obby.

   [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/building-lesson/insert-3.png)

## Customize course

Now that you have platforms for your obby, it's time to customize their position, size, and rotation to create a jumping puzzle for the start of your obby. To do this, you will use three different object tools:

- **Move** — Changes your object's **position**.
- **Scale** — Changes your object's **size**.
- **Rotate** — Changes your object's **orientation**.

Each of these tools includes visual handles you can use to move, scale, or rotate your object using Studio's coordinate system for the 3D space. When you click and drag one of the handles, the object moves, scales, or rotates, respectively.

<GridContainer numColumns="3">
  

    [Upstream media: Move draggers shown on part in 3D viewport.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Move-SM.png)
    
Move tool handles

  

  

    [Upstream media: Scale draggers shown on part in 3D viewport.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Scale-SM.png)
    
Scale tool handles

  

  

    [Upstream media: Rotate draggers shown on part in 3D viewport.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Rotate-SM.png)
    
Rotate tool handles

  

</GridContainer>

To customize your course for your obby's starting jumping puzzle:

1. Change the **position** of your first platform.
   1. In the viewport, click on the part shape that you want for your first platform.

   1. In the toolbar, select the **Move** tool. A set of handles display around the part.

      [Upstream media: Move tool highlighted.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/general/Move-Tool.png)

   1. Click and drag one of the handles until your part is at a good jump distance away from where players join the game.

      [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/building-lesson/customize-1.png)

      

      Keep in mind that the jump distance between platforms is important. If you make it too difficult from the start, players may quit instead of continuing to play.
      


1. Change the **size** of your first platform.

   1. In the toolbar, select the **Scale** tool. A set of handles display around the part.

      [Upstream media: Scale tool highlighted.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/general/Scale-Tool.png)

   1. Click and drag one of the handles until your part is a different size.

      [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/building-lesson/customize-2.png)

1. Change the **orientation** of your first platform.
   1. In the toolbar, select the **Rotate** tool. A set of handles display around the part.

      [Upstream media: Rotate tool highlighted.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/general/Rotate-Tool.png)

   1. Click and drag one of the handles until your part has a different rotation.

      [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/building-lesson/customize-3.png)

1. Using the following camera controls, check your part's position and orientation from multiple angles to make sure that players would be able to jump to the first platform.

     <table>
     <thead>
       <tr>
         <th>**Action**</th>
         <th>**Control**</th>
       </tr>
     </thead>
     <tbody>
       <tr>
         <td>**Move**</td>
         <td><kbd>W</kbd> <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd></td>
       </tr>
       <tr>
         <td>**Rotate**</td>
         <td>Hold the right mouse button to rotate around the selected object.</td>
       </tr>
       <tr>
         <td>**Zoom**</td>
         <td>Use your mouse's scroll wheel.</td>
       </tr>
       <tr>
         <td>**Focus**</td>
         <td>Press <kbd>F</kbd> to focus on a the selected object.</td>
       </tr>
     </tbody>
     </table>

   

   If the camera doesn't move, click anywhere in the viewport, then try again.
   


   [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/building-lesson/customize-4.png)

1. Repeat this process for the rest of your platforms.

   [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/building-lesson/customize-5.png)

## Anchor platforms

If you were to playtest your game now, all of your new platforms would immediately fall and disappear. This is because the Roblox engine simulates gravity as soon as the game runs, allowing the physical force to push objects down.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/building-lesson/anchor-demo.mp4)


To make sure your platforms stay at their set position and orientation when the game runs, you must anchor them within the 3D space using the **Anchor** tool. In addition to preventing gravity from pushing the platforms down, anchoring your platforms ensures they will stay in place when players and other objects bump into them.

To anchor your platforms:

1. While holding the <kbd>Shift</kbd> key, select all of your new parts.
1. In the **Home** or **Model** tab, toggle on **Anchor**.

   [Upstream media: Anchor tool highlighted.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/general/Anchor-Tool.png)

Now that you have all of the platforms in place for your obby's jumping puzzle, it's time to add code with AI Assistant to modify part behavior.

Related: [Subject index](../../../../Indexes/tutorials.md) · [Reference home](../../../../INDEX.md)
