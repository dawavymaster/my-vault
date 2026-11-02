---
title: Beyond the Dark — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/beyond-the-dark/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/beyond-the-dark/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Beyond the Dark

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/beyond-the-dark/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The following project notes were written and published at the release of the Beyond The Dark showcase. Processes and features may have changed since the time this was written. Refer to the appropriate feature documentation for up-to-date information on any features and workflows.



[Upstream media: Beyond The Dark Banner](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/beyond-the-dark/btd-banner.png)

[Beyond the Dark](https://www.roblox.com/games/7208091524/Beyond-the-Dark-Vistech-Showcase) is an official Roblox game used to showcase Studio's various features and tools to create a high-fidelity environment. Explore the Kerr-Newman DSR-14 space station in this official demo, non-copylocked and editable in Studio.

This document goes over how we put the most important parts of the Kerr-Newman DSR-14 space station together, providing best practices along the way as well as describing the systems used to create the sights and sounds of the station.

You can follow the articles sequentially or jump between the following sections:

- [Building architecture](building-architecture.md) explains how to build content in a modular way. This allows you to go from early layouts to a polished game in the fastest way possible.
- [Custom characters](custom-characters.md) explains how we built the creepy creatures in the station and best practices for building your skinned custom avatars to import into Studio. It also covers some tips for adding visual effects, sound effects, and lights to the character.
- [Layered clothing](layered-clothing.md) shows how we used this new system to leverage the new cage deformer feature to fit suits to these characters.
- [Sound design](sound-design.md) details how we set up Roblox's SoundService and place sounds for maximum immersion.
- [User interface](user-interface.md) describes how to add a literal layer to the game and digs into how we built the parallax effect on the map as well as the local holo-screens.

Related: [Subject index](../../../Indexes/resources.md) · [Reference home](../../../INDEX.md)
