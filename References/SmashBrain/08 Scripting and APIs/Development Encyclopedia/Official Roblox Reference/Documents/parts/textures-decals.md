---
title: Textures and decals — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: parts/textures-decals.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/parts/textures-decals.md
license: CC-BY-4.0 prose; MIT code samples
---

# Textures and decals

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/parts/textures-decals.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

A [Texture](../reference/engine/classes/Texture.md) is an image you can place on any face of a [part](index.md) or [union](solid-modeling.md) that **repeats** both horizontally and vertically on the size of the surface. In contrast, a [Decal](../reference/engine/classes/Decal.md) is an image that **stretches** to fit the area of a part or union's surface. After you
add a [Texture](../reference/engine/classes/Texture.md) or [Decal](../reference/engine/classes/Decal.md) object to a part or union, you can:

- Change the texture or decal [Color3](../reference/engine/classes/Decal.md) property to set a color tint using RGB color codes.

- Change the texture or decal [Transparency](../reference/engine/classes/Decal.md) property to a value between the default of **0** (fully visible) and **1** (invisible).

- For a texture, set its [scale](#scale-textures) and [offset](#offset-textures).





	

    [Upstream media: An example texture image of a light blue hexagon on top of a dark blue background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Decal-Texture-Sample-2.png)
		
Texture image

  





	

		[Upstream media: The same texture repeated eight times on a block part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Texture-On-Surface.jpg)
		
Texture applied to a part (repeating)

	










	

    [Upstream media: An example decal image of a light purple hexagon on top of a dark purple background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Decal-Texture-Sample-1.png)
		
Decal image

  





	

		[Upstream media: The same decal stretched on a block part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Decal-On-Surface.jpg)
		
Decal applied to a part (stretched)

	






## Create textures or decals

To create a texture or decal, you must add either a [Texture](../reference/engine/classes/Texture.md) or [Decal](../reference/engine/classes/Decal.md) object to a part or union. You can [import](../projects/assets/manager.md#asset-import) images for textures and decals to Studio for use between games, and [distribute](../production/creator-store.md) them to the [Creator Store](../production/creator-store.md). Once you import the image, Studio assigns it a unique asset ID.



Every texture or decal image that you create and import to Roblox must adhere to the <a href='https://en.help.roblox.com/hc/articles/203313410'>Community Rules</a> and <a href='https://en.help.roblox.com/hc/articles/115004647846'>Terms of Use</a>.



To add a texture or decal to a [part](index.md) or [union](solid-modeling.md):

1. In the [Explorer](../studio/explorer.md) window, add a [Texture](../reference/engine/classes/Texture.md) or [Decal](../reference/engine/classes/Decal.md) to the part or union. An empty texture or decal object displays on the part or union with orange outlining.

2. In the [Properties](../studio/properties.md) window, navigate to the [Face](../reference/engine/classes/FaceInstance.md) property and choose a face ([Top](../reference/engine/enums/NormalId.md), [Bottom](../reference/engine/enums/NormalId.md), [Front](../reference/engine/enums/NormalId.md), [Back](../reference/engine/enums/NormalId.md), [Left](../reference/engine/enums/NormalId.md), or [Right](https://create.roblox.com/docs/reference/engine/enums/NormalId.md%29).

   - <Chip label="OPTIONAL" size="small" variant="outlined" /> To assist in choosing the correct face, right-click the part/union and select **Show Orientation Indicator**. This displays a circle **🅕**, a blue line attached to the object's front face, and a green arrow that points in the direction of the object's top face.

     [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Orientation-Indicator.jpg)

3. Select the [ColorMapContent](../reference/engine/classes/Decal.md) property and apply an image through any of the following methods:

   - Select any texture or decal you've uploaded previously.
   - Enter an [asset ID](../projects/assets/index.md) into the field.

4. <Chip label="OPTIONAL" size="small" variant="outlined" /> Set a color tint by clicking the small box to the left of the [Color3](../reference/engine/classes/Decal.md) property or by entering a RGB color code.

   

   

     [Upstream media: A close of view of the Color3 property with the small color box highlighted.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Appearance-Color3-Picker.png)
   

   

	   [Upstream media: A close of view of the Color3 property with the RGB code highlighted.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Appearance-Color3-RGB-Entry.png)
   

   


   <GridContainer numColumns="2">
     

       [Upstream media: A block part with a repeating blue hexagon texture on its top face.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Texture-On-Surface.jpg)
       
[Color3](../reference/engine/classes/Decal.md): [255, 255, 255]

     

     

       [Upstream media: The same block part with a repeating hexagon texture on its top face, but the hexagons are pink against on dark purple background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Texture-Color3-255-0-100.jpg)
       
[Color3](../reference/engine/classes/Decal.md): [255, 0, 100]

     

   </GridContainer>

5. <Chip label="OPTIONAL" size="small" variant="outlined" /> Set the [Transparency](../reference/engine/classes/Decal.md) property to any value between the default of `0` (fully visible) and `1` (invisible).

   <GridContainer numColumns="2">
     

       [Upstream media: A block part with a repeating blue hexagon texture on its top face.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Texture-On-Surface.jpg)
       
[Transparency](../reference/engine/classes/Decal.md): 0

     

     

       [Upstream media: The same block part with a repeating hexagon texture on its top face, but the hexagons are semi-transparent.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Texture-Transparency-0.4.jpg)
       
[Transparency](../reference/engine/classes/Decal.md): 0.6

     

   </GridContainer>

## Customize textures

Unlike decals, **textures** provide further functionality to scale, offset, and animate the source image.

### Scale textures

The size of the part doesn't affect the texture. Instead, scaling a part only increases or decreases the number of times the texture repeats.

The [StudsPerTileU](../reference/engine/classes/Texture.md) and [StudsPerTileV](../reference/engine/classes/Texture.md) properties determine the size of each "tile" in studs. [StudsPerTileU](../reference/engine/classes/Texture.md) determines the texture's horizontal size while [StudsPerTileV](../reference/engine/classes/Texture.md) determines the texture's vertical size.





### StudsPerTileU & StudsPerTileV = 2


[Upstream media: Texture on a surface of 8x6 studs with size of each tile in 2x2.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Texture-Sample-Scale-1.png)




### StudsPerTileU & StudsPerTileV = 4


[Upstream media: Texture on a surface of 8x6 studs with size of each tile in 4x4.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Texture-Sample-Scale-2.png)





### Offset textures

If you want more control over a texture's position, offset the texture by adjusting the [OffsetStudsU](../reference/engine/classes/Texture.md) (horizontal) and [OffsetStudsV](../reference/engine/classes/Texture.md) (vertical) properties. This is also helpful for [animation](#animate-textures).





### OffsetStudsU & OffsetStudsV = 0


[Upstream media: 2x2 texture on a surface of 8x6 studs with no offset.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Texture-Sample-Offset-1.png)




### OffsetStudsU & OffsetStudsV = 0.5


[Upstream media: 2x2 texture on a surface of 8x6 studs with offset of 0.5x0.5 studs.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Texture-Sample-Offset-2.png)





### Animate textures

Using [TweenService](../reference/engine/classes/TweenService.md), you can tween texture properties like [OffsetStudsU](../reference/engine/classes/Texture.md) and [StudsPerTileV](../reference/engine/classes/Texture.md) to achieve animated surfaces. For example, if you apply two fog textures to one container and animate them with the following script, you can achieve the appearance of a layered moving fog.



  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Animated-Textures.mp4)

  
Two animated textures near the floor to simulate a moving fog effect




```lua
local TweenService = game:GetService("TweenService")

local texture1 = script.Parent.Texture1
local texture2 = script.Parent.Texture2

local tweenInfo1 = TweenInfo.new(8, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut, -1)
local tween1 = TweenService:Create(texture1, tweenInfo1, {OffsetStudsV=50})
local tweenInfo2 = TweenInfo.new(7, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut, -1, true)
local tween2 = TweenService:Create(texture2, tweenInfo2, {OffsetStudsU=50, StudsPerTileU=55, StudsPerTileV=45})

tween1:Play()
tween2:Play()
```

## Texture streaming

**Texture streaming** dynamically loads textures based on distance and camera view, which lets you use textures more freely without worrying about scaling across devices. The engine loads baseline-quality textures first, in order of importance, and then progressively raises the quality of each texture up to the memory available on the device. Texture streaming is enabled automatically, so you don't have to take any action to benefit from it.



  [Upstream media: A visualization showing a game with and without texture streaming.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/texture-streaming.webp)
  
The same scene with and without texture streaming




### Benefits

- **Faster perceived load times and smaller downloads**: Textures appear almost immediately at a baseline quality, and the engine downloads only the detail it needs, compressing it both in transit and on the local disk cache.
- **Higher quality where it matters**: The engine continuously estimates how important each object is, such as by how much screen space it occupies, and uses the memory budget on those textures so that the most prominent objects get the highest detail.
- **Fewer out-of-memory crashes**: Because the engine stays within a memory budget and can lower texture quality when memory runs low, players are much less likely to crash from texture memory spikes.

Texture streaming works with [MeshPart](../reference/engine/classes/MeshPart.md) (skinned and unskinned), [SurfaceAppearance](../reference/engine/classes/SurfaceAppearance.md), [Texture](../reference/engine/classes/Texture.md), [Decal](../reference/engine/classes/Decal.md), [MaterialVariant](../reference/engine/classes/MaterialVariant.md), [Beam](../reference/engine/classes/Beam.md), [ParticleEmitter](../reference/engine/classes/ParticleEmitter.md), and the base materials applied to [PartOperation](../reference/engine/classes/PartOperation.md) and [BasePart](../reference/engine/classes/BasePart.md) instances.

### Best practices

- Favor unique, individual textures over texture atlases unless the atlas is applied to batchable parts; requesting a high resolution for one texture in an atlas streams in the entire atlas at that resolution.
- Use near-uniform texel density in your UV-mapped meshes so that the engine can select the best resolution for each texture.
- Continue to manage texture memory carefully for instance types that texture streaming doesn't support yet.

Related: [Subject index](../../Indexes/parts.md) · [Reference home](../../INDEX.md)
