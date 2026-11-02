---
title: Rig Generator — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: studio/rig-builder.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/rig-builder.md
license: CC-BY-4.0 prose; MIT code samples
---

# Rig Generator

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/rig-builder.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The **Rig Generator** tool lets you quickly insert basic pre-built character rigs into your games. You can also insert a rig of your account's avatar character, including character customizations and accessories. The tool inserts character [Models](../reference/engine/classes/Model.md) with the appropriate joints and humanoid structure to support [animation](../animation/index.md), [accessories](../avatar/rigid-accessories/index.md), and [character customizations](../characters/appearance.md).

1. From the toolbar's **Avatar** or **Home** tab, click **Character**.

   [Upstream media: Character button highlighted in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Character.png)

1. From the popup, select from the available options. You can insert either a legacy **R6** rig consisting of 6 mesh objects, or an **R15** rig which consists of 15 mesh objects, a [standard R15 rig](../avatar/character-bodies/specifications.md#standard-r15-rigs), and a significant expansion upon the R6's limited motion range.

   

   Note that you can only equip clothing and other layerable accessories to **R15** models.
   


1. Choose a body shape of either **Masculine** or **Feminine** and then click one of the style buttons. The rig displays both in the 3D viewport and in the [Explorer](explorer.md) window under the name **Rig**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Rig-Hierarchy.png)

Related: [Subject index](../../Indexes/studio.md) · [Reference home](../../INDEX.md)
