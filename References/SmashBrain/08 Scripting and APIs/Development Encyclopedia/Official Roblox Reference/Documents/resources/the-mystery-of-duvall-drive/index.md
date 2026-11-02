---
title: The Mystery of Duvall Drive — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/the-mystery-of-duvall-drive/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/the-mystery-of-duvall-drive/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# The Mystery of Duvall Drive

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/the-mystery-of-duvall-drive/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

[Upstream media: The Mystery of Duvall Drive Banner](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/mystery-of-duvall-drive/overview/overview.png)

[The Mystery of Duvall Drive](https://www.roblox.com/games/7902470429/The-Mystery-of-Duvall-Drive) is an official Roblox game used to showcase Studio's various features and tools to create an immersive environment. Returning from the [Kerr-Newman DSR-14 space station](https://www.roblox.com/games/7208091524/Beyond-the-Dark-Vistech-Showcase), we now invite you to explore the dark abandoned house and its many mysteries in this official demo, which is both uncopylocked and editable in Studio, as well as a great palette of assets and examples that you can model and use similarly in your own games!

Similar to the previous [Beyond the Dark](../beyond-the-dark/index.md) showcase, this document demonstrates the process of going from simple sketches to a rich 3D environment with mind-bending visuals. Our goal is to provide information on both **how** we used Studio tools and **why** we used the features we did to achieve our results, including:

- **[MaterialService](../../reference/engine/classes/MaterialService.md)** and custom materials
- **Packages** and their ability to streamline processes
- **Volumetric audio** and [SoundService](../../reference/engine/classes/SoundService.md)
- **Streaming enabled** for complex games

You can follow the articles sequentially or jump between the following sections:

- **[Construct the house](construct-the-house.md)** explores the transformation from a simple blueprint to the final environment, including the process to ensure the environment was fun from start to finish.
- **[Materialize the world](materialize-the-world.md)** details how both [MaterialService](../../reference/engine/classes/MaterialService.md) and [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) create the look and feel of each room's normal and corrupted state.
- **[Immersive narrative](immersive-narrative.md)** demonstrates how to utilize UI features to build lore throughout the playable area.
- **[Stream in immersion](stream-in-immersion.md)** explains how we both code and constructed the game to take advantage of Streaming Enabled capabilities.
- **[Develop a moving world](develop-a-moving-world.md)** describes how and why movement can give the world a sense of life and reactiveness.
- **[Design dark soundscapes](design-dark-soundscapes.md)** details how [SoundService](../../reference/engine/classes/SoundService.md) and [volumetric audio](../../sound/objects.md#volumetric) craft the distinct soundscapes of the normal and corrupted worlds.

Related: [Subject index](../../../Indexes/resources.md) · [Reference home](../../../INDEX.md)
