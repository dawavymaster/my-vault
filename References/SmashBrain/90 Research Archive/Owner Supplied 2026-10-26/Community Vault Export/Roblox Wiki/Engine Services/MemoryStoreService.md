> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MemoryStoreService

> [!success] Checked 2026-10-22
> [MemoryStoreService](https://create.roblox.com/docs/reference/engine/classes/MemoryStoreService) and [memory stores](https://create.roblox.com/docs/cloud-services/memory-stores).

MemoryStoreService is a fast, temporary store shared by every server of a published experience. Data expires, so it is for live state, not saves. Quotas and the expiration range are on [[MemoryStore Quotas]].

- Three structures: [[MemoryStore Sorted Maps]], [[MemoryStore Queues]], [[MemoryStore Hash Maps]]. The same name reaches the same structure from any place in the experience.
- `GetQueue(name, invisibilityTimeout?)` defaults that timeout to 30 seconds for reads through the returned instance. See [[MemoryStore Queues]].
- Calls yield and can fail. Wrap them in `pcall`. Call the service from the server. An unpublished place cannot use it.
- Studio storage is separate from live storage.
- Uses named on the guide: matchmaking queues, cross-server auctions, global leaderboards, shared inventories, and a cache in front of DataStoreService.

## Links
[[MemoryStore Sorted Maps]] · [[MemoryStore Queues]] · [[MemoryStore Hash Maps]] · [[MemoryStore Quotas]] · [[MemoryStore Partition Limits]] · MessagingService · TeleportService · [[Engine Services]]
