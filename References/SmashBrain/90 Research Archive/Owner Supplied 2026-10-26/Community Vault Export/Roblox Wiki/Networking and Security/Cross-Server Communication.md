> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Cross-Server Communication

Servers of the same experience can talk to each other through cloud services; remotes only work inside one server.

- MessagingService: publish/subscribe messages across servers (global announcements, shutdown notices, cross-server events). Not guaranteed delivery; small message size.
- [[MemoryStoreService]]: fast shared memory for matchmaking, live leaderboards, and trade boards. Structures: [[MemoryStore Queues]], [[MemoryStore Sorted Maps]], [[MemoryStore Hash Maps]].
- DataStoreService: persistent storage; slow and budgeted, not for real-time messaging.
- Validate everything received just like remotes if any part came from a player.
- Be careful: cross-server item transfers without locks cause [[Data Duplication Bugs]].

## Links
[[Networking and Security]] · MessagingService · [[MemoryStoreService]] · [[MemoryStore Queues]] · [[MemoryStore Sorted Maps]] · [[MemoryStore Hash Maps]] · DataStoreService · [[DataStore Session Locking]] · [[Server Regions]] · [[Roblox Wiki]]
