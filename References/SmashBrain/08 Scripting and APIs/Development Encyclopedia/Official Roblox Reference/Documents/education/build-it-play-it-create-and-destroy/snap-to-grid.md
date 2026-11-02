---
title: Snap to grid — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-create-and-destroy/snap-to-grid.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-create-and-destroy/snap-to-grid.md
license: CC-BY-4.0 prose; MIT code samples
---

# Snap to grid

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-create-and-destroy/snap-to-grid.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The tile pieces on the palette are lined up on a grid so that they will snap together nicely. To have an easier time keeping them lined up on the grid, adjust the **Snap to Grid** settings. Snap to Grid controls how much you can move or rotate an object at a time. By default, the move tool only allows objects to move one stud at a time.

The small tiles are 4x4 and the large are 8x8, so changing the **Move** setting to 4 studs will make it easier to line the tiles up with each other.

1. Select the **Home** or **Model** tab.
2. Toward the left side of the toolbar where it says **1 studs**, click and type **4**.

## Place the starting points

When designing maps, start with the most important elements such as the starting locations and largest map features.

In Roblox Studio, the player starting locations are set using SpawnLocation objects. There's two of them sitting on the palette for you to use.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/showSpawnLocations_800x450.jpg)

## Place the first SpawnLocation

1. From the Model tab, select the **Move** tool.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/general/Move-Tool.png)

2. Select one of the SpawnLocations in the palette.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/SpawnLocation_Select_920x600.jpg)

3. Use the red and blue arrows to drag it onto the island where you want the first SpawnLocation to go. Be careful to drag by the arrows as just grabbing the piece can make it move oddly.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/cc2019_moveSpawnLocation.mp4)


    

    If the SpawnLocation moves in a way you don't want, just <kbd>Ctrl + Z</kbd> or Command <kbd>⌘ + Z</kbd> to undo and set it back to where it was.
    


## Place the second SpawnLocation

Pick which half of the island you want to build and where you want the second SpawnLocation to go. The white gridlines are there to help you know where the middle of the island is.

1. Select the **second** SpawnLocation in the palette on the **right** side of the map.
2. Move the second SpawnLocation. To keep the game balanced, try and keep both SpawnLocations an equal distance from the center.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-create-and-destroy/spawnLocations_2placed.jpg)

    

    If you find yourself needing to move the camera, you can move using the <kbd>WASD</kbd> or arrow keys to move in different directions.

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
