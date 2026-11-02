> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Error Report and Developer Console Logs

Two ways to see script errors: Creator Hub's Error Report aggregates errors from live servers and clients, and the Developer Console (F9) shows logs for the session you are in.

- **Error Report**: Creator Hub > your experience > Monitoring > Error Report. Lists top errors by count with message and script, trends over time.
- **Developer Console**: press F9 in game (or type `/console`). Tabs: Log (Client/Server), Memory, Network, Scripts, MicroProfiler. Server logs show only for users with edit permission.
- **Use**: after each update, sort by count and fix the top few; new spikes usually mean a regression.
- **Logging tips**: use `warn()` for expected problems, `error()` for real failures; include context (player, item id). `ScriptContext.Error` can catch errors for custom reports ([[In-Game Bug Reports]]).
- **Gotchas**: Studio errors don't appear in the Error Report. Errors in tight loops can flood logs and hurt performance ([[Performance Dashboard]]).

## Links
[[Analytics and Growth]] | [[Performance Dashboard]] | [[In-Game Bug Reports]] | [[Experience Launch Checklist]] | [[MicroProfiler]] | [[Roblox Studio]] | [[Roblox Wiki]]
