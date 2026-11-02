> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# AnalyticsService

AnalyticsService sends custom events to the Creator Hub analytics dashboards: economy, funnels, progression and custom metrics. Server only.

- Economy: `LogEconomyEvent(player, Enum.AnalyticsEconomyFlowType.Source/Sink, currency, amount, endingBalance, transactionType, itemSku?, customFields?)`.
- Funnels: `LogOnboardingFunnelStepEvent(player, step, stepName)` (one-time) and `LogFunnelStepEvent(player, funnelName, sessionId, step, stepName)` (repeatable, like shop flows).
- Progression: `LogProgressionStartEvent`, `LogProgressionCompleteEvent`, `LogProgressionFailEvent`.
- Custom: `LogCustomEvent(player, eventName, value?, customFields?)`.
- Custom fields are a small set of breakdown keys; keep their values low-cardinality (a few dozen options, not user ids).
- Data shows up in Creator Hub after a delay.

```lua
local AS = game:GetService("AnalyticsService")
AS:LogOnboardingFunnelStepEvent(player, 1, "Joined")
AS:LogEconomyEvent(player, Enum.AnalyticsEconomyFlowType.Source, "Coins", 50, coins,
  Enum.AnalyticsEconomyTransactionType.Gameplay.Name)
```

## Links
[[Engine Services]] - [[Analytics Funnels]] - [[Retention Metrics]] - Analytics - MarketplaceService - [[Roblox Wiki]]
