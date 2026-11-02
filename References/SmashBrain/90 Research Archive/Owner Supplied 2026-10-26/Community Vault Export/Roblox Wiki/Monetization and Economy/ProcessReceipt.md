> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ProcessReceipt

`MarketplaceService.ProcessReceipt` is the server callback Roblox calls to let you grant a [[Developer Products|Developer Product]] purchase.

- Assign it once, in one server Script. A second assignment silently replaces the first.
- It receives a receipt table (see [[PurchaseId and Receipt Info]]) and must return an `Enum.ProductPurchaseDecision`.
- Return `PurchaseGranted` only after the reward is safely saved; otherwise return `NotProcessedYet` ([[NotProcessedYet Decision]]).
- Roblox retries unfinished receipts, so the handler must be idempotent ([[ProcessReceipt Idempotency]]). A Robux transfer uses [[BindReceiptHandler]] and `Enum.ReceiptDecision`, not this callback.
- If the player left, return `NotProcessedYet`; it will retry next session.
- Must not error or yield forever; use pcall around DataStore work.

```lua
MarketplaceService.ProcessReceipt = function(info)
	local player = Players:GetPlayerByUserId(info.PlayerId)
	if not player then return Enum.ProductPurchaseDecision.NotProcessedYet end
	local ok = grantAndSave(player, info) -- see Receipt Handling with DataStores
	return ok and Enum.ProductPurchaseDecision.PurchaseGranted
		or Enum.ProductPurchaseDecision.NotProcessedYet
end
```

## Links
[[Monetization and Economy]] [[Developer Products]] PromptProductPurchase [[ProcessReceipt Idempotency]] [[Receipt Handling with DataStores]] [[NotProcessedYet Decision]] MarketplaceService DataStoreService [[Roblox Wiki]]
