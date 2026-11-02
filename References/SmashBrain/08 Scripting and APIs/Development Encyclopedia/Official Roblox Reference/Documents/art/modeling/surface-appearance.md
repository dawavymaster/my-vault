---
title: PBR textures — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/modeling/surface-appearance.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/surface-appearance.md
license: CC-BY-4.0 prose; MIT code samples
---

# PBR textures

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/surface-appearance.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

import BetaAlert from '../../includes/beta-features/beta-alert.md'

**Physically-Based Rendering** (PBR) textures allow you to represent realistic shading and lighting by using multiple types of texture images, or **maps**, on a single object. Combining multiple texture maps can more accurately simulate color, roughness, and reflectivity in any lighting environment and can enhance the visual elements of your assets and environment.





### Clothing


<GridContainer numColumns="2">
[Upstream media: A humanoid avatar with dreadlocks, a glossy jacket, jeans with decals, and boots.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Layered-Clothing-Example.png)
[Upstream media: A humanoid avatar with a short haircut, leather jacket, capri pants, and orange shoes.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Layered-Clothing-Example-2.jpg)
</GridContainer>




### Environment


	<GridContainer numColumns="2">
		[Upstream media: A realistic leafy bush](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-Example-1.jpg)
		[Upstream media: A realistic mossy rock](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-Example-3.jpg)
	</GridContainer>





