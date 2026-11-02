> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Analytics Economy Events

> [!warning] Checked 2026-10-22
> [LogEconomyEvent](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService#LogEconomyEvent) and the [economy guide](https://create.roblox.com/docs/production/analytics/economy-events) both say 5 unique currency types. The [event types table](https://create.roblox.com/docs/production/analytics/event-types) lists a resource-type maximum of 10. The method and the [transaction enum](https://create.roblox.com/docs/reference/engine/enums/AnalyticsEconomyTransactionType) say the experience is limited to 20 transaction types and 100 item SKUs. The same table says values past 20 types and past 100 SKUs are grouped as "Other". The signature does not mark `itemSku` optional. The method text and the economy guide do. No page publishes a length for the currency name, the transaction string, or the SKU.

`AnalyticsService:LogEconomyEvent(player, flowType, currencyType, amount, endingBalance, transactionType, itemSku, customFields?)` tracks currency added or removed. `FireInGameEconomyEvent` is deprecated. Use this method. Creator Hub charts it under Analytics > Economy. Send it from the server in a published game, after the balance change is saved. See [[Analytics Event Limits]].

- `flowType` is `Enum.AnalyticsEconomyFlowType`. `Source` (1) adds currency. `Sink` (0) removes it.
- `currencyType` is a name you choose. The pages do not require a particular word. The method says 5 unique names per experience. The limitations table says 10. The limitations page says to use one currency plus a custom field instead of a separate currency per variant.
- `amount` is always positive, for a source and for a sink. The economy charts draw sinks as negative.
- `endingBalance` is the balance after the change and must be at least 0.
- `transactionType` is a string. Pass `Enum.AnalyticsEconomyTransactionType.Name`, or your own string. The items are `IAP` (0), `Shop` (1), `Gameplay` (2), `ContextualPurchase` (3), `TimedReward` (4), and `Onboarding` (5).
- The economy guide labels `IAP`, `TimedReward`, and `Onboarding` as sources, `ContextualPurchase` as a sink, and `Shop` and `Gameplay` as either. The enum text for `Shop` only describes a purchase.
- `itemSku` identifies the item when you have one. The guide says a missing SKU shows as N/A on the sources and sinks table.
- Custom fields use the three keys on [[Analytics Custom Fields]].

## Links
[[Analytics and Growth]] | [[Analytics Event Limits]] | [[Analytics Custom Fields]] | [[Analytics Funnels]] | [[Analytics Custom Events]] | [[Roblox Wiki]]
