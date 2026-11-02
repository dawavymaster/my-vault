> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Onboarding Funnel

> [!success] Checked 2026-10-22
> [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events). Log it with [[LogOnboardingFunnelStepEvent]]. Each step counts once per player.

- Steps run from 1 through 100. The page does not publish a shorter recommended count.
- A player with no events on this funnel for more than 180 days loses the saved step and counts as new on return.
- Log step 1 from `PlayerAdded` when the funnel should start at join.
- The largest drop between two steps is the one the funnel page tells you to fix. It does not publish a healthy percentage.
- Changing a step later needs a date range that starts at the change. A range that includes the change shows a warning on that step.
- Studio does not send the event. See [[Analytics Event Limits]].

A planning list is not a platform rule: joined, closed the intro, first core action, first currency, first upgrade. Keep the step numbers stable once the chart has history.

## Links
[[Analytics and Growth]] | [[Analytics Funnels]] | [[LogOnboardingFunnelStepEvent]] | [[Recurring Funnels]] | [[Retention Metrics]] | [[Roblox Wiki]]
