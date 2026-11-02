---
title: Use particles for actions — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-mansion-of-wonder/using-particles-for-actions.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions.md
license: CC-BY-4.0 prose; MIT code samples
---

# Use particles for actions

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

With arrows finished, first-time players can follow the path to their goal, making their initial introduction clearer and less likely that they get lost and quit. To further enhance the user experience, let players know they've successfully completed their task with an appealing particle effect.

In the example below, a celebratory burst of ticket-shaped particles emits whenever players interact with the booths.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/particle-interaction.mp4)




Giving **multiple forms** of feedback is also another way of improving a player's user experience. A player with the sound down or one who is hearing impaired may rely more on visual cues. Other players may be low vision and paying more attention to sound.



## Create particles

When creating a particle, it needs to be inserted into a part or attachment. In this example, you'll place particles in the TestPlayer object used earlier.

1. In **TestPlayer**, create a **ParticleEmitter** named **Burst**. Default particles will start emitting from the TestPlayer object. You'll customize the emitter to create a burst effect.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/create-particle-emitter.png)

   An example is shown below.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/default-particle-stream.jpg)

   

   Particles must be named exactly since a script will be looking for the name later.
   


2. With **Burst** selected, go to the **Properties** window and find the **Texture** property. Copy and paste one of the texture IDs supplied below, or use your own, into the texture field and press <kbd>Enter</kbd>.
   <GridContainer numColumns="3">
     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/potion.png)
       
6772766862

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/energy.png)
       
6772766551

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/heart.png)
       
5857851618

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/paw.png)
       
6803084085

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/star.png)
       
6772783963

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/leaf.png)
       
6703369286

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/ticket.png)
       
6749057157

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/gem.png)
       
6772766413

     

   </GridContainer>

   If using the ticket texture, it will look like below.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/show-particle-texture.jpg)

    

    Custom textures can be any image that you have. Learn to upload them in the [Asset Manager](../../projects/assets/manager.md) article.
    


3. In the **Explorer** window, select **TestPlayer**, then in the **Properties** window, find and change the **Color** and **Size** properties to something appropriate for your game. For example, the following image includes particles with the following settings:

   - **Color** = `255, 178, 44`
   - **Size** = `0.6`

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/show-texture-color-size.jpg)

## Create a burst effect

Different properties can be changed so that the particles look more like a quick burst rather than a gentle stream. After designing the particle, you'll disable the emitter so that it only plays when activated by a script.

## Make particles spread

The ParticleEmitter sends out particles along two planes controlled by the property, **SpreadAngle**.

1. To make the particles fly out in all directions like the example, set the **SpreadAngle X** and **Y** to **360**.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/spread-angle.mp4)


## Different burst properties

After adding the recommended values under the video, the particles will look like they are quickly bursting from the player like a firework.

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/before-after-particle-settings.mp4)


1. To get a burst motion, set the following properties to these values to make the particles explode and then quickly fade out.
   <table>
   <thead>
   <tr>
   <th>Property</th>
   <th>Value</th>
   <th>Rationale</th>
   </tr>
   </thead>
   <tbody>
   <tr>
   <td>**LightEmission**</td>
   <td>0.4</td>
   <td>Adds a faint glow. Note the maximum is 1.</td>
   </tr>
   <tr>
   <td>**Drag**</td>
   <td>8</td>
   <td>More drag causes the particles to quickly lose speed. </td>
   </tr>
   <tr>
   <td>**Lifetime**</td>
   <td>0.6, 1</td>
   <td>Makes particles exist for between .6 and 1 seconds.</td>
   </tr>
   <tr>
   <td>**Rate**</td>
   <td>50</td>
   <td>How many particles are emitted per second. </td>
   </tr>
   <tr>
   <td>**Speed**</td>
   <td>40</td>
   <td>How fast the particles are going when first emitted. </td>
   </tr>
   </tbody>
   </table>

   

    Try adding some randomized numbers to make particles feel less repetitive. Some properties, such as **Lifetime** and **Rotation** add randomization by allowing for a minimum and a maximum value.
    


2. Lastly, the particle should only play when the script (which you'll see in the next lesson) tells it to. Find the **Enabled** property and toggle it **off**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-particles-for-actions/set-enabled-off.png)

   

   This page only covered a few properties. For more, see the [Particle Emitters](../../effects/particle-emitters.md) reference article.

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
