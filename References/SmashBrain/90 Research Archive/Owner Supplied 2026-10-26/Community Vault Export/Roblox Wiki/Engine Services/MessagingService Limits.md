> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MessagingService Limits

> [!warning] The class page says these can change
> Checked 2026-10-22. [MessagingService](https://create.roblox.com/docs/reference/engine/classes/MessagingService) and the [Open Cloud usage guide](https://create.roblox.com/docs/cloud/guides/usage-messaging). Both list the same table. Engine publishes and Open Cloud publishes share it.

| Limit | Maximum |
|---|---|
| Message | 1 KiB (the usage guide says 1,024 characters) |
| Topic | 80 characters. The class page also says a topic is at least 1 character. |
| Sends per server | 600 + 240 × players in that server, per minute |
| Receives per topic | 40 + 80 × number of servers, per minute |
| Receives for the whole experience | 400 + 200 × number of servers, per minute |
| Subscriptions per server | 20 + 8 × players in that server |
| Subscribe calls per server | 240 per minute |

A game with many servers can hit the receive caps before any one server hits its send cap. One hot topic is tighter than the experience-wide receive cap. Do not subscribe and unsubscribe in a loop. That spends the 240 subscribe calls.

## Links
MessagingService · [[Open Cloud DataStore and Messaging APIs]] · [[MemoryStore Quotas]] · [[Engine Services]]
