---
title: Emote specifications — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/emotes/specifications.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/emotes/specifications.md
license: CC-BY-4.0 prose; MIT code samples
---

# Emote specifications

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/emotes/specifications.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Emotes are made up of an [Animation](../../reference/engine/classes/Animation.md) object with the [Animation.AnimationId](../../reference/engine/classes/Animation.md) property set to the asset ID of your animation sequence. The [Animation](../../reference/engine/classes/Animation.md) object is the only component required to upload an emote to the Marketplace because animations do not require meshes, textures, or other 3D art components.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/avatar-emotes/Animation-Explorer.png)
    
<center>`Animation` object in the Explorer window.</center>


  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/avatar-emotes/Animation-Properties.png)
    
<center>`AnimationId` property in the Properties window.</center>

  

</GridContainer>

## Animation requirements

Emotes must meet the following requirements before you upload them to the Marketplace, otherwise they may fail validation:

- Emotes must be less than 10 seconds.
- The joint root of the character cannot move too far from its starting position.
- Movement speed can't exceed a certain threshold to prevent teleportation abuse (measured from a frame-by-frame basis).
- Animation data must reference a [standard R15 rig](../character-bodies/specifications.md#standard-r15-rigs).

   

   Emotes for [advanced R15 rigs](../character-bodies/specifications.md#advanced-r15-rigs) are currently in a closed beta. For more information, see the [DevForum announcement](https://devforum.roblox.com/t/upload-and-publish-for-emotes-with-additional-joints-is-now-open/4710932).
   


- Animation must be sourced from a `CurveAnimation`. For information on converting animation data, see [Import emotes - Generate asset ID](import.md#generate-asset-id).
- Animations must meet Roblox's [Community Standards](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards) and [Marketplace policies](../../marketplace/marketplace-policy.md).

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
