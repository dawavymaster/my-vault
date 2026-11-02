> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Receipt Handling with DataStores

Grant a developer product and record its `PurchaseId` in one DataStore write, then return `PurchaseGranted`.

- Pattern A (profile): with a session-locked profile, add the reward and the receipt ID to the profile, force or await a save, then return granted.
- Pattern B (UpdateAsync): one `UpdateAsync` on the player key that checks the receipt list, adds reward + ID, and returns the new data.
- Only return `PurchaseGranted` if the save call succeeded; else [[NotProcessedYet Decision]].
- Avoid `SetAsync` read-modify-write races; `UpdateAsync` is atomic per key.
- Respect request budgets; a purchase burst can hit limits, so retry with backoff.
- Gotcha: currency also cached in memory must be updated from the saved result, not separately.

```lua
local ok = pcall(function()
	store:UpdateAsync("p_"..info.PlayerId, function(d)
		d = d or {coins = 0, receipts = {}}
		if d.receipts[info.PurchaseId] then return d end
		d.coins += 1000
		d.receipts[info.PurchaseId] = true
		return d
	end)
end)
```

## Links
[[Monetization and Economy]] ProcessReceipt [[ProcessReceipt Idempotency]] [[PurchaseId and Receipt Info]] DataStoreService [[Server Authority]] [[Roblox Wiki]]
