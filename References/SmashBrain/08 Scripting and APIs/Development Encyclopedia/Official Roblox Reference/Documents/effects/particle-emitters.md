---
title: Particle emitters — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: effects/particle-emitters.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/effects/particle-emitters.md
license: CC-BY-4.0 prose; MIT code samples
---

# Particle emitters

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/effects/particle-emitters.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

A [ParticleEmitter](../reference/engine/classes/ParticleEmitter.md) is an object that emits customizable 2D images (particles) into the world, useful for simulating special effects like fire, smoke, and sparks.

[Upstream media: Video of particles emitting from a MeshPart in the 3D world](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Showcase.mp4)


## Create particle emitters

You can parent a [ParticleEmitter](../reference/engine/classes/ParticleEmitter.md) to an [Attachment](../reference/engine/classes/Attachment.md) or an object of the [BasePart](../reference/engine/classes/BasePart.md) class. When parented to a [BasePart](../reference/engine/classes/BasePart.md), particles spawn randomly within the part's bounding box or [shape](#shape); when parented to an [Attachment](../reference/engine/classes/Attachment.md), particles spawn from the attachment's position.

Additionally, the [EmissionDirection](../reference/engine/classes/ParticleEmitter.md) property determines the face ([NormalId](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29) of emission when the emitter is parented to a [BasePart](../reference/engine/classes/BasePart.md). When you change this property, you consequently change the particle emission direction as well.



When you rotate an emitter's parent [BasePart](../reference/engine/classes/BasePart.md), the orientation of its
face also changes, altering the direction of particle emission. Alternatively,
if you add an emitter to an [Attachment](../reference/engine/classes/Attachment.md), you can rotate the attachment
itself instead of using [EmissionDirection](../reference/engine/classes/ParticleEmitter.md).



[Upstream media: Video of the particle emission direction changing faces on a parent MeshPart](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Emission-Direction.mp4)


To create a particle emitter on a part or attachment:

1. In the **Explorer** window, hover over the part or attachment and click the &CirclePlus; button. A contextual menu displays.
2. From the menu, insert a **ParticleEmitter**. The particle emitter immediately emits particles within the part's area or from the attachment's position.

   [Upstream media: ParticleEmitter object as child of MeshPart in Explorer hierarchy](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/MeshPart-ParticleEmitter.png)

## Customize particles

By experimenting with the following properties, you can customize a particle's visual appearance to make unique gameplay elements like bursting volcanos, magical dust, and dust motes.



The visual quality of your particles can change depending on the graphic settings on the player's device. To review your particles across quality levels, it's recommended to open [Studio Settings](../studio/setup.md#customization), search for **Editor Quality Level**, and set it to the both the lowest and highest level after you finish customizing your particles.



### Texture

The [Texture](../reference/engine/classes/ParticleEmitter.md)
property renders the image that each particle displays. By default,
particle emitters have particles with a white sparkle texture, but you
can change it to any texture to achieve interesting effects.



  [Upstream media: Three similar particle emitters with different Texture assets](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Texture-Examples.mp4)

  
Three similar particle emitters with different [Texture](../reference/engine/classes/ParticleEmitter.md) assets




If you're creating an image to use as a particle texture, it's best to use `.png` format with a transparent background. If your texture is grayscale with no alpha channel, try setting the particle emitter's [LightEmission](../reference/engine/classes/ParticleEmitter.md) property to **1** to hide the darker regions.



For steps on how to import an image for use as a particle texture,
see [here](../projects/assets/manager.md#asset-import).



To insert an image into a particle emitter:

1. From Studio's **Window** menu or **Home** tab toolbar, open the [Toolbox](../projects/assets/toolbox.md).
2. If you want to insert an image that you have previously imported, click the **Inventory** tab. If you want to insert an image from another creator, click the **Creator Store** tab.

   [Upstream media: Inventory tab indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Inventory-Tab.png)

   [Upstream media: Creator Store tab indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Creator-Store-Tab.png)

3. Right-click on the image you want to insert into a particle emitter and select **Copy&nbsp;Asset&nbsp;ID**.
4. In the **Explorer** window, select a [ParticleEmitter](../reference/engine/classes/ParticleEmitter.md).
5. In the **Properties** window, paste the asset ID into the **Texture** property.

### Color

The [Color](../reference/engine/classes/ParticleEmitter.md) property tints each particle's texture to either a specific hue, or to a gradient [ColorSequence](../reference/engine/datatypes/ColorSequence.md) across its [lifetime](#lifetime).





### Constant Color



1. In the **Explorer** window, select the [ParticleEmitter](../reference/engine/classes/ParticleEmitter.md).
1. In the **Properties** window, select the **Color** property. You can either:

   1. Click on the color square to open the **Colors** pop-up window and select a color.
   2. Input three numbers into the RGB color value field.

   

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Color-Input-Options.png)
   [Upstream media: Similar particle emitters with different colored particles](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Color-Examples.jpg)
   
Similar particle emitters with different colored particles

   






### Color Gradient



1. In the **Explorer** window, select the [ParticleEmitter](../reference/engine/classes/ParticleEmitter.md).
1. In the **Properties** window, click inside the **Color** property field, then click the **&ctdot;** button.

   [Upstream media: Button to open color sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Color-Open-Sequence.png)

   In the color sequence popup, each triangle on the bottom axis is a
   **keypoint** that determines the color value of the property at that point in
   the particle's lifetime.

    [Upstream media: Keypoints labeled in color sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/ColorSequence-White-Keypoints-Labeled.png)

1. Click the keypoint at the start of the color sequence, click the
   small square next to **Color**, and select a color from the popup window.

 [Upstream media: Color sequence popup from red to white](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/ColorSequence-Red-White.png)

1. If you want particles to change their color near the end of their
   lifetime, click the keypoint at the end of the color sequence, click the small square next to **Color**, and select a color from the popup window.

   [Upstream media: Color sequence popup from red to purple](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/ColorSequence-Red-Purple.png)

1. For more customization, you can:

   - Add another keypoint by clicking anywhere on the graph.
   - Make a color change sooner or later within the gradient by dragging an intermediary keypoint to a new position.
   - Delete an intermediary keypoint by selecting it and clicking the **Delete** button.
   - Reset the entire sequence by clicking the **Reset** button.






### Size

The [Size](../reference/engine/classes/ParticleEmitter.md) property sets the size of each particle to a consistent size, or to a [NumberSequence](../reference/engine/datatypes/NumberSequence.md) across its [lifetime](#lifetime).





### Constant Size



1. In the **Explorer** window, select the [ParticleEmitter](../reference/engine/classes/ParticleEmitter.md).
1. In the **Properties** window, select the **Size** property.
1. Input the size that you want each particle to be.





### Number Sequence



1. In the **Explorer** window, select the [ParticleEmitter](../reference/engine/classes/ParticleEmitter.md).
1. In the **Properties** window, click inside the **Size** property field, then click the **&ctdot;** button.

   [Upstream media: Button to open number sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Size-Open-Sequence.png)

   In the number sequence popup, each square at the start and end of the graph is a **keypoint** that determines the size value of the property at that
   point in the particle's lifetime. By default, the graph defaults to a straight line and a particle remains the same size throughout its lifetime.

   [Upstream media: Keypoints labeled in number sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/NumberSequence-0-0-Keypoints-Labeled.png)

1. Perform any of the following actions:

   - To change the size at a point, click on a keypoint and either
     drag it up or down, or enter a value in the **Value** field.
   - To insert a new keypoint, click on any point in the graph.
   - To delete a keypoint, select it and click the **Delete** button.
   - Reset the entire sequence by clicking the **Reset** button.
   - To add a random range for size, click on any keypoint and
     drag the **envelope lines** up or down. At that time, particles
     generate at a random size between the pink envelope.

     

     [Upstream media: Envelope lines indicated in number sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/NumberSequence-Envelope.png)
     [Upstream media: Video of emitter with large size envelope toward end of its lifetime](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Size-Envelope.mp4)

     
Emitter with large size envelope toward end of its lifetime

     









Particle size can impact performance due to fill-rate. The more pixels particles occupy on a player's screen, the more costly it is on the GPU.



### Transparency

The [Transparency](../reference/engine/classes/ParticleEmitter.md) property sets the opacity of each particle as a consistent value, or as a [NumberSequence](../reference/engine/datatypes/NumberSequence.md) opacity across its [lifetime](#lifetime). Opacity can range from **0** (totally opaque) to **1** (fully clear). For details on how to set particles to either a specific opacity or to a number sequence, follow the process in customizing [Size](#size) but use the emitter's **Transparency** property field instead.



The [Transparency](../reference/engine/classes/ParticleEmitter.md) property is one of the most vital properties of a particle emitter. Fading particles near the start and/or end of their lifetime avoids a popping in/out effect and provides a more realistic effect.





  [Upstream media: Video of static transparency vs. fading in/out](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Transparency.mp4)

  
Static transparency vs. fading in/out




### Lifetime

The [Lifetime](../reference/engine/classes/ParticleEmitter.md)
property sets the lifetime of a particle in seconds. You can set this
property either as a consistent value, or provide a **Min** and **Max**
range from which a random lifetime will be chosen for each particle.



Particles have a maximum lifetime of 20 seconds. [Lifetime](../reference/engine/classes/ParticleEmitter.md) values higher than this will be internally capped at 20.



### Speed

The [Speed](../reference/engine/classes/ParticleEmitter.md) property determines a random range of velocities (minimum to maximum) at which new particles will emit, measured in studs per second. Each particle's velocity is chosen upon emission and it applies in the [EmissionDirection](../reference/engine/classes/ParticleEmitter.md). Negative values cause particles to travel in reverse.

Note that changing [Speed](../reference/engine/classes/ParticleEmitter.md) does not affect active particles and they retain whatever speed they already have. However, [Acceleration](../reference/engine/classes/ParticleEmitter.md), [Drag](../reference/engine/classes/ParticleEmitter.md), and [VelocityInheritance](../reference/engine/classes/ParticleEmitter.md) can be used to affect the speed of active particles over their lifetime.

[Upstream media: Video of emission speeds set to 0-1 vs. 2-15](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Speed.mp4)


### Rate

The [Rate](../reference/engine/classes/ParticleEmitter.md) property sets the number of particles that emit per second. A single particle emitter can create up to 400 particles per second (100 per second on mobile). For best performance, keep the particle rate as low as possible and experiment with [size](#size) and [other properties](#other-properties) to achieve the desired visual effect.



Particle count can impact performance due to overdraw, especially when particles are overlapping. The more layers of transparent effects on screen, the more costly it is on the GPU.



### Orientation

The [Orientation](../reference/engine/classes/ParticleEmitter.md) property determines which
orientation mode to use for an emitter's particle geometry.

<table>
<thead>
<tr>
<td>Orientation</td>
<td>Particle behavior</td>
</tr>
</thead>
<tbody>
<tr>
<td>**FacingCamera**</td>
<td>Standard camera-facing billboard quad; default behavior.</td>
</tr>
<tr>
<td>**FacingCameraWorldUp**</td>
<td>Facing the camera, but rotating only on the vertical upward world **Y** axis.</td>
</tr>
<tr>
<td>**VelocityParallel**</td>
<td>Aligned parallel to their direction of movement.</td>
</tr>
<tr>
<td>**VelocityPerpendicular**</td>
<td>Aligned perpendicular to their direction movement.</td>
</tr>
</tbody>
</table>



  [Upstream media: Video of expected outcome of particle emission Orientation property](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Orientation.mp4)

  
Expected outcome of particle orientation




### LightEmission

The [LightEmission](../reference/engine/classes/ParticleEmitter.md) property determines the blending of particle [Texture](../reference/engine/classes/ParticleEmitter.md) colors with the colors behind them. A value of 0 uses normal blending mode while a value of 1 uses additive blending. Higher values can make particles glow even in environments with low lighting.

[Upstream media: Video showing light emission values of 0 vs. 1](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/LightEmission.mp4)


### SpreadAngle

The [SpreadAngle](../reference/engine/classes/ParticleEmitter.md) property has an **X** and a **Y** value which determine the range of angles from which a particle can emit. The range is calculated from both sides around the axes; for example, a value of `(45, 0)` emits particles in a range of 0&deg; to 45&deg; away from the [EmissionDirection](../reference/engine/classes/ParticleEmitter.md) across the **X** axis.

[Upstream media: Video of X axis spread angle 0° vs. 45°](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/SpreadAngle.mp4)


### WindAffectsDrag

If you've enabled [global wind](../environment/global-wind.md) in a game, particles will follow the global wind vector as long as the emitter's [WindAffectsDrag](../reference/engine/classes/ParticleEmitter.md) property is enabled and its [Drag](../reference/engine/classes/ParticleEmitter.md) property is greater than 0.

[Upstream media: Drag and WindAffectsDrag properties shown in Properties window of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/ParticleEmitter-WindAffectsDrag.png)

### Shape

The [Shape](../reference/engine/classes/ParticleEmitter.md) property sets the shape of the particle emitter to either a **Box**, **Sphere**, **Cylinder**, or **Disc**.

<GridContainer numColumns="4">
  

    [Upstream media: Emitter of Box shape](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Shape-Box.jpg)
    
Box

  

  

    [Upstream media: Emitter of Sphere shape](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Shape-Sphere.jpg)
    
Sphere

  

  

    [Upstream media: Emitter of Cylinder shape](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Shape-Cylinder.jpg)
    
Cylinder

  

  

    [Upstream media: Emitter of Disc shape](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Shape-Disc.jpg)
    
Disc

  

</GridContainer>

After you select a shape for your particle emitter, you can experiment
with the [ShapeStyle](#shapestyle), [ShapeInOut](#shapeinout), and
[ShapePartial](#shapepartial) properties to further customize particle
emission.



If you parent a particle emitter to an [Attachment](../reference/engine/classes/Attachment.md), the **Sphere** and **Cylinder** shapes will not display correctly. These shapes should only be used if the emitter is parented to a [BasePart](../reference/engine/classes/BasePart.md).



#### ShapeStyle

The
[ShapeStyle](../reference/engine/classes/ParticleEmitter.md)
property sets the emission type to either:

- **Volume** &mdash; Particles emit anywhere within the shape.
- **Surface** &mdash; Particles only emit from the outside of the shape.

<GridContainer numColumns="3">
  

    [Upstream media: Emitter of Cylinder shape with Volume shape style](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Cylinder-Volume.jpg)
    
Cylinder + Volume

  

  

    [Upstream media: Emitter of Cylinder shape with Surface shape style](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Cylinder-Surface.jpg)
    
Cylinder + Surface

  

</GridContainer>

#### ShapeInOut

The [ShapeInOut](../reference/engine/classes/ParticleEmitter.md) property sets the emission as follows:

- **Inward** &mdash; Particles emit toward the shape.
- **Outward** &mdash; Particles emit away from the shape.
- **InAndOut** &mdash; Particles randomly behave as both **Inward** and **Outward**.

[Upstream media: Particles emitting with different ShapeInOut settings](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/ShapeInOut.mp4)


#### ShapePartial

The [ShapePartial](../reference/engine/classes/ParticleEmitter.md) property is a factor you can use to further modify **Cylinder**, **Disc**, and **Sphere** shapes.





### Cylinder



For cylinders, [ShapePartial](../reference/engine/classes/ParticleEmitter.md) multiplies the radius of the cylinder on the side of its **EmissionDirection**.

<GridContainer numColumns="3">
  

    [Upstream media: Emitter of Cylinder shape with ShapePartial value of 0.5](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Cylinder-ShapePartial-0.5.jpg)
    
ShapePartial = 0.5

  

  

    [Upstream media: Emitter of Cylinder shape with ShapePartial value of 0](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Cylinder-ShapePartial-0.jpg)
    
ShapePartial = 0

  

</GridContainer>





### Disc



For discs, [ShapePartial](../reference/engine/classes/ParticleEmitter.md) inversely multiplies the **inner radius** of the disc.

<GridContainer numColumns="3">
  

    [Upstream media: Emitter of Disc shape with ShapePartial value of 0.5](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Disc-ShapePartial-0.5.jpg)
    
ShapePartial = 0.5

  

  

    [Upstream media: Emitter of Disc shape with ShapePartial value of 0.1](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Disc-ShapePartial-0.1.jpg)
    
ShapePartial = 0.1

  

</GridContainer>





### Sphere



For spheres, [ShapePartial](../reference/engine/classes/ParticleEmitter.md) multiplies the **hemispherical angle**.

<GridContainer numColumns="3">
  

    [Upstream media: Emitter of Sphere shape with ShapePartial value of 1](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Shape-Sphere.jpg)
    
ShapePartial = 1

  

  

    [Upstream media: Emitter of Sphere shape with ShapePartial value of 0.5](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Sphere-ShapePartial-0.5.jpg)
    
ShapePartial = 0.5

  

</GridContainer>






### Squash

The [Squash](../reference/engine/classes/ParticleEmitter.md) property allows for non-uniform scaling of particles, curve-controlled over their lifetime. Values greater than 0 cause particles to both shrink horizontally and grow vertically, while values less than 0 cause particles to both grow horizontally and shrink vertically. For details on how to set the squash amount to either a constant or to a [NumberSequence](../reference/engine/datatypes/NumberSequence.md), follow the process in customizing [Size](#size) but use the emitter's **Squash** property field instead.
[Upstream media: Video of particles being gradually squashed over their lifetime](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Squash.mp4)


Squash is especially useful for rain. Stretching a particle makes its texture much less recognizable, so even the default sparkle texture can pass as a falling raindrop. For details, see [Simulate rain](#simulate-rain).

### Flipbooks

Particle flipbook textures let you animate a particle's texture over its lifetime.

[Upstream media: Flipbook looping over the four particles in its texture](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Flipbook.mp4)


The flipbook texture can have a frame layout of 2×2, 4×4, 8×8, or custom. For example, the following 1024×1024 image has an 8×8 layout, so it's suitable for a 64‑frame animation.

[Upstream media: Sample texture for particle flipbooks](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/8x8-Explosion.png)



When you create a flipbook texture, include spacing between each of the particle frames. In some cases, mip filtering might require even more spacing. The previous image has transparent spacing around each frame for the flipbook texture.





Features with custom textures such as flipbooks cost memory to render. If you use many flipbooks with other features that use high memory, then clients automatically deactivate flipbooks when they are low on memory, which is likely for older mobile phones. To reduce the memory usage of flipbooks, use fewer unique animated particle effects or choose a texture of smaller resolution when possible. Reusing textures costs less memory than using unique textures.



Once you've specified a valid flipbook [texture](#texture) for the emitter's [Texture](../reference/engine/classes/ParticleEmitter.md) property, the [FlipbookLayout](../reference/engine/classes/ParticleEmitter.md) property determines the layout of the texture. It can be any value of the [ParticleFlipbookLayout](../reference/engine/enums/ParticleFlipbookLayout.md) enum:

- [None](../reference/engine/enums/ParticleFlipbookLayout.md) &mdash; Disable flipbook features and use the texture as a single static texture over the particle's lifetime.
- [Grid2x2](../reference/engine/enums/ParticleFlipbookLayout.md) &mdash; 2&times;2 frames for a 4-frame animation.
- [Grid4x4](../reference/engine/enums/ParticleFlipbookLayout.md) &mdash; 4&times;4 frames for a 16-frame animation.
- [Grid8x8](../reference/engine/enums/ParticleFlipbookLayout.md) &mdash; 8&times;8 frames for a 64-frame animation.
- [Custom](../reference/engine/enums/ParticleFlipbookLayout.md) &mdash; A custom grid size defined by [FlipbookSizeX](../reference/engine/classes/ParticleEmitter.md) and [FlipbookSizeY](../reference/engine/classes/ParticleEmitter.md).

To further customize the flipbook behavior, you can adjust the following properties:





### FlipbookFramerate


The [FlipbookFramerate](../reference/engine/classes/ParticleEmitter.md) property determines how fast the flipbook texture animates in frames per second. Like [Lifetime](../reference/engine/classes/ParticleEmitter.md), you can set a minimum and maximum range to randomize the framerate of the flip book, with a maximum of 30 frames per second.




### FlipbookMode


The [FlipbookMode](../reference/engine/classes/ParticleEmitter.md) property determines the type of the flipbook animation. The property can be any value of the [ParticleFlipbookMode](../reference/engine/enums/ParticleFlipbookMode.md) enum:

- **Loop** &mdash; Continuously play through all frames, starting back at the first frame after playing the last.
- **OneShot** &mdash; Play through the animation only once across the particle's lifetime. With this setting, the [FlipbookFramerate](../reference/engine/classes/ParticleEmitter.md) property doesn't apply; instead, the framerate is determined by the particle's [Lifetime](../reference/engine/classes/ParticleEmitter.md) divided evenly by the number of frames in the animation. **OneShot** animations are useful for clear non-repeating animations, such as an explosion that creates a puff of smoke and then fades out.
- **PingPong** &mdash; Play from the first to the last frame, then in reverse from the last to the first, repeating throughout the [Lifetime](../reference/engine/classes/ParticleEmitter.md) of the particle.
- **Random** &mdash; Play the frames in a random order, blending/crossfading from one frame to the next. This can be useful for organic particle textures at low framerates, such as stars slowly twinkling between subtly different shapes.






### FlipbookStartRandom


The [FlipbookStartRandom](../reference/engine/classes/ParticleEmitter.md) property determines whether each particle begins at a random frame of the animation instead of always starting at the first frame. One use case is to enable this property and also set [FlipbookFramerate](../reference/engine/classes/ParticleEmitter.md) to zero, causing each emitted particle to be a static frame chosen randomly from the flipbook texture.





### Other properties

To further customize particles, consider the following emitter properties, and click through to the [ParticleEmitter](../reference/engine/classes/ParticleEmitter.md) reference page for more details.





### Appearance



The following appearance properties are in addition to [color](#color), [light emission](#lightemission), [orientation](#orientation), [size](#size), [texture](#texture), [transparency](#transparency), [squash](#squash), and [flipbooks](#flipbooks).

<table>
<thead>
  <tr>
    <th>Property</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
	<tr>
    <td>[LightInfluence](../reference/engine/classes/ParticleEmitter.md)</td>
    <td>Determines how much environmental light affects the color of individual particles.</td>
  </tr>
	<tr>
    <td>[Brightness](../reference/engine/classes/ParticleEmitter.md)</td>
    <td>Scales the light emitted from the emitter when [LightInfluence](../reference/engine/classes/ParticleEmitter.md) is 0.</td>
  </tr>
  <tr>
    <td>[ZOffset](../reference/engine/classes/ParticleEmitter.md) </td>
    <td>Determines the forward-backward render position of particles, in studs, without changing their size on the screen. This allows for multiple emitters to be layered, or to render particles in front of or behind the parent object.</td>
  </tr>
</tbody>
</table>





### Emission



The following emission properties are in addition to [emission direction](#create-particle-emitters), [lifetime](#lifetime), [speed](#speed), [rate](#rate), [spread angle](#spreadangle), and [shape](#shape).

<table>
<thead>
  <tr>
    <th>Property</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
	<tr>
    <td>[Enabled](../reference/engine/classes/ParticleEmitter.md) </td>
    <td>Determines if particles emit from the emitter. Setting this to `false` stops further particles from spawning, but any existing particles remain active until they expire or the [Clear()](../reference/engine/classes/ParticleEmitter.md) method is called.</td>
  </tr>
  <tr>
    <td>[Rotation](../reference/engine/classes/ParticleEmitter.md)</td>
    <td>Determines the angle of rotation for newly-emitted particles. Single numbers create particles at that angle, while two numbers (minimum, maximum) set a random rotation for each particle.</td>
  </tr>
  <tr>
    <td>[RotSpeed](../reference/engine/classes/ParticleEmitter.md)</td>
    <td>Determines the angular speed in degrees per second for particles. This can be a single number or a number range for a randomized speed. Negative values cause particles to rotate counter-clockwise.</td>
  </tr>
</tbody>
</table>





### Motion



The following motion properties are in addition to [wind influence](#windaffectsdrag).

<table>
<thead>
  <tr>
    <th>Property</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[Acceleration](../reference/engine/classes/ParticleEmitter.md)</td>
    <td>Determines by how much the velocity of particles changes per second. You can use this property to create effects such as particles being affected by gravity.</td>
  </tr>
  <tr>
    <td>[Drag](../reference/engine/classes/ParticleEmitter.md)</td>
    <td>Determines the rate in seconds that particles lose half their speed.</td>
  </tr>
	<tr>
    <td>[LockedToPart](../reference/engine/classes/ParticleEmitter.md)</td>
    <td>Determines if particles will "stick" to the emission source to which the emitter is parented.</td>
  </tr>
  <tr>
    <td>[TimeScale](../reference/engine/classes/ParticleEmitter.md)</td>
    <td>A value between 0 and 1 that controls the speed of the particle effect.</td>
  </tr>
	<tr>
    <td>[VelocityInheritance](../reference/engine/classes/ParticleEmitter.md)</td>
    <td>Determines how much of the parent object's velocity is inherited by particles when they are emitted.</td>
  </tr>
</tbody>
</table>






## Simulate rain

Simulating every raindrop isn't practical, but particle emitters can create a convincing illusion of rain in a 3D world:

1. Insert a [Part](../reference/engine/classes/Part.md) above the area where you want rain to fall. Anchor it, set its **Transparency** to `1`, and disable **CanCollide**.
1. Insert a [ParticleEmitter](../reference/engine/classes/ParticleEmitter.md) into the part and set its [EmissionDirection](../reference/engine/classes/ParticleEmitter.md) to **Bottom**.
1. Set [Squash](#squash) to a positive value, such as `3`, to stretch each particle into a streak. Higher values make particles thinner, so you might need to increase [size](#size) as well.

   

   If you set [Orientation](#orientation) to **VelocityParallel** so that streaks align with their direction of travel, use a negative squash value instead.
   


1. Darken [Color](#color), increase **LightInfluence** so that the rain reacts to the lighting around it, increase [Speed](#speed), and decrease [Lifetime](#lifetime) so that particles disappear near the ground.
1. To angle the rain, set a small **Rotation** or enable [WindAffectsDrag](#windaffectsdrag) so that particles follow [global wind](../environment/global-wind.md). Drag slows the fall in addition to applying the wind, so you might need to increase the downward **Acceleration** to keep the rain falling quickly.

A single emitter can create a limited number of particles per second (see [Rate](#rate)), so heavier rain or a larger area requires many parts with emitters. Arrange them in a grid over the desired area.

To show rain landing, place transparent parts on the ground with emitters whose **EmissionDirection** is **Top**. Splash particles aren't stretched like falling rain, so they usually need a custom [texture](#texture) and a [Transparency](#transparency) sequence that makes each splash appear to dissipate. Splashes only look right on surfaces where you've placed them carefully. If you can't place them by hand, low-lying mist is much more forgiving.

### Manage particle limits

Rain that covers a large area reaches particle limits quickly, and mobile devices have much lower limits than desktops. If particles flicker in the distance, reduce how many are on screen at once:

- Place the emitter parts lower in the air and shorten **Lifetime** to match.
- Decrease **Rate** to turn a downpour into a lighter shower.
- Cover a smaller area with fewer emitter parts.

### Rain examples

- For a hand-built example, see [The Mystery of Duvall Drive](../resources/the-mystery-of-duvall-drive/index.md). It uses emitters for [rain, mist, splashes, and water dripping from awnings](../resources/the-mystery-of-duvall-drive/develop-a-moving-world.md#make-storm-debris).
- For a scripted example, see the [weather-island](https://github.com/Roblox/resources/tree/main/experiences/weather-island) project. It schedules storms, transitions [clouds](../environment/clouds.md) and wind, spawns rain and mist emitters, and performs roof detection.

Related: [Subject index](../../Indexes/effects.md) · [Reference home](../../INDEX.md)
