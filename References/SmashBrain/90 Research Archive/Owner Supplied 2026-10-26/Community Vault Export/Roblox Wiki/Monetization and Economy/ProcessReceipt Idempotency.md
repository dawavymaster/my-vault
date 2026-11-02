> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ProcessReceipt Idempotency

The same receipt can reach ProcessReceipt more than once, so granting must happen exactly once per `PurchaseId`.

- Why repeats happen: server crash after granting but before returning, DataStore failure, player rejoining, retries on another server.
- Fix: store processed `PurchaseId`s in the player's saved data (or a dedicated purchase-history DataStore key) in the same write as the reward.
- On each call: if the ID is already recorded, return `PurchaseGranted` without granting again.
- Keep the history bounded (for example the last ~50-100 IDs) so the profile doesn't grow forever.
- Session-locked profile libraries (ProfileStore and similar) make this easier because grant + record is one atomic save.
- Gotcha: an in-memory "seen" table alone is not enough; it is lost on server shutdown.

```lua
if data.receipts[info.PurchaseId] then
	return Enum.ProductPurchaseDecision.PurchaseGranted
end
```

## Links
[[Monetization and Economy]] ProcessReceipt [[PurchaseId and Receipt Info]] [[Receipt Handling with DataStores]] [[NotProcessedYet Decision]] DataStoreService [[Roblox Wiki]]
