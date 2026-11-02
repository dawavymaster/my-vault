> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Recurring Funnels

> [!success] Checked 2026-10-22
> [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events). A recurring funnel is a flow a player can start again, logged with [[LogFunnelStepEvent]].

- Use one `funnelSessionId` for every step of one attempt, and a new id for the next attempt.
- A shop session can use `HttpService:GenerateGUID()`. An item upgrade that lasts longer than one play session can use a key built from that item. The guide's printed example is only a hyphen.
- Analytics stores the 10 most recent unique session ids per player for that funnel. An older id used again counts as a new session.
- Logging step 3 without step 1 marks steps 1 and 2 completed. The chart does not require the earlier call.
- A repeated step inside the same session is ignored by the funnel.
- The method allows 10 unique funnel names and steps 1 through 100. See [[Analytics Funnels]].

## Links
[[Analytics and Growth]] | [[Analytics Funnels]] | [[LogFunnelStepEvent]] | [[Onboarding Funnel]] | [[HttpService]] | [[Analytics Economy Events]] | [[Roblox Wiki]]
