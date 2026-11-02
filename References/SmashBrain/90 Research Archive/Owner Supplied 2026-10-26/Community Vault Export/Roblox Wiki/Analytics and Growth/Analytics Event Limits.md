> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Analytics Event Limits

> [!success] Checked 2026-10-22
> [Event types](https://create.roblox.com/docs/production/analytics/event-types). Economy, funnel, and custom events send only from the server, and only in a published game. Studio and the client do not send them.

- The shared request budget is 120 + 20 × current players per minute.
- Those limits reset daily. After the old events stop, new ones can send the next day.
- A charted event stays on the dashboard and rolls off 90 days after the last data for it arrived.
- Charts usually take 24 hours. View Events on the Economy, Funnel, or Custom page lists recent events before that.
- Log after the action succeeds. A purchase attempt that fails is not an economy event.

The funnel and economy caps are on [[Analytics Funnels]] and [[Analytics Economy Events]]. The 100 custom event names and the 8,000 field combinations stay on [[Analytics Custom Events]] and [[Analytics Custom Fields]].

## Links
[[Analytics and Growth]] | [[Analytics Funnels]] | [[Analytics Economy Events]] | [[Analytics Custom Events]] | [[Analytics Custom Fields]] | [[Roblox Wiki]]
