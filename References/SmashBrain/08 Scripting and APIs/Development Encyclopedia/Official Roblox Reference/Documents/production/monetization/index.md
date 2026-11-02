---
title: Monetization — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/monetization/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/monetization/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Monetization

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/monetization/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Monetization is a part of Roblox's overall structure to provide value to creators. There are several different approaches to monetize your content, including utilizing [subscriptions](#subscriptions), charging an access fee in [Robux](#paid-access-in-robux) or [local currency](#paid-access-in-local-currency), providing [items or abilities that users can purchase](#developer-products), offering [private servers](#private-servers) for users to play just with friends, and [selling models and plugins](../creator-store.md#distribute-and-sell-assets) to other creators on the Creator Store.

If you choose to offer purchasable content, Roblox doesn't automatically record product or purchase information. To prevent data loss, you must carefully store this data using [DataStoreService](../../reference/engine/classes/DataStoreService.md) or another data storage service hosted outside of Roblox.






For an in-depth look at designing optimal monetization strategies for your experience, see [Monetization foundations](../game-design/monetization-foundations.md).



## Monetization strategies

Be mindful of the monetization methods you introduce into your game as our users are likely to **downvote** your game if they do not approve of your strategies. Also, all developers need to be transparent with any [chance-based monetization](paid-random-items.md) and use these mechanics responsibly.

Some popular monetization strategies for free-to-play games on other platforms are not recommended for Roblox. For instance, appointment mechanics and timers which can be removed or brought forward may work well on other platforms, but these mechanics are unpopular with Roblox users who take issue with their fun coming to a premature end.

The following best practice suggestions are popular among top developers for tailoring monetization strategies to the Roblox platform and audience.



Please note that by applying these techniques and considerations, you are not guaranteed to be able to effectively monetize your game. Remember that you don't need to have any financial goals to have fun creating a Roblox game.



### Tourists and locals

It can be helpful to think of Roblox users in two categories:

- **Tourists** typically hop from one game to another, prioritizing variety over depth. They prefer items with immediate effects, either through making gameplay more fun or through making them stand out, inviting other users to question how and where they got the item.
- **Locals** are more likely to focus on a particular game or smaller set of games. They engage more deeply, and typically form almost all a game's engaged user base. They are more interested in items with long term benefits, such as a [battle pass](../game-design/season-pass-design.md).

To learn more about how to design your game with Roblox users in mind, see [Design for Roblox](../game-design/design-for-roblox.md).

### Social features

Roblox users tend to enjoy games which emphasize social interaction. For instance, having items or events that are only available for a **limited time** can create excitement around that content. A **trading** system encourages users to interact. While both systems can be successful on their own, they are particularly effective when combined.

### Live ops

Post-launch support is in many ways easier on Roblox than on other platforms as you can quickly ship updates to improve your game.

**Frequent** content updates can be helpful if you want to maintain engagement with your game over time. Roblox users are used to being engaged by regular updates, and it can be much harder to regain a user's interest than it can be to maintain active ones. A **weekly cadence** for updates is ideal. At the bare minimum, aim for monthly updates. For a discussion on content cadence, see the Level Up [content cadence workshop](../game-design/content-updates.md).

When designing updates, keep them focused on a particular **theme**. This makes it easier for users to understand the new update and tell what content is new when they join. It also helps you coordinate your content and promotional assets. For example, if you're adding a new Zoo to your roleplaying game, make sure all new content has some connection to the Zoo theme.

Don't be afraid to make users earn their **access** to new content. New users will flock to play new updates, but if they don't feel like they've **achieved** something in the game, they may check out soon after. You can create a sense of earning an update either through monetizing the update content or creating pre-requisite conditions for playing the new content.

To learn more about how to design effective post-launch support for your game, see [Live ops essentials](../game-design/liveops-essentials.md).

## Products

### Immersive ads

The [immersive ads](immersive-ads.md) system allows you to insert ad units into your game that permit Roblox to programmatically serve ad content from advertisers to your active users.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/monetization/immersive-ads/Overview-ImageAd.jpg)
    
