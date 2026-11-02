---
title: Economy events — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/analytics/economy-events.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/analytics/economy-events.md
license: CC-BY-4.0 prose; MIT code samples
---

# Economy events

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/analytics/economy-events.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

**Economy events** let you track your in-game economy, such as:

- **Top sinks** — What do users spend in-game resources on?
- **Top sources** — Where do users earn resources?
- **Average wallet balance** — How much resources are users holding?

Once your game begins tracking Economy events, you'll unlock the Economy page of the Analytics dashboard on the Creator Hub.

## Track economy events

To unlock the Economy dashboard, you need to track some economy events in your game. Start by identifying where users **source** (i.e. gain) and **sink** (i.e. spend) resources in your game. These are represented in code by [AnalyticsEconomyFlowType](../../reference/engine/enums/AnalyticsEconomyFlowType.md), which can be either `Source` or `Sink`.



Events can only be sent from the server and in published games. Events can't be sent from the client or Studio.



### Transaction types

Each source and sink event requires a transaction type, encoded with [AnalyticsEconomyTransactionType](../../reference/engine/enums/AnalyticsEconomyTransactionType.md). By default, the options are:

- `IAP` (source) - In-app purchases exchanging Robux for resources, e.g. starter pack.
- `TimedReward` (source) - Earn resources on a schedule, e.g. daily bonus.
- `Onboarding` (source) - Get resources when getting started, e.g. welcome bonus.
- `Shop` (source or sink) - Trade resources in the shop, e.g. item purchase.
- `Gameplay` (source or sink) - Earn or spend resources from gameplay, e.g. quest completion.
- `ContextualPurchase` (sink) - Spend resources on a context-specific impulse, e.g. extra lives.

These types appear on the dashboard. It's a good idea to start with the default categories, but if you need to you can also provide your own transaction type names when logging an event.

### Track sources

The following sample uses [AnalyticsService.LogEconomyEvent](../../reference/engine/classes/AnalyticsService.md) to log two different economy events when users complete the first and second levels in the game and earn some coins.

```lua title="Tracking a source Gameplay event"
local AnalyticsService = game:GetService("AnalyticsService")

-- After level 1 completion
AnalyticsService:LogEconomyEvent(
    player,
    Enum.AnalyticsEconomyFlowType.Source,
    "Coins", -- Currency name
    50, -- Amount earned
    50, -- Current balance
    Enum.AnalyticsEconomyTransactionType.Gameplay.Name -- Transaction type
)

-- After level 2 completion
AnalyticsService:LogEconomyEvent(
    player,
    Enum.AnalyticsEconomyFlowType.Source,
    "Coins", -- Currency name
    50, -- Amount earned
    100, -- Balance after transaction
    Enum.AnalyticsEconomyTransactionType.Gameplay.Name -- Transaction type
)
```

The following sample tracks a Robux purchase of a 1000-coin bundle, using the `IAP` (in-app purchase) transaction type, this time with an `itemSKU`, your unique identifier for the item. `itemSKU` is optional. If you don't specify it, the Economy dashboards display `N/A` in the sources and sinks table.

```lua title="Tracking an in-app purchase"
local AnalyticsService = game:GetService("AnalyticsService")

AnalyticsService:LogEconomyEvent(
    player,
    Enum.AnalyticsEconomyFlowType.Source,
    "Coins",
    1000, -- How many coins are in the bundle
    1020, -- Balance after transaction
    Enum.AnalyticsEconomyTransactionType.IAP.Name,
    "1000CoinBundle" -- Unique item SKU identifier of the coin bundle
)
```

In this example, if you have many coin bundles, you might also want to add a [custom field](custom-fields.md) to track the coin bundle category against other categories.

### Track sinks

The following sample logs an event when users spend coins to buy a `DoubleJumpUpgrade`. Note the `Sink` flow type and the `Shop` transaction type when compared to the source tracking samples.

Keep in mind that the amount (cost) should always be a positive number regardless of whether the event is a source or a sink. The economy dashboard charts will automatically show sinks as negative numbers.

```lua title="Tracking a sink Gameplay event"
local AnalyticsService = game:GetService("AnalyticsService")

-- After level 2 completion
AnalyticsService:LogEconomyEvent(
    player,
    Enum.AnalyticsEconomyFlowType.Sink,
    "Coins", -- Currency name
    80, -- Cost
    20, -- Balance after transaction
    Enum.AnalyticsEconomyTransactionType.Shop.Name,
    "DoubleJumpUpgrade" -- Item SKU
)
```

For information on [AnalyticsService](../../reference/engine/classes/AnalyticsService.md) limitations, see [Event tracking limitations](event-types.md#event-tracking-limitations).

## Use custom fields

Economy events also allow breaking down on custom fields to support easier comparison between segments. For example, you can provide quest names to each event to see which ones users are making the most money from, or attach store locations to see if users prefer one location over another.

You can breakdown by custom fields by using the breakdown selector.

[Upstream media: A dropdown indicating the three custom fields you can compare across, along with standard breakdowns like age, gender, operating system and more.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/event-types/Custom-Event-Breakdown.png)

For more information, see [Custom fields](custom-fields.md).

## Use economy to grow your game

The Economy dashboard includes five charts to help you take action to grow your revenue. You can add up to five currencies of resources, and all charts can be filtered by various user categories (gender, age, platform, etc.) and up to three custom fields specific to your game.

- **Total sources and sinks by category** - Use this chart to balance your in-game economy. Total sources subtract total sinks should be close to zero. You can also see your top sources and sinks by category. If your net total is growing, consider adding more sinks.

  [Upstream media: Total Sources and Sinks by Category chart populated with data.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/event-types/Total-Sources-Sinks.png)

- **Average wallet balance** - Use this chart to see how many resources users, payers, and non-payers hold on average. If average balance is growing, especially for payers, consider adding new sinks.

  [Upstream media: Average Wallet Balance chart populated with data.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/event-types/Average-Wallet.png)

- **Top sources and sinks** - Use this to identify where your users gain and spend their resources. If users are not sourcing resources from in-app purchases, consider reducing prices or offering new options. If users are not spending enough of a given resource, consider adding new sinks for that resource.

  [Upstream media: Top Sources and Sinks chart populated with data, open to the Sources tab.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/event-types/Top-Sources-Sinks.png)

- **All sources and sinks** - Use this to get a combined view by category for the selected date range.

  [Upstream media: All Sources and Sinks chart populated with data.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/event-types/All-Sources-Sinks.png)

For more tips on how to balance your in-experience economy, see [Balance virtual economies](../game-design/balance-virtual-economies.md).

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
