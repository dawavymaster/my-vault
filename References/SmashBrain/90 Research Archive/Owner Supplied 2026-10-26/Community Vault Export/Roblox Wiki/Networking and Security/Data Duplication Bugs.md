> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Data Duplication Bugs

A dupe is any bug that lets an item or currency exist twice. In trading games, dupes can wreck the economy in hours.

- **Save races**: two servers both hold the data. Fix with [[DataStore Session Locking]].
- **Rejoin timing**: give item, player leaves before save, data rolls back but the item was already traded to someone else.
- **Yield gaps**: code checks "has item", yields (DataStore call, `task.wait`), then removes it; a second request slips in between. Do check-and-remove without yielding.
- **Double receipts**: granting a Developer Product twice. Track `PurchaseId`, see [[Server-Side Purchase Validation]].
- Give every valuable item a unique ID (GUID via `HttpService:GenerateGUID`) so duplicates are detectable.
- Log item creation and transfer to trace dupes later.

## Links
[[Networking and Security]] · [[Trading Dupe Exploits]] · [[DataStore Session Locking]] · [[Secure Currency Handling]] · DataStoreService · [[HttpService]] · [[Roblox Wiki]]
