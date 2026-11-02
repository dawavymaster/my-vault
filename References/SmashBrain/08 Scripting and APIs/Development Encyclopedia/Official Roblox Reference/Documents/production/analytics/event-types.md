---
title: Event types — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/analytics/event-types.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/analytics/event-types.md
license: CC-BY-4.0 prose; MIT code samples
---

# Event types

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/analytics/event-types.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Event types help you identify opportunities to grow and monetize your game. They allow you to integrate event tracking into your game and visualize your in-game economy and player usage patterns on the Analytics dashboard

After you begin tracking these events from your game using [AnalyticsService](../../reference/engine/classes/AnalyticsService.md), you unlock new [economy](economy-events.md), [funnel](funnel-events.md), and [custom](custom-events.md) dashboards under Analytics on the Creator Dashboard. You can use these dashboards to identify growth opportunities and segment users by age, gender, platform, OS and custom fields. All of these features are **free to use**.

[Upstream media: Economy and Funnels dashboard pages populated with data.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/event-types/Overview-Economy-Funnels.png)

## Event types

Roblox provides three sets of analytic dashboards you can use to track different aspects of your game:

1. **Economy events** let you track your in-game economy, such as:

   - **Top sinks** — What do users spend in-game resources on?
   - **Top sources** — Where do users earn resources?
   - **Average wallet balance** — How many resources are users holding?

2. **Funnel events** let you track your user's progress through key stages of your game, such as:

   - **Onboarding** — Where do users drop off when getting started with your game?
   - **Progression** — Where do users stop advancing through your game?
   - **Shop** — Where do users abandon purchases?

3. **Custom events**  let you track metrics specific to your game, such as:

   - **Adoption** — How many users click on a specific UI component?
   - **User behavior** — What is the most frequently used ability on each map?
   - **Core loop** — How do kill/death ratios compare across different weapons?

For more information on setting up these dashboards, see [Economy events](economy-events.md), [Funnel events](funnel-events.md) and [Custom events](custom-events.md).

## Validate your event tracking

Once you add [economy](economy-events.md), [funnel](funnel-events.md), or [custom](custom-events.md) events to your game, charts on the respective pages typically take 24 hours to appear. In the meantime, you can check if events are set up correctly using the **View Events** tool:

1. Navigate to the **Economy**, **Funnel**, or **Custom** pages of your Analytics dashboard for your game.
2. Click the **View Events** button at the top of each page. A near real-time list of the most recent events displays.
3. Refresh the page to update the list.

[Upstream media: View events report displaying multiple event entries sortable by event type, user ID and keyword.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/analytics/event-types/Event-Tracking.png)

If you see more events than you were expecting, verify that your calls to the [AnalyticsService](../../reference/engine/classes/AnalyticsService.md) methods occur **after** a successful operation. For example, you should call [LogEconomyEvent()](../../reference/engine/classes/AnalyticsService.md) after a successful purchase, not when the user attempts a purchase (which could fail due to lack of funds).

You can also visit your game's [error report](error-report.md) to see if there are any errors with your event tracking.

## Event tracking limitations

The following limitations apply when tracking your events with [AnalyticsService](../../reference/engine/classes/AnalyticsService.md). Limitations reset daily. You will be able to send new events the next day once you stop sending previous events. Each event remains visible on the Creator Dashboard and automatically rolls off after 90 days from the last data received.



You can leverage [custom fields](custom-fields.md) to additionally filter your analytic events.

For example, instead of tracking `WarriorXP`, `MageXP`, `PaladinXP` as separate economy currencies, set `XP` as one currency and set `Warrior`, `Mage`, `Paladin`, `...`, as Custom Field 1. This allows you to break down these values on your dashboards and not use up your currency cardinality.



<table><thead>
  <tr>
    <th></th>
    <th>**Limitation**</th>
    <th>**Maximum value**</th>
    <th>**Examples**</th>
  </tr></thead>
<tbody>
  <tr>
    <td rowspan="1">Global Rate Limit</td>
    <td>Total [AnalyticsService](../../reference/engine/classes/AnalyticsService.md) requests per minute</td>
    <td>120 + (20 * CCU)</td>
    <td></td>
  </tr>
  <tr>
  <td></td>
  <td></td>
  <td></td>
  <td></td>
  </tr>
  <tr>
    <td rowspan="2">Economy, Funnel, and Custom events</td>
    <td>Number of [custom fields](custom-fields.md)</td>
    <td>3</td>
    <td>Class, Level, Weapon</td>
  </tr>
  <tr>
    <td>Unique values per [custom field](custom-fields.md)</td>
    <td>Unlimited — After 8,000 combined values across all custom fields, values will be grouped as "Other"</td>
    <td>Warrior, Mage, Archer</td>
  </tr>
  <tr>
    <td rowspan="3">Economy only</td>
    <td>Resource types</td>
    <td>10</td>
    <td>Coins, Gold, Credits</td>
  </tr>
  <tr>
    <td>transactionTypes</td>
    <td>Unlimited — After 20, values will be grouped as "Other"</td>
    <td>IAP, Gameplay</td>
  </tr>
  <tr>
    <td>itemSkus</td>
    <td>Unlimited — After 100, values will be grouped as "Other"</td>
    <td></td>
  </tr>
  <tr>
    <td rowspan="2">Funnel only</td>
    <td>Number of funnels</td>
    <td>10</td>
    <td>Onboarding, Shop</td>
  </tr>
  <tr>
    <td>Steps per funnel</td>
    <td>100</td>
    <td>Step 1, Step 2, Step 3</td>
  </tr>
  <tr>
    <td rowspan="3">Custom only</td>
    <td>eventNames</td>
    <td>100</td>
    <td>MonsterDefeated, KillDeathRatio, PetAdoption</td>
  </tr>
</tbody>
</table>

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