Image ad format

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/monetization/immersive-ads/Overview-PortalAd.mp4)

    
Portal ad format

  

</GridContainer>

### Roblox Plus

[Roblox Plus](roblox-plus.md) lets you earn through increased in-game purchases driven by Roblox-subsidized user discounts, sign-up bonuses for each new subscriber you bring in, and engagement in paid private servers.

### Subscriptions

[Subscriptions](subscriptions.md) within games let you offer users recurring benefits for a monthly fee.



  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/monetization/subscriptions/Example-Subscriptions.png)
  
Examples of game subscriptions




### Passes

A [pass](passes.md) allows you to charge a **one-time Robux fee** in order for users to access special privileges within a game, such as entry to a restricted area, an in-game avatar item, or a permanent power-up.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/monetization/passes/passes-sample.png)

### Developer Products

A [developer product](developer-products.md) is an item or ability that a user can purchase more than once, such as in-game currency, ammo, or potions. You can prompt purchases, record them, and get product information through scripting.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/monetization/developer-products/Buy-Product-Example.jpg)

### Managed pricing

[Managed pricing](managed-pricing.md) is a unified system that brings [regional pricing](regional-pricing.md) and [price optimization](price-optimization.md) together in one place. You opt in once, choose which items to include, and Managed pricing keeps your prices optimized across products and regions over time.

### Price optimization

[Price optimization](price-optimization.md) lets you find the best price points for your passes and developer products, which can help you earn more money over time while keeping your prices competitive.

### Paid access in Robux

[Paid access in Robux](paid-access-robux.md) allows you to charge users a **one-time Robux fee** to access your game. Some developers temporarily use this feature to create a closed beta where their most engaged users can have early access to a game and help with testing and feedback.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/monetization/paid-access/Buy-Access-Example.png)

### Paid access in local currency

[Paid access in local currency](paid-access-local-currency.md) allows you to charge users a **one-time fee in their local currency** to access your game. If their local currency isn't available, they're charged in USD. Some developers temporarily use this feature to create a closed beta where their most engaged users can have early access to a game and help with testing and feedback.

### Private servers

A [private server](private-servers.md) is a subscription-based feature that allows a user to decide who can play a game with them. While private servers can be free, you can also use private servers as a method of monetization by charging users who want to access private servers a **monthly Robux fee**.

### Catalog fees and commissions

You can create and sell accessories and clothes on the Marketplace. After you pay the upload fee and submit a new asset for approval, the moderation team reviews your asset and, if approved, adds your asset to the catalog.

You'll receive a [commission](../../marketplace/marketplace-fees-and-commissions.md) every time users purchase your catalog item. If users purchase your catalog item within a game using the [avatar inspect menu](../../players/avatar-inspect-menu.md) or the [avatar editor service](../../players/avatar-editor.md), the game owner also receives a commission.

### Plugins and Models

