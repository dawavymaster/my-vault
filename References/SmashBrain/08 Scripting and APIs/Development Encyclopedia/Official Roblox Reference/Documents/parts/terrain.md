---
title: Environmental terrain — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: parts/terrain.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/parts/terrain.md
license: CC-BY-4.0 prose; MIT code samples
---

# Environmental terrain

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/parts/terrain.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import BetaAlert from '../includes/beta-features/beta-alert.md'

Studio's [Terrain Editor](../studio/terrain-editor.md) lets you generate and sculpt detailed and realistic terrain environments such as mountains, bodies of water, grass-covered hills, or a flat desert. Terrain is made up of grids of **voxels** which are 4&times;4&times;4 stud regions in the 3D world with a set material.

[Upstream media: Terrain Editor indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Terrain-Editor.png)

[Upstream media: Desert terrain with mountains in the distance](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Showcase.jpg)

Using the editor tools, you can easily [generate](#generate-terrain) and edit terrain either at a [voxel](#detailed-editing) or [region](#large-scale-editing) level with the option of importing a [heightmap](#heightmaps-and-colormaps) and [colormap](#heightmaps-and-colormaps). For more precise, dynamic, or procedural terrain editing, you can also [script](#scripting) terrain creation.

## Terrain materials

The following default materials are available for terrain, and you can also apply [custom materials](materials.md#custom-materials). Materials affect both the shape and appearance of terrain in the world; for example, [animated grass](#grass-animation) renders only on the [Grass](../reference/engine/enums/Material.md) material and the [Water](../reference/engine/enums/Material.md) material [ripples and shimmers](#water-appearance) with a subtle motion.

<GridContainer numColumns="4">
  

    [Upstream media: Appearance of Asphalt material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Asphalt.jpg)
    
Asphalt

  

  

    [Upstream media: Appearance of Basalt material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Basalt.jpg)
    
Basalt

  

  

    [Upstream media: Appearance of Brick material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Brick.jpg)
    
Brick

  

  

    [Upstream media: Appearance of Cobblestone material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Cobblestone.jpg)
    
Cobblestone

  

  

    [Upstream media: Appearance of Concrete material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Concrete.jpg)
    
Concrete

  

  

    [Upstream media: Appearance of Cracked Lava material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Cracked-Lava.jpg)
    
Cracked Lava

  

  

    [Upstream media: Appearance of Glacier material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Glacier.jpg)
    
Glacier

  

  

    [Upstream media: Appearance of Grass material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Grass.jpg)
    
Grass

  

  

    [Upstream media: Appearance of Ground material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Ground.jpg)
    
Ground

  

  

    [Upstream media: Appearance of Ice material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Ice.jpg)
    
Ice

  

  

    [Upstream media: Appearance of Leafy Grass material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Leafy-Grass.jpg)
    
Leafy Grass

  

  

    [Upstream media: Appearance of Limestone material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Limestone.jpg)
    
Limestone

  

  

    [Upstream media: Appearance of Mud material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Mud.jpg)
    
Mud

  

  

    [Upstream media: Appearance of Pavement material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Pavement.jpg)
    
Pavement

  

  

    [Upstream media: Appearance of Rock material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Rock.jpg)
    
Rock

  

  

    [Upstream media: Appearance of Salt material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Salt.jpg)
    
Salt

  

  

    [Upstream media: Appearance of Sand material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Sand.jpg)
    
Sand

  

  

    [Upstream media: Appearance of Sandstone material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Sandstone.jpg)
    
Sandstone

  

  

    [Upstream media: Appearance of Slate material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Slate.jpg)
    
Slate

  

  

    [Upstream media: Appearance of Snow material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Snow.jpg)
    
Snow

  

  

    [Upstream media: Appearance of Water material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Water.jpg)
    
Water

  

  

    [Upstream media: Appearance of Wood Planks material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Wood-Planks.jpg)
    
Wood Planks

  

	

    [Upstream media: Air material icon (no visual appearance)](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Material-Air.png)
    
Air

  

</GridContainer>

### Water appearance

By default, terrain water ripples, oscillates, and shimmers with a subtle motion.

[Upstream media: Terrain water rippling, oscillating, and shimmering with a subtle motion](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Water-Appearance.mp4)


To customize the color and motion of water:

1. In the **Explorer** window, navigate to the [Workspace](../reference/engine/classes/Workspace.md), then select the [Terrain](../reference/engine/classes/Terrain.md) object.

   [Upstream media: Terrain object shown in Explorer window of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Workspace-Terrain.png)

1. In the **Properties** window, customize the appearance of water through the following properties:

   <table>
   <thead>
     <tr>
       <th>Property</th>
       <th>Description</th>
     </tr>
   </thead>
   <tbody>
     <tr>
       <td>[WaterColor](../reference/engine/classes/Terrain.md)</td>
       <td>Adjusts the overall hue of all terrain water in the game.</td>
     </tr>
     <tr>
       <td>[WaterReflectance](../reference/engine/classes/Terrain.md)</td>
       <td>Adjusts how much water surfaces reflect the sky and surrounding objects from a value of 1 (high) to 0 (none).</td>
     </tr>
     <tr>
       <td>[WaterTransparency](../reference/engine/classes/Terrain.md)</td>
       <td>Adjusts how transparent water is from a value of 1 (clear) to 0 (opaque).</td>
     </tr>
     <tr>
       <td>[WaterWaveSize](../reference/engine/classes/Terrain.md)</td>
       <td>Adjusts the size of waves from a value of 1 (large) to 0 (none).</td>
     </tr>
     <tr>
       <td>[WaterWaveSpeed](../reference/engine/classes/Terrain.md)</td>
       <td>Adjusts the speed of waves from a value of 100 (turbulent) to 0 (still).</td>
     </tr>
   </tbody>
   </table>



Some water properties are only visible while playtesting. To preview all properties while editing, open [Studio Settings](../studio/setup.md#customization), search for **Editor&nbsp;Quality&nbsp;Level**, and set it to the highest level.



### Grass animation

While most materials are static, you can add animated blades of grass to the [Grass](../reference/engine/enums/Material.md) terrain material. By default, grass sways gently in a simulated wind, and you can adjust the direction/strength of its animation through [global wind](../environment/global-wind.md).

[Upstream media: Video of wind blowing clouds and grass across rolling hills in the 3D world](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/aero-fluid-dynamics/Global-Wind-Showcase.mp4)




Note that the speed of animated grass — but not its vector direction&nbsp;— will be reduced if the player has toggled on the **Reduce&nbsp;Motion** [accessibility](../production/publishing/accessibility.md#reduced-motion) setting from the Roblox or in-game **Settings** menu.



To add animated grass to the [Grass](../reference/engine/enums/Material.md) material:

1. In the **Explorer** window, navigate to the [Workspace](../reference/engine/classes/Workspace.md), then select the [Terrain](../reference/engine/classes/Terrain.md) object.

   [Upstream media: Terrain object shown in Explorer window of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Workspace-Terrain.png)

2. In the **Properties** window, toggle on the [Decoration](../reference/engine/classes/Terrain.md) property.

   [Upstream media: Decoration property of Terrain object in Properties window of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Terrain-Decoration.png)

3. Adjust the grass length by entering a value between `0.1` and `1` for the [GrassLength](../reference/engine/classes/Terrain.md) property.

   [Upstream media: GrassLength property of Terrain object in Properties window of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Terrain-GrassLength.png)

    [Upstream media: GrassLength comparison depicted on rolling grassland hills.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Terrain-GrassLength.jpg)

4. Adjust the direction and strength of its animation through [global wind](../environment/global-wind.md).

### Custom terrain colors

Each terrain material is assigned a default color, but you can customize any material's color to better fit your game.



  

### Default


    [Upstream media: Default terrain colors used in desert landscape](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Showcase.jpg)
  

	

### Fantasy


    [Upstream media: Custom terrain colors applied for fantasy landscape](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Custom-Colors-Fantasy.jpg)
  

	

### Tundra


    [Upstream media: Custom terrain colors applied for tundra landscape](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Custom-Colors-Tundra.jpg)
  




To customize any material color other than water:

1. In the **Explorer** window, navigate to the [Workspace](../reference/engine/classes/Workspace.md), then select the [Terrain](../reference/engine/classes/Terrain.md) object.

   [Upstream media: Terrain object shown in Explorer window of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Workspace-Terrain.png)

2. In the **Properties** window, expand [MaterialColors](../reference/engine/classes/Terrain.md). All materials display with their RGB code.

   [Upstream media: MaterialColors property shown in Properties window of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Terrain-MaterialColors-Expand.png)

3. For any material, either input a new RGB code or click the color box to open the [colors popup](index.md#color).

## Generate terrain

Using the following tools and methods, you can generate large
areas of terrain procedurally through tooling or scripting, or automatically based on a heightmap and colormap.

### Generate tool

The **Generate** tool allows you to procedurally generate terrain in seconds. This is useful if you want to create a large map and fine-tune [terrain details](#detailed-editing).

1. In the editor window, navigate to the **Create** tab and select the **Generate** tool.

   [Upstream media: Generate tool indicated in Create tab of Terrain Editor](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Create-Tab-Generate.png)

2. In the 3D viewport, move/resize the **selection region** in which to generate terrain. Alternatively, expand the tool's **Selection&nbsp;Settings** and enter values into the **X**/**Y**/**Z** inputs to set a specific size and position.

3. In the tool's **Biome Settings** section, choose the following biomes to include in the new terrain:

   

   

   <ul>
   <li>Arctic</li>
   <li>Dunes</li>
   <li>Canyons</li>
   </ul>
   

   

   <ul>
   <li>Lavascape</li>
   <li>Water</li>
   <li>Mountains</li>
   </ul>
   

   

   <ul>
   <li>Hills</li>
   <li>Plains</li>
   <li>Marsh</li>
   </ul>
   

   


4. Click the **Generate** button.

   [Upstream media: Video of terrain generating procedurally via the Generate tool](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Generate-Tool.mp4)


### Heightmaps and colormaps

A **heightmap** is a 2D representation of a 3D terrain map, as viewed directly from above. Brighter areas of a heightmap result in higher terrain, like mountains, while darker areas result in lower regions, like valleys.

An optional **colormap**, along with a heightmap, converts colors to terrain materials using a **color key**.

<GridContainer numColumns="3">
  

    [Upstream media: Example heightmap image](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Terrain-Heightmap.png)
    
Heightmap

  

	

    [Upstream media: Example colormap image](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Terrain-Colormap.png)
    
Colormap

  

  

    [Upstream media: Terrain generated from the example heightmap and colormap](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Terrain-Colormap-Result.jpg)
    
Generated terrain

  

</GridContainer>

1 pixel in a heightmap represents 4 studs in Studio, and Studio supports a maximum of 4096&times;4096 pixels in either `.jpg` or `.png` format.

To import a heightmap and optional colormap:

1. In the editor window, navigate to the **Create** tab and select the **Import** tool.

   [Upstream media: Import tool indicated in Create tab of Terrain Editor](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Create-Tab-Import.png)

2. In the tool's **Map Settings** section, click the import button and choose the image you want to import as a heightmap.
3. In the tool's **Material Settings** section, select a terrain material or, alternatively, upload a colormap.

   

   

### Material


   To apply one consistent material across all of the generated terrain, select the **Material** tab and pick a terrain material.
   

   

### Colormap


    To apply a colormap, click the **Colormap** tab, click its import button, and choose the file to import. Colors on the image should match the following RGB/hex values and use hard edges, since anti‑aliasing or edge smoothing may create pixel colors outside the expected value ranges.

   The following table describes color mapping to a corresponding material. If your colormap contains a color that's not in the table, Studio chooses the closest matching material; for this reason, it is best to download the <a href="../assets/modeling/terrain/RobloxColorMapIndex.png" target="_blank" rel="noopener">`RobloxColorMapIndex`</a> file and directly sample its colors, or type the exact RGB/hex values into the color picker of your image editing application.

   <table size="small">
   <thead>
     <tr>
       <th>Material</th>
       <th>RGB Value</th>
       <th>Hex Value</th>
       <th>Color</th>
     </tr>
   </thead>
   <tbody>
     <tr>
       <td>[Air](../reference/engine/enums/Material.md)</td>
       <td>`[255, 255, 255]`</td>
       <td>`FFFFFF`</td>
       <td><ColorSwatch value="rgb(255,255,255)" /></td>
     </tr>
     <tr>
       <td>[Asphalt](../reference/engine/enums/Material.md)</td>
       <td>`[115, 123, 107]`</td>
       <td>`737B6B`</td>
       <td><ColorSwatch value="rgb(115,123,107)" /></td>
     </tr>
     <tr>
       <td>[Basalt](../reference/engine/enums/Material.md)</td>
       <td>`[30, 30, 37]`</td>
       <td>`1E1E25`</td>
       <td><ColorSwatch value="rgb(30,30,37)" /></td>
     </tr>
     <tr>
       <td>[Brick](../reference/engine/enums/Material.md)</td>
       <td>`[138, 86, 62]`</td>
       <td>`8A563E`</td>
       <td><ColorSwatch value="rgb(138,86,62)" /></td>
     </tr>
     <tr>
       <td>[Cobblestone](../reference/engine/enums/Material.md)</td>
       <td>`[132, 123, 90]`</td>
       <td>`847B5A`</td>
       <td><ColorSwatch value="rgb(132,123,90)" /></td>
     </tr>
     <tr>
       <td>[Concrete](../reference/engine/enums/Material.md)</td>
       <td>`[127, 102, 63]`</td>
       <td>`7F663F`</td>
       <td><ColorSwatch value="rgb(127,102,63)" /></td>
     </tr>
     <tr>
       <td>[CrackedLava](../reference/engine/enums/Material.md)</td>
       <td>`[232, 156, 74]`</td>
       <td>`E89C4A`</td>
       <td><ColorSwatch value="rgb(232,156,74)" /></td>
     </tr>
     <tr>
       <td>[Glacier](../reference/engine/enums/Material.md)</td>
       <td>`[101, 176, 234]`</td>
       <td>`65B0EA`</td>
       <td><ColorSwatch value="rgb(101,176,234)" /></td>
     </tr>
     <tr>
       <td>[Grass](../reference/engine/enums/Material.md)</td>
       <td>`[106, 127, 63]`</td>
       <td>`6A7F3F`</td>
       <td><ColorSwatch value="rgb(106,127,63)" /></td>
     </tr>
     <tr>
       <td>[Ground](../reference/engine/enums/Material.md)</td>
       <td>`[102, 92, 59]`</td>
       <td>`665C3B`</td>
       <td><ColorSwatch value="rgb(102,92,59)" /></td>
     </tr>
     <tr>
       <td>[Ice](../reference/engine/enums/Material.md)</td>
       <td>`[129, 194, 224]`</td>
       <td>`81C2E0`</td>
       <td><ColorSwatch value="rgb(129,194,224)" /></td>
     </tr>
     <tr>
       <td>[LeafyGrass](../reference/engine/enums/Material.md)</td>
       <td>`[115, 132, 74]`</td>
       <td>`73844A`</td>
       <td><ColorSwatch value="rgb(115,132,74)" /></td>
     </tr>
     <tr>
       <td>[Limestone](../reference/engine/enums/Material.md)</td>
       <td>`[206, 173, 148]`</td>
       <td>`CEAD94`</td>
       <td><ColorSwatch value="rgb(206,173,148)" /></td>
     </tr>
     <tr>
       <td>[Mud](../reference/engine/enums/Material.md)</td>
       <td>`[58, 46, 36]`</td>
       <td>`3A2E24`</td>
       <td><ColorSwatch value="rgb(58,46,36)" /></td>
     </tr>
     <tr>
       <td>[Pavement](../reference/engine/enums/Material.md)</td>
       <td>`[148, 148, 140]`</td>
       <td>`94948C`</td>
       <td><ColorSwatch value="rgb(148,148,140)" /></td>
     </tr>
     <tr>
       <td>[Rock](../reference/engine/enums/Material.md)</td>
       <td>`[102, 108, 111]`</td>
       <td>`666C6F`</td>
       <td><ColorSwatch value="rgb(102,108,111)" /></td>
     </tr>
     <tr>
       <td>[Salt](../reference/engine/enums/Material.md)</td>
       <td>`[198, 189, 181]`</td>
       <td>`C6BDB5`</td>
       <td><ColorSwatch value="rgb(198,189,181)" /></td>
     </tr>
     <tr>
       <td>[Sand](../reference/engine/enums/Material.md)</td>
       <td>`[143, 126, 95]`</td>
       <td>`8F7E5F`</td>
       <td><ColorSwatch value="rgb(143,126,95)" /></td>
     </tr>
     <tr>
       <td>[Sandstone](../reference/engine/enums/Material.md)</td>
       <td>`[137, 90, 71]`</td>
       <td>`895A47`</td>
       <td><ColorSwatch value="rgb(137,90,71)" /></td>
     </tr>
     <tr>
       <td>[Slate](../reference/engine/enums/Material.md)</td>
       <td>`[63, 127, 107]`</td>
       <td>`3F7F6B`</td>
       <td><ColorSwatch value="rgb(63,127,107)" /></td>
     </tr>
     <tr>
       <td>[Snow](../reference/engine/enums/Material.md)</td>
       <td>`[195, 199, 218]`</td>
       <td>`C3C7DA`</td>
       <td><ColorSwatch value="rgb(195,199,218)" /></td>
     </tr>
     <tr>
       <td>[WoodPlanks](../reference/engine/enums/Material.md)</td>
       <td>`[139, 109, 79]`</td>
       <td>`8B6D4F`</td>
       <td><ColorSwatch value="rgb(139,109,79)" /></td>
     </tr>
     <tr>
       <td>[Water](../reference/engine/enums/Material.md)</td>
       <td>`[12, 84, 92]`</td>
       <td>`0C545C`</td>
       <td><ColorSwatch value="rgb(12,84,92)" /></td>
     </tr>
   </tbody>
   </table>

   

   


4. In the 3D viewport, move/resize the **selection region** in which to generate terrain. Alternatively, enter values into the **Select** tool fields to set a more specific position and size.

   

   	Minimum and maximum terrain heights depend on the darkest and lightest areas of the heightmap image in relation to the **Y** size (height) of the selection region. For instance, if you choose a height of 128, pure black areas are 64 studs below the center position and pure white areas are 64 studs above the center position.
   


5. Click the **Generate** button.

   [Upstream media: Video of terrain generating automatically via the Import tool](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Import-Tool.mp4)


### Scripting

You can script terrain generation using the [Terrain](../reference/engine/classes/Terrain.md) class. For example, to create terrain with grass material that fills a volume, you can use methods such as [FillBall()](../reference/engine/classes/Terrain.md), [FillBlock()](../reference/engine/classes/Terrain.md), [FillCylinder()](../reference/engine/classes/Terrain.md), [FillRegion()](../reference/engine/classes/Terrain.md), or [FillWedge()](../reference/engine/classes/Terrain.md).

```lua title="Fill Block Volume"
local Workspace = game:GetService("Workspace")

Workspace.Terrain:FillBlock(CFrame.new(0, 0, 0), Vector3.new(4, 4, 4), Enum.Material.Grass)
```

## Large-scale editing

The editor's **Edit** tab contains tools for large-scale editing.

### Select regions

The **Select** tool is the universal tool for selecting rectangular regions of terrain.

[Upstream media: Select tool indicated in Edit tab of Terrain Editor](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Edit-Tab-Select.png)

Select a region by clicking and dragging in the 3D viewport, reposition it with the **move** draggers, and edit its size with the **scale** handles. Alternatively, enter values into the tool's **X**/**Y**/**Z** inputs to set a specific position and size.



[Upstream media: Move draggers and scale handles on a selected region](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Select-Region-Labeled.jpg)

Move draggers and scale handles on a selected region




Studio also supports the following keyboard and mouse shortcuts, assuming the Select tool is active and nothing is selected in the **Explorer** window.

<table size="small">
  <thead>
    <tr>
      <th>Windows</th>
			<th>Mac</th>
      <th>Action</th>
    </tr>
	</thead>
	<tbody>
    <tr>
      <td><kbd>Ctrl</kbd><kbd>C</kbd></td>
			<td><kbd>⌘</kbd><kbd>C</kbd></td>
      <td>Copy terrain within the selected region to the clipboard.</td>
    </tr>
    <tr>
      <td><kbd>Ctrl</kbd><kbd>V</kbd></td>
			<td><kbd>⌘</kbd><kbd>V</kbd></td>
      <td>Paste terrain that has been copied to the clipboard and swap to the Transform tool so that the new terrain can be transformed.</td>
    </tr>
		<tr>
      <td><kbd>Ctrl</kbd><kbd>X</kbd></td>
			<td><kbd>⌘</kbd><kbd>X</kbd></td>
      <td>Cut terrain within the selected region to the clipboard.</td>
    </tr>
		<tr>
      <td><kbd>Ctrl</kbd><kbd>D</kbd></td>
			<td><kbd>⌘</kbd><kbd>D</kbd></td>
      <td>Duplicate terrain within the selected region and swap to the Transform tool so that the new terrain can be transformed.</td>
    </tr>
		<tr>
      <td><kbd>Delete</kbd></td>
			<td><kbd>Delete</kbd></td>
      <td>Delete terrain within the selected region.</td>
    </tr>
		<tr>
      <td><kbd>Shift</kbd></td>
			<td><kbd>Shift</kbd></td>
      <td>When held down while dragging any **scale** handle, scales the region proportionally across all other axes.</td>
    </tr>
		<tr>
      <td><kbd>Ctrl</kbd></td>
			<td><kbd>⌘</kbd></td>
      <td>When held down while dragging any **scale** handle, scales the region equally in both the positive and negative direction along that axis.</td>
    </tr>
	</tbody>
</table>

### Transform regions

The **Transform** tool lets you manipulate entire selected regions to a new position, size, or orientation.

To transform a region:

1. Select a region and then activate the **Transform** tool. Note that the tool will be automatically activated if you paste or duplicate terrain.

   [Upstream media: Transform tool indicated in Edit tab of Terrain Editor](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Edit-Tab-Transform.png)

1. In the 3D viewport, transform the region with the **move** draggers, **rotate** rings, and **scale** handles. Alternatively, enter values into the tool's **X**/**Y**/**Z** inputs to set a specific position, size, and rotation.

   [Upstream media: Move draggers, scale handles, and rotate rings on the Y axis of a selected region](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Transform-Region-Labeled.jpg)

   

   Holding <kbd>Shift</kbd> while dragging any **scale** handle scales the region proportionally across all other axes, and holding <kbd>Ctrl</kbd> or <kbd>⌘</kbd> while dragging scales the region equally in both the positive and negative direction along that axis.

    Holding <kbd>Shift</kbd> while dragging any **rotate** ring toggles between rotation snapping or free‑form rotation.
   


   

   By default, this tool uses **Live Edit** mode to constantly update terrain as you transform it. To view only a wireframe preview of the terrain as you transform it, disable live edit mode and then, while transforming, press <kbd>Enter</kbd>/<kbd>Return</kbd> or click the **Apply** button to apply the changes.
   


### Fill and replace regions

The **Fill** tool lets you fill an entire selected region with a specific material, or replace all material within the region with another material.

1. Select a region, then activate the **Fill** tool.

   [Upstream media: Fill tool indicated in Edit tab of Terrain Editor](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Edit-Tab-Fill.png)

1. In the tool's **Material Settings** section:
   - To fill the region with a specific material, select **Fill** and choose the desired material.
   - To replace all terrain of one material with another material, select **Replace**, then choose a **source** material and **target** material.
1. Click the **Apply** button or press <kbd>Enter</kbd>/<kbd>Return</kbd>.

   

   [Upstream media: Region filled with Salt material](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Fill-Region.jpg)
    
Selected region filled with Salt material

   


### Set sea level

The **Sea Level** tool lets you create a consistent water level or remove all water within a region.

1. Activate the **Sea Level** tool.

   [Upstream media: Sea Level tool indicated in Edit tab of Terrain Editor](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Edit-Tab-Sea-Level.png)

1. Select the intended region by clicking and dragging the **move** draggers and **scale** handles in the 3D viewport. Alternatively, enter values into the tool's **X**/**Y**/**Z** inputs to set a specific position and size.

1. Click the **Evaporate** button to remove water inside the selected region, or click the **Create** button to fill the selected region with water.

   [Upstream media: Video of sea level being created and modified using the Sea Level tool](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Sea-Level-Tool.mp4)


## Detailed editing

The **Edit** tab also contains tools for precision editing using a "brush" tool to draw, sculpt, smooth, flatten, or paint terrain.

[Upstream media: Detailed editing tools indicated in Edit tab of Terrain Editor](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Edit-Tab-Detail-Tools.png)

Each tool lets you choose from a **sphere**, **box**, or **cylinder** brush shape and a base size between 1–64 studs.

[Upstream media: Brush shape and size controls in the Terrain Editor](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Brush-Shape-Size.png)

For tools which use the brush, Studio supports the following keyboard and mouse shortcuts.

<table size="small">
  <thead>
    <tr>
      <th>Windows</th>
			<th>Mac</th>
      <th>Action</th>
    </tr>
	</thead>
	<tbody>
		<tr>
      <td><kbd>Ctrl</kbd></td>
			<td><kbd>⌘</kbd></td>
      <td>When held down while using the [Draw](../studio/terrain-editor.md#draw) and [Sculpt](../studio/terrain-editor.md#sculpt) tools, toggles on the alternate brush mode. For example, toggles on "subtract" mode instead of the default "add" mode.</td>
    </tr>
		<tr>
      <td><kbd>Shift</kbd></td>
			<td><kbd>Shift</kbd></td>
      <td>When held down while using the [Draw](../studio/terrain-editor.md#draw) and [Sculpt](../studio/terrain-editor.md#sculpt) tools, temporarily activates the [Smooth](../studio/terrain-editor.md#smooth) tool.</td>
    </tr>
    <tr>
      <td><kbd>B</kbd></td>
			<td><kbd>B</kbd></td>
      <td>When held down while dragging the mouse or using the scroll wheel, adjusts the brush's **base size**.</td>
    </tr>
    <tr>
      <td><kbd>Ctrl</kbd><kbd>B</kbd></td>
			<td><kbd>⌘</kbd><kbd>B</kbd></td>
      <td>When held down while dragging the mouse or using the scroll wheel, adjusts the brush's **height**. Only applies if the brush's shape is set to **box** or **cylinder**.</td>
    </tr>
		<tr>
      <td><kbd>Shift</kbd><kbd>B</kbd></td>
			<td><kbd>Shift</kbd><kbd>B</kbd></td>
      <td>When held down while dragging the mouse or using the scroll wheel, adjusts the brush's **strength**. Only applies when using the [Sculpt](../studio/terrain-editor.md#sculpt), [Smooth](../studio/terrain-editor.md#smooth), or [Flatten](../studio/terrain-editor.md#flatten) tool.</td>
    </tr>
		<tr>
      <td><kbd>Alt</kbd></td>
			<td><kbd>⌥</kbd></td>
      <td>When held down on mouse click, shows the material picker.</td>
    </tr>
	</tbody>
</table>

### Draw

The **Draw** tool **adds** or **subtracts** terrain using the brush. This tool functions in a dual mode where holding down <kbd>Ctrl</kbd> or <kbd>⌘</kbd> toggles on "subtract" mode instead of the default "add" mode. Additionally, holding down <kbd>Shift</kbd> temporarily activates the [Smooth](../studio/terrain-editor.md#smooth) tool.

[Upstream media: Video of terrain being added and subtracted using the Draw tool](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Draw-Tool.mp4)


### Sculpt

The **Sculpt** tool **adds** or **subtracts** terrain using the brush. Unlike the Draw tool, this tool includes a **strength** slider to allow for more gentle manipulation of terrain.

Similar to the Draw tool, the Sculpt tool functions in a dual mode where holding down <kbd>Ctrl</kbd> or <kbd>⌘</kbd> toggles on "subtract" mode instead of the default "add" mode. Additionally, holding down <kbd>Shift</kbd> temporarily activates the Smooth tool.

[Upstream media: Video of terrain being added and subtracted using the Sculpt tool](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Sculpt-Tool.mp4)


### Smooth

The **Smooth** tool smoothes out abrupt edges in terrain using the brush. This tool can be used in standalone mode, or you can toggle it on by holding <kbd>Shift</kbd> while using the Draw or Sculpt tools.

[Upstream media: Video of terrain being smoothed using the Smooth tool](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Smooth-Tool.mp4)


### Flatten

The **Flatten** tool flattens terrain to a consistent level across a visualized plane. By default, the tool lowers terrain above the plane **and** raises terrain below to the plane, but you can opt to selectively lower **or** raise through the tool's **Flatten&nbsp;Mode** option.

[Upstream media: Video of terrain being flattened to a plane using the Flatten tool](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Flatten-Tool.mp4)


### Paint

The **Paint** tool, using the brush, **paints** a terrain material over an existing material or **replaces** one material with another material.

[Upstream media: Video of terrain being painted and replaced using the Paint tool](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Paint-Tool.mp4)

Related: [Subject index](../../Indexes/parts.md) · [Reference home](../../INDEX.md)
