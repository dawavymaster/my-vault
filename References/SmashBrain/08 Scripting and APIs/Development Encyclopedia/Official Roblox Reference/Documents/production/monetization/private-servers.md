---
title: Private servers — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/monetization/private-servers.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/monetization/private-servers.md
license: CC-BY-4.0 prose; MIT code samples
---

# Private servers

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/monetization/private-servers.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

A **private server** is a subscription-based feature that allows a player to decide who can play a game with them. While private servers can be free, you can also use private servers as a method of monetization by charging players who want to access private servers a **monthly Robux fee**.

Private servers offer players privacy in circumstances like:

- Playing games with friends.
- Holding gatherings such as classes, meetings, or parties.
- Recording and/or streaming without other players.
- Gathering in-game resources.



You cannot enable [paid access in Robux](paid-access-robux.md) or [paid access in local currency](paid-access-local-currency.md) and private servers at the same time.





Players under the age of 13 may not be able to join private servers depending on their privacy and parental control settings.



## Enable private servers

Before you can enable private servers, your game must be [public](../publishing/publish-games-and-places.md#publiclimited-games).

To create a private server:

1. Navigate to the game's main page on the [Creator Dashboard](https://create.roblox.com/dashboard/creations).
1. In the left-hand navigation, expand **Audience** and then click **Access Settings**.
1. Toggle on **Allow private servers**. Additional settings appear for setting how to monetize private servers:

   - Enable **Requires Robux** and enter the amount of Robux you want players to pay to access private servers. The price you enter affects the amount of Robux you earn per sale.
   - Disable **Requires Robux** to make private servers free to all.

1. Click the **Save Changes** button.



Changing the price of private servers **cancels all active subscriptions**. Players who had active subscriptions automatically receive a private message in their inbox about this change.

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
