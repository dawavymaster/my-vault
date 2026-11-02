---
title: Avatar items — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/monetization/avatar-items.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/monetization/avatar-items.md
license: CC-BY-4.0 prose; MIT code samples
---

# Avatar items

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/monetization/avatar-items.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

**Avatar items** are 3D assets, such as accessories and clothing, that Roblox avatars can equip and wear. While many avatar items are sold on the Roblox's Marketplace, you can work with item creators to sell avatar items exclusively in your game.

By selling unique avatar items in your game, you can create game-specific cosmetics while still taking advantage of Roblox's [commission payouts](../../marketplace/marketplace-fees-and-commissions.md#commissions) for avatar assets sold within a game.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/monetization/avatar-items/Linked-Avatar-Items-Example.png)



For information on how to create and sell your own avatar items, which requires third-party software such as Blender or Maya, see Roblox's [Avatar](../../avatar/index.md) documentation.



## Enable in-game sales

To set an avatar item on sale, the item creator and the game owner must perform the following:

1. The **item creator** must [add the game's Place ID](#add-place-id) to their item's sale location data.
2. The **game owner** must [add the avatar item's Asset ID](#add-items-to-game) and enable the item.
   1. If the game owner and the item creator are the same person, Roblox automatically adds and enables the asset to the game after setting the sale location.

### Add place ID

Before enabling an avatar item sale in your game, the creator of the item must add the game's starting place ID to the avatar item's sales location.

1. Open the [Creations](https://create.roblox.com/dashboard/creations) page on **Creator Dashboard**.
2. Click the **&ctdot;** in the corner of the game's thumbnail and select **Copy Start Place ID**.

3. As the item creator, [update your item's marketplace settings](../../marketplace/publish-to-marketplace.md#marketplace-settings) and add the Place ID to the item's Sale Location field.

### Add items to game

After the item creator adds your game to the asset's sale location, you can now enable the item for the game.

To search and enable an asset for sale:

1. Navigate to your [Creations](https://create.roblox.com/dashboard/creations) page on **Creator Dashboard** and select your game.
2. In the **Monetization** menu, select **Avatar Items**. All avatar items for that game display.
3. Using the search bar, use the item's Asset ID to find the avatar item.
   1. If you do not see the item populate, verify that your Asset ID is correct and that the item creator has added the correct Place ID to the item's sales locations.
4. Using the dropdown on the thumbnail, click **Enable Sale**.

   

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/monetization/avatar-items/Avatar-Items-Enable.png)
   


## Avatar items analytics

Avatar Items analytics help you gauge the success of individual Avatar Items, identify trends, and forecast potential future earnings.

To access Avatar Items analytics:

1. Navigate to your [Creations](https://create.roblox.com/dashboard/creations) page on **Creator Dashboard** and select your game.

2. Navigate to **Monetization** ⟩ **Avatar Items** and select the **Analytics** tab.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/monetization/avatar-items/avatar-items-analytics.png)

The analytics tab enables you to:

- **View top performing items:** See your top selling and top grossing Avatar Items over a selected time period.
- **Analyze overall sales and net revenue:** Showcase up to eight top items on a time-series graph.
- **Monitor your catalog:** Examine a table with up to 400 items, sortable by sales and net revenue.
- **View buyer demographics:** See the demographic information of buyers, including age, gender, location, and platform.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/monetization/avatar-items/avatar-items-analytics-2.png)

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/monetization/avatar-items/avatar-item-analytics-3.png)

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
