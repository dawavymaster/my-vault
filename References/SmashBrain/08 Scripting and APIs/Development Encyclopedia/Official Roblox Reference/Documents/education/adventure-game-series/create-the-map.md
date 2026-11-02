---
title: Create the map — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/adventure-game-series/create-the-map.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/adventure-game-series/create-the-map.md
license: CC-BY-4.0 prose; MIT code samples
---

# Create the map

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/adventure-game-series/create-the-map.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/adventure-game-series/heroBanner_titlePage.jpg)

Adventure games can come in different forms but often focus on getting a player to explore a world. This game will be all about exploring, harvesting items, selling them, upgrading bags, and then doing it all over again. This cycle of actions is called a **game loop**.

Each part of the game loop is a different game mechanic, or action, players can do. This game loop has four mechanics:

- **Explore** the game to find items.
- **Harvest** items. Players can only hold so many at a time.
- **Sell** items for gold.
- **Buy** bag upgrades to holds more items at a time.

## Plan the project

Before professional developers start a new project, they plan out what things will look like in a process called **pre-production**. They'll often create a game design document that includes how the game works.

While **game design documents** (GDDs) can often be long, for this series, you'll start with a vision of what players will do and sketches of the world they'll explore. Having a clear vision helps speed up development and also make it easier to communicate your ideas to get feedback from others.

### Create a game design document

To start, get a piece of paper or open up a word editor to keep track of the document.

### Game loop prompts

The following are used to help you figure out the game loop, or what players will be doing.

<table>
<thead>
   <tr>
      <th width="30%">Component</th>
      <th>Examples</th>
   </tr>
</thead>
<tbody>
   <tr>
      <td><b>Setting</b>: A description of the setting, such as a theme or what players will see when exploring. </td>
      <td>
      - A mystical forest covered in trees and rivers.
      - A suburban town where you need to collect lost pets.
      - A future where the most valuable object is a potato.
      </td>
   </tr>
   <tr>
      <td><b>Items</b>: What players gather or harvest. </td>
      <td>
      - Glittering crystals.
      - Lost pets like cats, dogs, and turtles.
      - Different types of potatoes.
      </td>
   </tr>
   <tr>
      <td><b>Tools</b>: The object players use to collect that item.</td>
      <td>
      - Pickaxes.
      - Pet collars.
      - Gloves.
      </td>
   </tr>
   <tr>
      <td><b>Upgrades</b>: What players will buy to hold more items.</td>
      <td>
      - Bags
      - Backpacks
      </td>
   </tr>
</tbody>
</table>

### Map layouts

The last part of the game design document is to create the map layout. This gives you an idea of what to create later. An example layout is below.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/adventure-game-series/paintToolOptimized.gif)

In the layout, annotate these key places:

- Where players start the game.
- Placement of the harvestable items.
- Where players will sell items.
- Where players will buy upgrades.
- Environment details, such as grasslands, hills, and more.

## Create the environment

The environment will be created using the **Terrain Editor**. This tool in Roblox Studio is used to create landscapes like mountains, rivers, or deserts. While using the tools, reference the map layout previously created.

You'll use the tools in the Terrain Editor to create the world you drew in your game vision document.

1. Open Studio and create a new **Flat Terrain** project.
2. In the **Home** tab, click the **Terrain** button. This opens the **Terrain Editor** on the left of the screen.
3. In the Terrain Editor, go to the **Edit** tab. Then use the **Paint** tool to change the material of the landscape. Depending on your vision, paint in roads, water, or even lava.

   [Upstream media: Paint tool indicated in Edit tab of Terrain Editor](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Edit-Tab-Paint.png)

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/adventure-game-series/paintToolOptimized.gif)

   

   While using the terrain editor, rotate the camera as you build. Terrain might look differently from different angles.
   


4. Use the **Draw** tool to draw the setting you created in your vision document. Use the **Brush Mode** toggle to switch between adding and subtracting terrain.

   [Upstream media: Draw tool indicated in Edit tab of Terrain Editor](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/terrain-editor/Edit-Tab-Draw.png)

   - Add terrain to create mountains, hills, and break up grasslands.

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/adventure-game-series/addToolExample.gif)

   - Subtract terrain to sculpt mountains, create sharper features like cliffs, or carve rivers.

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/adventure-game-series/subtractToolExample.gif)

## Finished map sample

Once finished, your map might look like the following.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/adventure-game-series/adventureGameTerrain02.jpg)

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
