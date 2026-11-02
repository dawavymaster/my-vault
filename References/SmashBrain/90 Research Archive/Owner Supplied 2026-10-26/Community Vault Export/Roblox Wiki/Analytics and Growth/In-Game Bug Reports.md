> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# In-Game Bug Reports

A simple bug report button lets players tell you what broke, with useful context attached automatically.

- **Flow**: client button opens a short form > [[RemoteEvents]] sends text to server > server rate-limits, filters, attaches context > stores or forwards (webhook, DataStoreService, MessagingService for live admins).
- **Auto context**: place version (`game.PlaceVersion`), server id (`game.JobId`), platform, player level, last error lines.
- **Server checks**: limit to a few reports per player per hour; cap length; never trust client-sent "context" for anything important ([[Server Authority]]).
- **Pair with**: [[Error Report and Developer Console Logs]], which catch script errors players never report.
- **Gotchas**: external webhooks via [[HttpService]] need HTTP enabled and a proxy for some services; don't leak user personal data. Thank reporters (a small cosmetic) to keep reports coming.

## Links
[[Analytics and Growth]] | [[Player Feedback Collection]] | [[Error Report and Developer Console Logs]] | [[Community Management]] | [[RemoteEvents]] | [[Roblox Wiki]]
