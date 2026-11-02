> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# LogFunnelStepEvent

> [!warning] Checked 2026-10-22
> [LogFunnelStepEvent](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService#LogFunnelStepEvent). The signature types `funnelSessionId` as a string. The description says that argument is optional and is only necessary for a recurring funnel.

`AnalyticsService:LogFunnelStepEvent(player, funnelName, funnelSessionId, step?, stepName, customFields?)` logs one step of a named funnel. See [[Recurring Funnels]].

- `funnelName` stays the same for every step of that funnel. The method limits the experience to 10 unique funnel names.
- `step` defaults to 1 and must be from 1 through 100. The same step from the same player in the same session is ignored. A nil session id makes a repeat ignored too.
- If a number is skipped, the steps between the last logged step and this one are marked completed.
- `stepName` is display only.
- One attempt keeps one session id. The funnel guide says a shop can use `HttpService:GenerateGUID()`. For a long item upgrade it says to build a key from the item. The printed example is only a hyphen, so this note does not fill in a format.
- Analytics keeps the 10 most recent unique session ids per player for that funnel. Reusing an id outside those 10 counts as a new session.
- Breakdowns use the player and the values from the first step of the session.
- Custom fields are on [[Analytics Custom Fields]]. The call is server-only in a published game. See [[Analytics Event Limits]].

## Links
[[Analytics and Growth]] | [[Analytics Funnels]] | [[Recurring Funnels]] | [[LogOnboardingFunnelStepEvent]] | [[Analytics Event Limits]] | [[HttpService]] | [[Roblox Wiki]]
