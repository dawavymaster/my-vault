---
title: Avatar creation token — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/monetization/avatar-creation-token.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/monetization/avatar-creation-token.md
license: CC-BY-4.0 prose; MIT code samples
---

# Avatar creation token

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/monetization/avatar-creation-token.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

An **avatar creation token** enables developers to allow users to create, purchase, and save avatar items directly from a game to their platform-level inventory using [in-experience creation](../../avatar/in-experience-creation.md) or [in-experience makeup creation](../../avatar/in-experience-creation-makeup.md). Games that implement in-game creation APIs, such as [PromptCreateAvatarAsync](../../reference/engine/classes/AvatarCreationService.md), [PromptCreateAvatarAssetAsync](../../reference/engine/classes/AvatarCreationService.md), and [PromptCreateMakeupAsync](../../reference/engine/classes/AvatarCreationService.md), must include one or more avatar creation tokens. You can purchase and manage tokens in your game's [Creator Dashboard](https://create.roblox.com/dashboard/creations).



Owners of games that incorporate in-game avatar item creation also benefit from [Marketplace commissions](../../marketplace/marketplace-fees-and-commissions.md#commissions) as both **creator** and **game owner**.



To create avatar creation tokens, you or your group must meet the [Marketplace creator requirements](../../marketplace/marketplace-policy.md#creator-requirements). For the token to remain valid, the token owner must maintain these creator requirements.

## Create a token

To allow users to create, pay for, and save avatar items to their Roblox inventory in your game, you'll need to set up an Avatar Creation Token in your game's dashboard.



Each token requires a **Creation Advance** and a **Creation Fee**. The advance is fully recoupable and based on the [current publishing advance prices](../../marketplace/marketplace-fees-and-commissions.md#publishing-advance) for that item type. Before purchase, you can preview a summary of your total combined advance and fee when creating your token.



To create a token:

1. Navigate to the [Creator Dashboard](https://create.roblox.com/dashboard/creations).
2. Expand the account switcher in the upper‑left and ensure that the appropriate user or group is selected.
3. In **Creations** ⟩ **Experiences**, select your game.
4. On the left panel, navigate to **Monetization** ⟩ **Avatar Creation Tokens**.
5. Click **Create Token**.
   1. Ensure that your account or group account meets the [Marketplace Creator Requirements](../../marketplace/marketplace-policy.md#creator-requirements). If the token owner account is not ID-verified with a Roblox Plus or Premium subscription, the game cannot enable in-game creation APIs. You must maintain these requirements for the token to remain valid.
6. Complete the following fields:

   1. **Name** - The name of your token. This is not user-facing and can be changed after creation.
   2. **Description** - The description of your token. This is not user-facing and can be changed after creation.
   3. **Item Type** - The **Body** item type can be used in-game with [PromptCreateAvatarAsync](../../reference/engine/classes/AvatarCreationService.md) whereas the rest of the item types are meant to be used with
      [PromptCreateAvatarAssetAsync](../../reference/engine/classes/AvatarCreationService.md). Makeup item types can also be composited into a single purchasable outfit with [PromptCreateMakeupAsync](../../reference/engine/classes/AvatarCreationService.md), which requires a separate token per layer whose type matches that layer's asset type. You cannot change this setting after token creation.
   4. **Amount Above Price Floor** - Set the price above the Marketplace Price Floor for created items. If you intend to have different price points for items of the same type in your game, the best way to achieve this is by purchasing multiple tokens. You can modify this field after creation.
   5. **Do not price below** <Chip label="OPTIONAL" size="small" variant="outlined" /> - Set the minimum price for users to purchase your item. You can modify this field after creation.

      [Upstream media: Price related fields for avatar token creation, including a calculated item price.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/monetization/avatar-creation-tokens/Avatar-Creation-Token-Prices.png)

7. When complete, verify the **Creation Advance** and **Creation Fee** calculations and select **Create Token** to submit your purchase.
8. You can now access the created token in the game's **avatar creation tokens** settings. To implement [PromptCreateAvatarAsync](../../reference/engine/classes/AvatarCreationService.md) or [PromptCreateAvatarAssetAsync](../../reference/engine/classes/AvatarCreationService.md), you'll need the token ID, which you can access by selecting the three dots on the thumbnail and selecting **Copy Token ID**.
   [Upstream media: Dropdown for created tokens revealing a Copy Token ID option](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/monetization/avatar-creation-tokens/Avatar-Creation-Token-Copy-ID.png)

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
