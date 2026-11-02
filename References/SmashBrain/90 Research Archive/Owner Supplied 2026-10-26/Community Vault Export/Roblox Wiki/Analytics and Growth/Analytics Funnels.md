> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Analytics Funnels

> [!success] Checked 2026-10-22
> [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events) and [LogFunnelStepEvent](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService#LogFunnelStepEvent). Send these from the server in a published game. See [[Analytics Event Limits]].

Funnels chart in Creator Hub > Analytics > Funnels. The dashboard can show tabs for up to ten funnels.

- One-time steps use [[LogOnboardingFunnelStepEvent]]. See [[Onboarding Funnel]].
- Repeatable steps use [[LogFunnelStepEvent]] with a session id. See [[Recurring Funnels]].
- A step is an integer from 1 through 100. The step name is display only. No page publishes a name length.
- Logging a later step marks every skipped earlier step completed. A gap does not stay empty on the chart.
- The funnel counts the first time a player logs a step in that session. A repeat is ignored by the chart and still spends the request budget.
- A player with no events on a funnel for more than 180 days loses the saved step and counts as new if they return.
- Filters and breakdowns use the first step only. The chart cohort is the day the player entered, even if they finish on a later day.

> [!warning] Where the 10-funnel cap is written
> The 10-name limit is a parameter of `LogFunnelStepEvent`. `LogOnboardingFunnelStepEvent` has no funnel name. The limitations table uses Onboarding as an example of those 10 funnels. This note does not treat the onboarding method as one of those named slots.

## Links
[[Analytics and Growth]] | [[Onboarding Funnel]] | [[Recurring Funnels]] | [[LogOnboardingFunnelStepEvent]] | [[LogFunnelStepEvent]] | [[Analytics Event Limits]] | [[Analytics Custom Fields]] | [[Roblox Wiki]]
