---
title: Add particle emitters — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-mansion-of-wonder/particle-emitters.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-mansion-of-wonder/particle-emitters.md
license: CC-BY-4.0 prose; MIT code samples
---

# Add particle emitters

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-mansion-of-wonder/particle-emitters.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

While testing, you may have noticed that the magic blasts are a bit bland. The white sparks you see right now are just a starting point; you'll make them much cooler by customizing a [ParticleEmitter](../../reference/engine/classes/ParticleEmitter.md) object.

Particle emitters make special effects in Roblox Studio. If you've seen effects like smoke, fire, or even magic portals in other Roblox games, you've definitely seen [ParticleEmitters](../../reference/engine/classes/ParticleEmitter.md).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/particle-emitters/particle-example.mp4)


## Find the blast

The template has two customizable particle emitters: one for the **magic blast** that flies through the air and another for the **explosion** when it hits an enemy. Start first with the blast, and in a later tutorial, you'll work on the explosion.

1. Using the camera controls (see below for instructions), move the camera to get a good view of the magic blast, a ball with white sparkles.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/particle-emitters/particle-holder.png)

   Below are **controls** on using the camera in Studio.

   <table>
    <thead>
    <tr>
      <th>Action</th>
      <th>Control</th>
    </tr>
    </thead>
    <tbody>
    <tr>
      <td><b>Move</b></td>
      <td><kbd>W</kbd> <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd> or arrow keys</td>
    </tr>
    <tr>
      <td><b>Rotate</b></td>
      <td>
      **Computer Mouse:** Hold the right mouse button and move the mouse to look around.  
      **Laptop Trackpad:** Hold down two fingers and click with another.
      </td>
    </tr>
    <tr>
      <td><b>Zoom</b></td>
      <td>
      **Computer Mouse:** Use the mouse scroll wheel.  
      **Laptop Trackpad:** Slide two fingers up or down.
      </td>
    </tr>
   </tbody>
   </table>

2. In the top-right box in Roblox Studio, find the **Explorer** window. This has all of the pieces of the project, such as code, decorations, and the blast you'll personalize.

   

   If you don't see it the **Explorer** window, open it from Studio's **Window** menu.
   


3. You'll need to find the magic blast's particles in the **Explorer** window to work with it. In the **Explorer** window's **search bar**, type **BlastParticles**, then select the object found.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/particle-emitters/select-blaster-shot.mp4)


## Change the color

Start personalizing the magical blast by giving it a new color.

1. You can make changes to particle emitters in the **Properties** window. Find it on the bottom right of Studio, under the **Explorer** window.

2. In the **Properties** window, find the **Color** property, then double-click the light grey box to its right. A pop-up **Colors** window displays.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/particle-emitters/select-color.png)

3. In the **Colors** window, select a color and then click the **OK** button. For example, if you set the **Color** property to `202, 210, 20`, you will then have a particle that looks like the example below.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/particle-emitters/show-color-change.png)

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
