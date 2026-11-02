> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# LogOnboardingFunnelStepEvent

> [!success] Checked 2026-10-22
> [LogOnboardingFunnelStepEvent](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService#LogOnboardingFunnelStepEvent). This is the one-time funnel. It takes no funnel name and no session id.

`AnalyticsService:LogOnboardingFunnelStepEvent(player, step, stepName, customFields?)`

- `step` is required in the signature. The range is 1 through 100. The page does not publish a default.
- A skipped number is marked completed, the same rule as [[LogFunnelStepEvent]].
- The funnel counts the first time that player logs that step. A later call for the same step does not move the chart, and it still spends the request budget on [[Analytics Event Limits]].
- `stepName` is display only. The funnel guide says to set the chart dates to after a step change, because a warning shows on that step when the range includes the update.
- The guide says a one-time funnel does not need a session id. Players who leave and rejoin do not need a special second call.
- Send it from the server in a published game. See [[Onboarding Funnel]].

## Links
[[Analytics and Growth]] | [[Analytics Funnels]] | [[Onboarding Funnel]] | [[LogFunnelStepEvent]] | [[Analytics Event Limits]] | [[Roblox Wiki]]
