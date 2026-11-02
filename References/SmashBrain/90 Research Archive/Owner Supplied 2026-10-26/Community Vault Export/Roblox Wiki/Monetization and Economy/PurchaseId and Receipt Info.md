> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# PurchaseId and Receipt Info

The receipt table passed to ProcessReceipt describes one developer product purchase; `PurchaseId` is its unique key.

- `PurchaseId` (string): unique per purchase; use it for [[ProcessReceipt Idempotency]].
- `PlayerId`: UserId of the buyer. Look the player up with `Players:GetPlayerByUserId`.
- `ProductId`: which [[Developer Products|Developer Product]] was bought; map it to a grant function.
- `PlaceIdWherePurchased`: the place where the prompt happened.
- `CurrencySpent` and `CurrencyType`: Robux paid (useful for [[Revenue Analytics]]).
- Gotcha: `PlayerId` is the buyer, not a gift recipient. For gifts, store the intended recipient yourself before prompting ([[Gifting Purchases]]).
- Gotcha: never trust a client-sent product ID for granting; only this server-side receipt counts.

```lua
local handlers = {
	[COINS_1000] = function(p) addCoins(p, 1000) end,
}
local grant = handlers[info.ProductId]
```

## Links
[[Monetization and Economy]] ProcessReceipt [[ProcessReceipt Idempotency]] [[Gifting Purchases]] [[Revenue Analytics]] [[Players Service]] [[Roblox Wiki]]