A [plugin](../../studio/plugins.md) is an extension that adds additional functionality to Studio, and a [model](../../parts/models.md) is a reusable asset type. You can offer both to other creators on the [Creator Store](../creator-store.md) for free, or you can sell them for **United States Dollars** (the minimum price is \$4.99 for plugins and \$2.99 for models). Roblox offers a market-leading revenue share for these sales, as only taxes and payment processing fees are deducted. For more information on selling plugins and models, see [Creator Store - Distribute and sell assets](../creator-store.md#distribute-and-sell-assets).



There is a 30 day escrow hold for each purchase. Roblox holds your share of the sale for 30 days, starting from the date of sale.



## Guidelines

As you design and implement monetization products into your games, consider the following guidelines to ensure your monetization methods are suitable for all audiences on the platform.

### Presenting products

To maintain safety and fairness, you must present monetization products in a way that's transparent, honest, and user-friendly. For example, if you offer discounts, they must be **genuine** and **fair**:

- A discount is not genuine if an item is always "on sale" for the same amount of Robux.
- A discount is not fair if it's only offered for a very short time, pressuring users to make a purchase as quickly as possible.

Users must never be misled, confused, or pressured into purchases in ways they did not intend, and they should always have the freedom to make a clear, deliberate choice to obtain a subscription or spend Robux on a specific item. As general guidance, there are some practices to avoid at all times when presenting monetization products to your audience:

- Don't claim that a subscription or item is almost out of stock or only available for a short time if it isn't true.
- Don't use a countdown timer that isn't accurate or automatically restarts for the same item.

For example, if your game includes a "deal of the day" that says it's only available for 24 hours, but then you show the same message to users every time they login and it never stops being available, you have created a false sense of urgency that isn't user-friendly.

### Promoting to global audiences

Roblox is a global community for users of all ages, so promotions within your games should be suitable for all audiences by default. If certain monetization products are restricted in certain locations, such as paid random items, Roblox provides [PolicyService](../../reference/engine/classes/PolicyService.md) API to help you ensure that those products are only visible to eligible users.

[PolicyService](../../reference/engine/classes/PolicyService.md) returns whether a user is eligible for specific items or features according to their location, age, and platform. You must integrate this API into your game to meet your compliance obligations, including determining whether each user is:

- Eligible to purchase subscriptions or commerce products.
- Allowed paid random items, paid item trading, or to see immersive ads.



If a user can use Robux or something else that was acquired with Robux to get a random reward, you are required to use [PolicyService](../../reference/engine/classes/PolicyService.md) to block this feature for users who are not permitted to use random items in exchange for Robux.



As general guidance, avoid using pushy or urgent messages when interacting with minors, as high-pressure language can be overwhelming:

<table>
  <thead>
    <tr>
    <th><b>Language to avoid</b></th>
    <th><b>Recommended alternatives</b></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>"GET IT NOW"</td>
      <td>"View Item"</td>
    </tr>
    <tr>
      <td>"LAST CHANCE, ACT NOW"</td>
      <td>"See Price"</td>
    </tr>
    <tr>
      <td>"BUY BEFORE IT’S GONE!"</td>
      <td>"Open Shop"</td>
    </tr>
  </tbody>
</table>

## Additional localizations for this page

For additional, localized versions of this page that aren't available in the site's language picker, see the following links:

- [Bulgarian (български)](https://create.roblox.com/docs/bg-bg/production/monetization)
- [Croatian (hrvatski)](https://create.roblox.com/docs/hr-hr/production/monetization)
- [Czech (čeština)](https://create.roblox.com/docs/cs-cz/production/monetization)
- [Danish (dansk)](https://create.roblox.com/docs/da-dk/production/monetization)
- [Dutch (Nederlands)](https://create.roblox.com/docs/nl-nl/production/monetization)
- [Estonian (eesti)](https://create.roblox.com/docs/et-ee/production/monetization)
- [Finnish (suomi)](https://create.roblox.com/docs/fi-fi/production/monetization)
- [Greek (Ελληνικά)](https://create.roblox.com/docs/el-gr/production/monetization)
- [Hungarian (magyar)](https://create.roblox.com/docs/hu-hu/production/monetization)
- [Irish (Gaeilge)](https://create.roblox.com/docs/ga-ie/production/monetization)
- [Latvian (latviešu)](https://create.roblox.com/docs/lv-lv/production/monetization)
- [Lithuanian (lietuvių)](https://create.roblox.com/docs/lt-lt/production/monetization)
- [Maltese (Malti)](https://create.roblox.com/docs/mt-mt/production/monetization)
- [Portuguese - Portugal (português)](https://create.roblox.com/docs/pt-pt/production/monetization)
- [Romanian (română)](https://create.roblox.com/docs/ro-ro/production/monetization)
- [Slovak (slovenčina)](https://create.roblox.com/docs/sk-sk/production/monetization)
- [Slovenian (slovenščina)](https://create.roblox.com/docs/sl-si/production/monetization)
- [Swedish (svenska)](https://create.roblox.com/docs/sv-se/production/monetization)

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
