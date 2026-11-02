---
title: Build one half — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-create-and-destroy/build-one-half.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-create-and-destroy/build-one-half.md
license: CC-BY-4.0 prose; MIT code samples
---

# Build one half

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-create-and-destroy/build-one-half.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

With the SpawnLocations done, it's time to design the city. Designing will follow these steps:

- **Add buildings**, which come in large and medium sizes, each giving different points when destroyed.
- **Place props** to make the city more visually interesting.
- **Paint terrain** like mountains, rivers, and hills.

<GridContainer numColumns="3">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/buildingExamples_large.jpg)
    
Buildings

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/buildingExamples_props.jpg)
    
Props

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/show-terrain-360px.jpg)
    
Terrain

  

</GridContainer>

## Start building

To build the city, you'll duplicate buildings from the of objects on the right side of the game world.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/PlacedHalfMap.jpg)

## Duplicate the first building

1. Select a large building from the palette and **duplicate** it (<kbd>Ctrl</kbd><kbd>D</kbd> or <kbd>⌘</kbd><kbd>D</kbd>). Nothing obvious will happen. With collisions off, the new building will overlap the original.
   

   To avoid errors in your game, **always duplicate** buildings and props, not copy and paste. Duplicate puts the new object into the same folder, copy and paste moves the new object outside of the folder.
   


    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/PlacedHalfMap.jpg)

2. Select the **Move** tool and use the **arrows** to drag the **duplicate** to the half of the map you're working on. Use the white grid lines to help you position the buildings halfway between the two SpawnLocations and to make sure you're keeping to one half of the map.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/cc2019_moveFirstBuilding.mp4)


## Check all the angles

As you work, make sure that you're not accidentally moving the buildings upwards off the ground. Take a moment to check the building you just placed by rotating the camera to get a better look from different angles. Start by checking the building from the side.

1. Select the building, and press <kbd>F</kbd> to focus the camera on it.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/showFocusBuilding.jpg)
2. Use the small arrows on the **View Selector** (top right) to change to the side view. If you can't find the View Selector, find it's button in the View tab.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/changeViewSelectorSide_updated.mp4)

3. Use the camera controls to get a good view of the building.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/cc2019_showCameraControlsBuilding.mp4)


   Below are camera controls.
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
      <td>Hold the right mouse button and look around.</td>
    </tr>
    <tr>
      <td><b>Pan</b></td>
      <td>Hold the middle mouse button to drag your camera around.</td>
    </tr>
    </tbody>
    </table>

4. Get back to the top view by using the arrows, or by clicking areas of the View Selector.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/cc2019_switchBackTop.mp4)


## Place additional large buildings

Duplicate and place **3 - 5 additional** large buildings on the same half of the map. Remember that you will be duplicating this half to make the rest of the map.

Your map doesn't have to look like the example, but each player should be able to reach the same amount of buildings. Here, every player has an equal chance of reaching three of the four buildings.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/PlacedHalfMap.jpg)

### Troubleshooting tips

While designing the map, if you notice buildings don't snap in place, try the following below.

- In the Model tab, check that your Snap to Grid settings for Move is set to 4 studs. If not, your buildings may snap incorrectly.
- To get the most accurate snapping, it's recommended to work from the top view and to always move objects using the arrows, not by dragging.
- If an object won't snap correctly, restart by deleting the building and then duplicating a new one from the palette.

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
