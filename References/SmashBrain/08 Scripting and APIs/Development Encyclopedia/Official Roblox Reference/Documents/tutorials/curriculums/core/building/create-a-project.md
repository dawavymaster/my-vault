---
title: Create a project — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/curriculums/core/building/create-a-project.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/core/building/create-a-project.md
license: CC-BY-4.0 prose; MIT code samples
---

# Create a project

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/core/building/create-a-project.md) · [Attribution and licenses](../../../../../Attribution%20and%20licenses.md)

This curriculum uses Studio's built-in Assistant for routine tasks like creating instances, configuring properties, and generating scripts. This lets you spend more time on the creative aspects of building your game.

Steps that include an Assistant workflow provide a **Build with Assistant** tab alongside a **Build it Yourself** tab. You can follow either approach, depending on how you'd like to work.



To start recreating the **Island Jump** [3D platformer game](https://www.roblox.com/games/14238807008), you need a project to build in. A project is a collection of places, assets, and settings that together make up a Roblox game.

The fastest way to start is to use a Studio template. For this project, you'll use the default **Baseplate** template, which has a flat ground and a [SpawnLocation](../../../../reference/engine/classes/SpawnLocation.md) object.

1. In Roblox Studio, click **New Experience** in the upper-left corner.
2. In the **Explorer** window, expand **Workspace** and delete the **Baseplate** object so that the viewport shows an empty world with just the spawn location in the middle.



If you don't see the **Explorer** window, toggle it on from Studio's **Window** menu.



[Upstream media: A viewport view of the baseplate template without the baseplate. The spawn location is highlighted in the middle of the view.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/core-building-and-scripting/Baseplate-Deleted.jpg)

In the next section, you'll learn how to use the **Terrain Editor** to create an island environment around the spawn location.

Related: [Subject index](../../../../../Indexes/tutorials.md) · [Reference home](../../../../../INDEX.md)
