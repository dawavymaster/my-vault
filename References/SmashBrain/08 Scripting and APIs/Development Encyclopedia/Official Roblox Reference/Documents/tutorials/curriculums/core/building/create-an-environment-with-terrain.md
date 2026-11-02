---
title: Create an environment with terrain — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/curriculums/core/building/create-an-environment-with-terrain.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/core/building/create-an-environment-with-terrain.md
license: CC-BY-4.0 prose; MIT code samples
---

# Create an environment with terrain

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/core/building/create-an-environment-with-terrain.md) · [Attribution and licenses](../../../../../Attribution%20and%20licenses.md)

**Creating an environment with terrain** allows you to generate and customize organic materials within the 3D space that look and behave like natural materials from the real world. Using the tools in the [Terrain Editor](../../../../studio/terrain-editor.md), this section teaches you how to generate and sculpt terrain for a small island where players spawn and begin navigating your game.



This is the one chapter where you must work directly in Studio instead of relying on Assistant. Terrain creation is a creative process, and it's difficult to exactly reproduce brush strokes, shapes, and material edits with AI.

Don't worry if your environment doesn't match the sample [Island Jump](https://www.roblox.com/games/14239096301/) game perfectly. As long as your terrain supports the gameplay and goals of your game, differences in appearance are both normal and expected.



## Create the island

The first step in creating your environment is to create a small island that players will spawn to when they start the game.

1. In the Terrain Editor, click the **Edit** tab and then click the **Draw** tool.
2. Set **Brush Size** to `32`.
3. Set **Source Material** to **Sand**.
4. Click in the viewport near your spawn location to drop a sphere of sand.

[Upstream media: Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Edit-Tab-Draw.png)


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/create-an-environment-with-terrain/Terrain-Adding-First-Sphere.mp4)





If you can't see the sphere, zoom your camera out until your spawn location is smaller.



## Shape the island

If you keep the island in its current spherical shape, players would have a difficult time navigating without falling off the island.

1. Switch to the **Flatten** tool.
2. Set **Brush Size** to `18`.
3. Set **Flatten Plane** to **Fixed**.
4. Set **Fixed Y Plane** to `0`.
5. Click and drag across the top of the sphere until you have a level surface.


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/create-an-environment-with-terrain/Terrain-Flattening-Sphere.mp4)



Now switch to the **Sculpt** tool. Set **Source Material** to **Sand**. Click and drag your mouse around the island's edges and below the water line to make the island look more natural.


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/create-an-environment-with-terrain/Terrain-Sculpting-Edges.mp4)





The **Draw** tool adds or subtracts material based on the brush's position, while the **Sculpt** tool only grows or erodes terrain that already exists. Use Draw to create new shapes and Sculpt to refine them.



## Create water

To create a large body of water, this tutorial uses the **Fill** tool, which replaces all material within a selected region with another material.

1. Switch to the **Fill** tool.
2. Under **Selection Settings**, set:
    1. **Size** to `1800, 5, 1800` (so the water reaches the horizon).
    2. **Position** to `0, -15, 0` (so the water sits below the top of the island).
3. Under **Material Settings**, set:
    1. **Fill Mode** to **Replace**.
    2. **Source Material** to **Air**.
    3. **Target Material** to **Water**.
4. Click **Replace** to generate the water around the island.


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/create-an-environment-with-terrain/Terrain-Filling-Water.mp4)



## Apply materials

Now that you've created the base shape of your island, use the **Paint** tool to apply grass materials to the terrain and give the island a more natural appearance.

1. Switch to the **Paint** tool.
2. Set **Material Mode** to **Paint**.
3. Set **Source Material** to **Leafy Grass**.
4. Drag across the middle of the island to lay down a grassy field, leaving the edges sandy.


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/create-an-environment-with-terrain/Terrain-Painting-Grass.mp4)



Add finishing details.

1. Change **Brush Size** to `3`.
2. Change **Material** to **Grass**.
3. Drag along the edges of the leafy area to add visible blades. Make sure to leave space in the center for the spawn location and the first few platforms you'll build in the next chapter.

Finally, position the spawn point.

1. In the **Explorer**, select **SpawnLocation**.
2. Using the **Move** tool from the toolbar, drag the spawn point towards the edge of the island so there's room for a launch platform. The sample game uses a position of `-127, -3, 9`, but anywhere near the edge works.


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/create-an-environment-with-terrain/create-an-environment-with-terrain-spawn.mp4)





For a more custom look, you can replace default terrain textures with custom texture assets using [Material Overrides](../../../../parts/materials.md#material-overrides).



## Playtest

Once you are happy with your island's appearance, playtest your game to check the scale of the island.

Click **Test** from the dropdown menu in the toolbar and then click **Play**. Run around the island and see how it feels. When you're done, click **Stop**.

[Upstream media: Test option in the testing modes dropdown of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Mezzanine-Testing-Mode-Test.png)


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/create-an-environment-with-terrain/create-an-environment-with-terrain-walking.mp4)





If your character spawns facing the wrong direction, such as toward the ocean instead of the center of the island, rotate the [SpawnLocation](../../../../reference/engine/classes/SpawnLocation.md) object and playtest again until they spawn the way you want.



Next up, you'll learn how to create a playable area for players to follow in order to reach the highest platform.

Related: [Subject index](../../../../../Indexes/tutorials.md) · [Reference home](../../../../../INDEX.md)