Various applications and workflows are available for creating PBR textures. You can use these during the modeling and texturing phases of custom 3D object creation, provided that Roblox Studio [supports](../../avatar/character-bodies/specifications.md#textures) the specific texture maps you're using.



For information on how to properly connect PBR textures to your model in Blender and Maya for import into Studio, see [Blender / Maya texture settings](assign-textures.md).



This guide provides instructions on [setting up](#enable-surface-appearance) your mesh objects to use PBR texture maps, and describes common use-cases and best practices for Roblox's supported PBR [texture maps](#texture-maps). When creating your own surfaces, see [material references](material-reference.md) for common material values, image comparisons and clothing examples.

## Enable surface appearance

You can add PBR textures to any [MeshPart](../../reference/engine/classes/MeshPart.md) by adding a [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) object which overwrites the original assigned texture. In general, you can't modify [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) properties by scripts during a game because the engine requires some pre-processing to display these graphics. Similar to adding a basic texture, each texture image map must point to the appropriate uploaded image asset ID.

To enable surface appearance for a [MeshPart](../../reference/engine/classes/MeshPart.md):

1. In the **Explorer** window, hover over the [MeshPart](../../reference/engine/classes/MeshPart.md) and click the &CirclePlus; button.
2. Insert a [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) from the contextual menu.

   [Upstream media: A SurfaceAppearance object parented within a MeshPart in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/MeshPart-SurfaceAppearance.png)

   When you're ready to add texture maps to the [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) object, you can click each map property in the **Properties** window and enter an asset ID.

## Texture maps

Studio currently supports 5 types of PBR texture maps: [color](#color-albedo), [normal](#normal), [roughness](#roughness), [metalness](#metalness), and [emissive](#emissive-mask). Each of these maps corresponds to an important aspect of the object's surface appearance. Texture maps only change visual appearance and don't affect the geometry of the [MeshPart](../../reference/engine/classes/MeshPart.md) object.



Avoid adjusting material values to look better in one specific lighting situation. You should base your material values on the physical characteristics and test and iterate to achieve a result that remains visually accurate in various lighting environments.



See the following examples for an overview of Roblox's supported texture maps and additional resources:





### Color


The [ColorMap](../../reference/engine/classes/SurfaceAppearance.md) property sets the color data of the surface, including any transparency present in the map. See [color&nbsp;(albedo)](#color-albedo) for additional information.
<GridContainer numColumns="3">
	

    	[Upstream media: A completely filled image, mostly red with various black splotches and white scratches.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-ColorMap.jpg)
    	
Example map

	

	

    	[Upstream media: A blank white sphere with a dark background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-ColorMap-Before.jpg)
    	
Example mesh

	

	

    	[Upstream media: A red sphere with black splotches and white scratches with a dark background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-ColorMap-After.jpg)
    	
Mesh and texture

	

</GridContainer>




### Normal


The [NormalMap](../../reference/engine/classes/SurfaceAppearance.md) texture property defines the topography of the surface allowing you to add visual textures such as bumps, dents, or cracks to your surface. See [normal](#normal) for additional information.
<GridContainer numColumns="3">
	

    	[Upstream media: A completely filled image, mostly cyan with streaks and bumps across the surface giving the impression of a tactile surface.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-NormalMap.jpg)
    	
Example map

	

	

    	[Upstream media: A blank teal sphere with a dark background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-NormalMap-Before.jpg)
    	
Example mesh

	

	

    	[Upstream media: A teal sphere with tactile streaks and bumps across the surface.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-NormalMap-After.jpg)
    	
Mesh and texture

	

  </GridContainer>




### Roughness


The grayscale [RoughnessMap](../../reference/engine/classes/SurfaceAppearance.md) texture property defines the smoothness of the surface, allowing for a glossy or matte visual appearance. See [roughness](#roughness) for additional information.
<GridContainer numColumns="3">
	

    	[Upstream media: A completely filled image of black diamond shapes over a light grey background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-RoughnessMap.png)
    	
Example map

	

	

    	[Upstream media: A blank purple sphere with a dark background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-RoughnessMap-Before.jpg)
    	
Example mesh

	

	

    	[Upstream media: A purple sphere that has glossy diamond shapes over its surface.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-RoughnessMap-After.jpg)
    	
Mesh and texture

	

  </GridContainer>




### Metalness


The grayscale [MetalnessMap](../../reference/engine/classes/SurfaceAppearance.md) texture property defines the metallic visual properties of the surface. See [metalness](#metalness) for additional information.
<GridContainer numColumns="3">
	

    	[Upstream media: A completely filled image with a completely black border and scratch-like streaks revealing a white center.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-MetalnessMap.jpg)
    	
Example map

	

	

    	[Upstream media: A blank light blue sphere with a dark background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-MetalnessMap-Before.jpg)
    	
Example mesh

	

	

    	[Upstream media: A light blue sphere with parts of its surface looking scratched. The scratched areas reveal a metal-ness quality that is more reflective.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-MetalnessMap-After.jpg)
    	
Mesh and texture

	

  </GridContainer>




### Emissive Mask


The grayscale [EmissiveMaskContent](../../reference/engine/classes/SurfaceAppearance.md) content property determines emissivity across the surface, alongside [EmissiveStrength](../../reference/engine/classes/SurfaceAppearance.md) and [EmissiveTint](../../reference/engine/classes/SurfaceAppearance.md). See [emissive](#emissive-mask) for additional information.
<GridContainer numColumns="3">
	

    	[Upstream media: A jack-o-lantern face.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-EmissiveMask.png)
    	
Example mask

	

	

    	[Upstream media: A rough orange sphere with a dark background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-EmissiveMask-Before.jpg)
    	
Example mesh

	

	

    	[Upstream media: A rough orange sphere with a glowing mask of the jack-o-lantern face.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-EmissiveMask-After.jpg)
    	
Mesh and emissive mask

	

  </GridContainer>







For technical details on texture file requirements, see [texture requirements](texture-specifications.md).



### Color (albedo)

The **color**, or **albedo**, map determines the color of your texture and consists of mostly color information with little to no lighting or textural information. For additional customization, you can also add [transparency](#alpha-modes) in your albedo texture by adding opacity to your image map.



While albedo maps and generic [non-PBR texture maps](../../parts/textures-decals.md), commonly known as **diffuse maps**, contain very similar base color data for a surface, diffuse maps often include shading and lighting values to imitate a specific visual element that are more effectively handled by PBR's [normal](#normal), [roughness](#roughness), and [metalness](#metalness) maps. Using a typical diffuse map instead of an albedo map may often look incorrect when the lighting doesn't match with these added baked-in texture elements.



#### Alpha modes

For objects that require partial or complete sections of transparency, such as grass, leaves, lace, or decals like dirt or grunge, you can use various **alpha modes** to apply transparency to your color map. If your color map image format supports alpha channels, you can apply a grayscale alpha map where `0.0` is transparent and `1.0` is opaque. Similarly, when using an image format such as a `.png`, any opacity on the color map applies as transparency on the asset.

You can apply transparency in two different behaviors by setting the following [AlphaMode](../../reference/engine/classes/SurfaceAppearance.md) values:

- [Opaque](#opaque) — Ignores the alpha channel of the [ColorMap](../../reference/engine/classes/SurfaceAppearance.md) and uses the color value directly from the color map.
- [Overlay](#overlay) — Overlays the [ColorMap](../../reference/engine/classes/SurfaceAppearance.md) over the underlying mesh's [MeshPart.Color](../../reference/engine/classes/MeshPart.md). Color maps using overlay mode reveal the base color of the mesh anywhere transparency is present. This is the default setting.
- [Transparency](#alpha-modes) — Removes the visible mesh based on transparency in the `ColorMap`. This renders the mesh see-through and does not reveal the original mesh color whenever transparency is present.
- [Tint mask](#tint-mask) — Blends the tinted [ColorMap](../../reference/engine/classes/SurfaceAppearance.md) over the un-tinted [ColorMap](../../reference/engine/classes/SurfaceAppearance.md).

##### Opaque

<BetaAlert betaName="MaterialVariant Alpha Mode" leadIn="This mode is currently in beta. Enable it through " leadOut="." components={props.components} />

You can use [AlphaMode.Opaque](../../reference/engine/enums/AlphaMode.md) mode to ignore the alpha channel of the [ColorMap](../../reference/engine/classes/SurfaceAppearance.md) altogether. In this case the alpha value is assumed to be 1 (fully opaque).

The following example demonstrates how the [Opaque](../../reference/engine/enums/AlphaMode.md) mode works using a blue object as reference:

<GridContainer numColumns="3">


  [Upstream media: A polkadot texture with transparency. The background is completely transparent.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-Opaque-ColorMap.png)
  
Color/albedo map with transparency





  [Upstream media: A blue sphere on a plane.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-Opaque-Before.jpg)
  
Example mesh object





  [Upstream media: The sphere has the polkadot patterns scattered over its surface. Transparency value is ignored.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-Opaque-After.jpg)
  
[AlphaMode](../../reference/engine/classes/SurfaceAppearance.md) set to [Opaque](../../reference/engine/enums/AlphaMode.md)



</GridContainer>

##### Overlay

You can use [AlphaMode.Overlay](../../reference/engine/enums/AlphaMode.md) to reveal sections of the mesh's original color. Since the transparent areas of the color map expose the underlying color, you can design a unique texture map that partially or fully reveals the mesh's [Color](../../reference/engine/classes/MeshPart.md) property for custom skin tones or other situations with unique colors.

The following example demonstrates how the [Overlay](../../reference/engine/enums/AlphaMode.md) mode works using a light blue sphere reference:

<GridContainer numColumns="3">


  [Upstream media: A completely filled image of a semi-repeating pattern with small light blue squares. The background is checkered to indicate transparency.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-AlphaMode-ColorMap.png)
  
Color/albedo map with transparency





  [Upstream media: A blank cyan sphere over a dark background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-ColorMap-Before.jpg)
  
Example mesh object





  [Upstream media: A white sphere with small blue squares scattered over the surface.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-AlphaMode-Overlay.jpg)
  
[AlphaMode](../../reference/engine/classes/SurfaceAppearance.md) set to [Overlay](../../reference/engine/enums/AlphaMode.md)



</GridContainer>

The following example uses the [Overlay](../../reference/engine/enums/AlphaMode.md) mode for custom characters, revealing the character's original skin-tone:

<GridContainer numColumns="2">


[Upstream media: A completely filled image of a texture map for a 3D humanoid model. Various parts of the image is checkered or partially checkered to indicate varying levels of transparency.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Custom-Skin-Tone-Map.png)

Color map containing transparency in sections to expose the original mesh color





[Upstream media: Four of the same humanoid models with different skin tones: light brown, black, white, dark green.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Custom-Skin-Tone-Example.png)

Several variations of characters with a single color map using [Overlay](../../reference/engine/enums/AlphaMode.md) mode



</GridContainer>

See [custom skin tone](../../avatar/character-bodies/specifications.md#custom-skin-tone) for additional details on optimizing an overlay for skin and similar applications.

##### Transparency

You can use the [AlphaMode.Transparency](../../reference/engine/enums/AlphaMode.md) mode to create complex or extremely fine objects, such as lace or netting, by removing visible parts of the mesh as an alternative to sculpting the mesh geometry. Since this does not affect the geometry of the mesh object, this can allow you to create detailed objects without the performance impact of an intricate mesh model.

The following example demonstrates how a partial and full transparency in this mode visually removes sections of the mesh:





### Sample Meshes


<GridContainer numColumns="3">


[Upstream media: A sphere with a basket-like surface.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Opacity-0.png)

<center>No transparency</center>





[Upstream media: A sphere with regular triangular patterns on its surface partially invisible.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Opacity-Half.png)

<center>Half transparency in sections</center>





[Upstream media: A sphere with regular triangular patterns on its surface completely invisible.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Opacity-1.png)

<center>Full transparency in sections</center>



</GridContainer>




### Image Maps


<GridContainer numColumns="3">


[Upstream media: A completely filled image of a thatched basket-like surface.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/OpacityTexture-0.png)

<center>No transparency</center>





[Upstream media: A completely filled image with a thatched basket-like surface with a regular triangle pattern partially transparent.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/OpacityTexture-Half.png)

<center>Half transparency in sections</center>





[Upstream media: A completely filled image with a thatched basket-like surface with a regular triangle pattern fully transparent.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/OpacityTexture-1.png)

<center>Full transparency in sections</center>



</GridContainer>





There are two outcomes of [Transparency](../../reference/engine/enums/AlphaMode.md) mode, depending on whether the [MeshPart.Transparency](../../reference/engine/classes/MeshPart.md) is set to `0` or **at&nbsp;least** `0.02`, although numerical precision may result in small values such as `0.01` triggering the opaque transparency.

- When alpha is used to cut out the shape of mostly opaque objects with hard edges such as foliage, lace fabric, and netting, set the [MeshPart.Transparency](../../reference/engine/classes/MeshPart.md) to `0`. When parts of the surface are fully opaque, the Roblox engine can render them with proper depth‑based occlusion. Opaque surfaces also generally work better with depth‑based effects like [DepthOfFieldEffect](../../reference/engine/classes/DepthOfFieldEffect.md), glass and water refraction, and water reflection.
- When alpha is used to add detail to semi‑transparent objects or objects with smooth gradients of transparency, set the [MeshPart.Transparency](../../reference/engine/classes/MeshPart.md) to **at&nbsp;least** `0.02`. This improves the quality of blending for objects such as dirty windows and soft‑edged feathers, but it will not work with all effects.

##### Tint mask

You can use the [AlphaMode.TintMask](../../reference/engine/enums/AlphaMode.md) mode to apply [SurfaceAppearance.Color](../../reference/engine/classes/SurfaceAppearance.md) tinting to selective areas of a surface. The tinting is strongest where the alpha channel is fully visible and not applied where the alpha channel is transparent.





### ColorMap RGB




[Upstream media: A warm, light colored brick texture with darker grey textured grout between the bricks.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-AlphaMode-TintMask-Bricks-Albedo.jpg)
<div style={{width: '50%'}}>

Example brick texture, showing the color detail on brick faces as well as in the grout between the bricks.

</div>






### ColorMap Alpha




[Upstream media: A monochrome brick texture showing white in the brick face areas and solid black in between the bricks.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-AlphaMode-TintMask-Bricks-Alpha.jpg)
<div style={{width: '50%'}}>

Example brick texture alpha, with areas of the brick faces opaque (white) and the grout areas in between bricks transparent (black).

</div>






### Example Results




[Upstream media: Four square panels with a brick texture arranged in a vertical stack. They are tinted blue, yellow, purple, and red.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-AlphaMode-TintMask-Bricks.jpg)
<div style={{width: '50%'}}>

Example brick texture with four different tint colors applied. The tint is affecting only the raised brick faces and not the grout between them.

</div>









When creating [SurfaceAppearance.ColorMap](../../reference/engine/classes/SurfaceAppearance.md) textures for use with a tint mask, preserve color in the transparent regions and turn off options such as pre-multiplied alpha that darken the color in transparent areas. The alpha values can also be semi-transparent to apply a partial tint to areas of the texture.



#### Color tinting

You can apply a tint to your color map by modifying the [SurfaceAppearance.Color](../../reference/engine/classes/SurfaceAppearance.md) property. Tinting does not affect performance and you can save on memory by reusing a single color map with different tints. Use color tinting to create additional low-cost variation between your [MeshPart](../../reference/engine/classes/MeshPart.md) PBR textures or to programmatically modify your PBR surface colors in real-time.

<GridContainer numColumns="3">


[Upstream media: A statue with a default yellow tint and reflective jade-like properties.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Tinting-None.png)

Statue mesh from [The Mystery of Duvall Drive](../../resources/the-mystery-of-duvall-drive/index.md) with no tinting.





[Upstream media: A statue with a red tint and continues to have a shiny reflective properties from its other texture maps.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Tinting-Red.png)

Statue mesh with [Color](../../reference/engine/classes/SurfaceAppearance.md) set to red.





[Upstream media: A statue with a green tint and continues to have a shiny reflective properties from its other texture maps.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Tinting-Green.png)

Statue mesh with [Color](../../reference/engine/classes/SurfaceAppearance.md) set to green.



</GridContainer>

[SurfaceAppearance.Color](../../reference/engine/classes/SurfaceAppearance.md) tinting applies as a multiplier, so the final appearance is a function of [Color3](../../reference/engine/datatypes/Color3.md) (texel color) times [SurfaceAppearance.Color](../../reference/engine/classes/SurfaceAppearance.md). This means that authoring your original [SurfaceAppearance.ColorMap](../../reference/engine/classes/SurfaceAppearance.md) in near-white grayscale colors creates the strongest tinting effect when this property is applied.

Tinting only applies to the [SurfaceAppearance.ColorMap](../../reference/engine/classes/SurfaceAppearance.md) and not the [MeshPart.Color](../../reference/engine/classes/MeshPart.md). You can continue to use alpha channels when applying [transparency](#transparency).

When [SurfaceAppearance.AlphaMode](../../reference/engine/classes/SurfaceAppearance.md) is set to [Overlay](../../reference/engine/enums/AlphaMode.md) and an alpha channel is present, the underlying [MeshPart.Color](../../reference/engine/classes/MeshPart.md) is revealed and [SurfaceAppearance.Color](../../reference/engine/classes/SurfaceAppearance.md) tinting only applies to the visible [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) color map.

When [SurfaceAppearance.AlphaMode](../../reference/engine/classes/SurfaceAppearance.md) is set to [TintMask](../../reference/engine/enums/AlphaMode.md) and an alpha channel is present, the alpha channel controls the amount of [SurfaceAppearance.Color](../../reference/engine/classes/SurfaceAppearance.md) tinting. The tinting is strongest where the alpha channel is fully visible and not applied where the alpha channel is transparent.





### Transparency AlphaMode




[Upstream media: A floating square plane with a cyan slate texture, that gradually changes from fully transparent on the left to fully opaque on the right. A thin horizontal bar below the floating plane has a gradient with black on the left and white on the right.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-AlphaMode-Gradient-Transparency.jpg)
<div style={{width: '50%'}}>

[AlphaMode](../../reference/engine/classes/SurfaceAppearance.md) set to [Transparency](../../reference/engine/enums/AlphaMode.md). The greyscale gradient bar at the bottom indicates the alpha value. [MeshPart.Color](../../reference/engine/classes/MeshPart.md) is set to red and [SurfaceAppearance.Color](../../reference/engine/classes/SurfaceAppearance.md) is set to cyan.

</div>






### Overlay AlphaMode




[Upstream media: A floating square plane that gradually turns from a solid red color on the left to a cyan slate texture on the right. A thin horizontal bar below the floating plane has a gradient with black on the left and white on the right.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-AlphaMode-Gradient-Overlay.jpg)
<div style={{width: '50%'}}>

[AlphaMode](../../reference/engine/classes/SurfaceAppearance.md) set to [Overlay](../../reference/engine/enums/AlphaMode.md). The greyscale gradient bar at the bottom indicates the alpha value. [MeshPart.Color](../../reference/engine/classes/MeshPart.md) is set to red and [SurfaceAppearance.Color](../../reference/engine/classes/SurfaceAppearance.md) is set to cyan.

</div>






### TintMask AlphaMode




[Upstream media: A floating square plane that gradually turns from a white slate texture on the left to a cyan slate texture on the right. A thin horizontal bar below the floating plane has a gradient with black on the left and white on the right.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-AlphaMode-Gradient-TintMask.jpg)
<div style={{width: '50%'}}>

[AlphaMode](../../reference/engine/classes/SurfaceAppearance.md) set to [TintMask](../../reference/engine/enums/AlphaMode.md). The greyscale gradient bar at the bottom indicates the alpha value. [MeshPart.Color](../../reference/engine/classes/MeshPart.md) is set to red and [SurfaceAppearance.Color](../../reference/engine/classes/SurfaceAppearance.md) is set to cyan. Tint masking is not affected by [MeshPart.Color](../../reference/engine/classes/MeshPart.md).

</div>







### Normal

The **normal**, or **surface**, map adds texture depth to your surface and behaves similarly to a [height map](../../parts/terrain.md#heightmaps). As a result, the effect may fade or intensify depending on the viewing angle and lighting environment.

In the following figure, you can switch between the mesh reference and the map reference for comparisons of normal map values:





### Sample Meshes


<GridContainer numColumns="3">


[Upstream media: A clay colored smooth sphere.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Normal-0.png)




[Upstream media: A clay colored sphere with a moderately rocky surface.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Normal-Half.png)




[Upstream media: A clay colored sphere with an extremely rocky surface](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Normal-1.png)


</GridContainer>




### Image Maps


<GridContainer numColumns="3">


[Upstream media: A completely filled teal image.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Normal-Map-0.png)




[Upstream media: A completely filled teal image with a moderate amount of surface aberrations in slightly lighter and darker shades](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Normal-Map-Half.png)




[Upstream media: A completely filled teal image with a heavy amount of surface aberrations in slightly lighter and darker shades](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Normal-Map-1.png)


</GridContainer>





The **R**, **G**, and **B** channels of the image correspond respectively to the **X**, **Y**, and **Z** components of the local surface vector. A uniform image of color 
`[127, 127, 255]`
 translates to a completely flat normal map. Roblox only supports **OpenGL format - Tangent Space** normal maps.

Normal maps prominently affect the visual surface of a mesh and can accentuate awkward seams in your texture. Whenever possible, keep your texture seams hidden to avoid visual issues with your mesh.

### Roughness

**Roughness**, or **microsurface**, maps determine how light is spread across your model's surface. When roughness is at 0%, the surface doesn't scatter light at all, resulting in a much sharper and brighter reflection and glossiness on your material. At 100%, light and reflections evenly scatter over the model resulting in a less reflective matte-like surface.

The following figure shows comparisons of various roughness map values:

<GridContainer numColumns="3">


[Upstream media: A blue glossy sphere.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Roughness-0.png)

<center>0%</center>





[Upstream media: A blue semi-glossy sphere.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Roughness-Half.png)

<center>50%</center>





[Upstream media: A blue matte sphere.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Roughness-1.png)

<center>100%</center>



</GridContainer>

Roughness may impact how reflective an object is at different angles, referred to as the **Fresnel** effect. Studio's fresnel processing aims for physical real-world accuracy, although you may get unexpected specular contribution at certain angles even with rough surfaces. In some cases, you can compensate by increasing your roughness map value by around `0.1` more rough to achieve a consistent lighting response with your materials.

Even though Roblox renders this lighting effect accurately, the brightness and reflectivity of a surface may not respond consistently between your texture content creating software, such as Substance Painter, and Studio. See [clothing examples](material-reference.md#clothing-examples) for differences in rendering between applications.



Various combinations of the roughness and metalness can represent almost every possible real-world material surface. See [material references](material-reference.md) for examples and references of how combinations of material values can create various surface appearances.



### Metalness

**Metalness** determines the reflectivity of a surface. In most cases, you should set this value to either 0% (non-metal) or 100% (metal), although you can use partial metalness values when creating surfaces with moderate reflective properties like satin or silk. This practice can subtly fake the reflections in the material to highlight the color from the [color/albedo map](#color-albedo) over colors reflected in the environment.

See the following figure for comparisons of various metalness map values:

<GridContainer numColumns="3">


[Upstream media: A brown sphere with light splotches.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Metalness-0.png)

<center>0%</center>





[Upstream media: A brown sphere with light splotches and some reflectiveness.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Metalness-Half.png)

<center>50%</center>





[Upstream media: A brown sphere with moderate splotches and lots of reflectiveness.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Metalness-1.png)

<center>100%</center>



</GridContainer>

Different PBR renderers use various workflows for processing reflectiveness. Studio only uses the **metalness workflow** which determines whether a material is a **nonmetal** or a **metal**, sometimes referred to as an **insulator** or **conductor**.



Various combinations of the roughness and metalness can represent almost every possible real-world material surface. See [material references](material-reference.md) for examples and references of how combinations of material values can create various surface appearances.



### Emissive mask

A grayscale [EmissiveMaskContent](../../reference/engine/classes/SurfaceAppearance.md) content texture applies an **emissive mask** across the surface. This lets you use a texture to control emissiveness for more artistic control than the all‑or‑nothing [Neon](../../reference/engine/enums/Material.md) material and allows you to create detailed glowing effects like illuminated text, futuristic armor, or bioluminescent creatures.

The associated [EmissiveTint](../../reference/engine/classes/SurfaceAppearance.md) property determines the tinting color for emissive contribution, and [EmissiveStrength](../../reference/engine/classes/SurfaceAppearance.md) determines the strength of emissive contribution.



You can use emissive masks on avatar items published to the Marketplace, not just objects inside experiences. This applies to 3D accessories and layered clothing, and to avatar bodies, where any single emissive body part classifies the whole body as an emissive item. 2D clothing doesn't support emissive qualities. Emissive support doesn't yet extend to makeup, though Face Makeup, Lip Makeup, and Eye Makeup will gain support for emissive qualities in a future update. Creating emissive items through In-Experience Creation (IEC) also isn't supported at launch and is planned as a follow-up release. Items published to the Marketplace must keep [EmissiveStrength](../../reference/engine/classes/SurfaceAppearance.md) between 0 and 40 to pass validation.



<GridContainer numColumns="3">


[Upstream media: An orange sphere with a jack-o-lantern emissive mask at 50% strength.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/EmissiveStrength-Half.png)

<center>[EmissiveStrength](../../reference/engine/classes/SurfaceAppearance.md) at 50%</center>





[Upstream media: An orange sphere with a jack-o-lantern emissive mask at 100% strength.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/EmissiveStrength-Full.png)

<center>[EmissiveStrength](../../reference/engine/classes/SurfaceAppearance.md) at 100%</center>





[Upstream media: An orange sphere with a jack-o-lantern emissive mask tinted to magenta.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/EmissiveTint-Magenta.png)

<center>[EmissiveTint](../../reference/engine/classes/SurfaceAppearance.md) = [255, 0, 255]</center>



</GridContainer>

Related: [Subject index](../../../Indexes/art.md) · [Reference home](../../../INDEX.md)
