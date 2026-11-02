---
title: Share links — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/promotion/share-links.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/promotion/share-links.md
license: CC-BY-4.0 prose; MIT code samples
---

# Share links

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/promotion/share-links.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Share links are unique and trackable links that generate metrics that allow you to track and grow your off-platform user acquisition. You can also use custom [LaunchData](../../reference/engine/classes/Player.md) to provide in-game perks to users that join through your share link.

The analytics available for share links include metrics like how many new users have arrived at the game details page through a share link, and which off-platform channel has brought in the most engaged users. There is no limit to how many share links you can create per game; creating different links for different channels can help you keep better track of acquisition metrics.

For more information on the analytics for share links, see the [Acquisition](../analytics/acquisition.md) page.

## Create a share link



You can only create share links for games you own. For group-owned games, you must be a member of the group with the **<Translation keyName='Group.ShareLinksManager.Label' />** permission, and the share link must be created from the group account.



To create a share link:

1. In the [Creator Dashboard](https://create.roblox.com/dashboard/creations), go to **Creations** and select the **Share Links** tab.
2. Click **Create link**.
3. Enter a unique campaign name and select the game you want to create a share link for.
4. <Chip label="OPTIONAL" size="small" variant="outlined" /> To enable custom [LaunchData](../../reference/engine/classes/Player.md), toggle on **Use custom LaunchData** and enter a `LaunchData` parameter.
5. Click **Generate link**.

The new share link generates instantly and is ready to be shared.

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
