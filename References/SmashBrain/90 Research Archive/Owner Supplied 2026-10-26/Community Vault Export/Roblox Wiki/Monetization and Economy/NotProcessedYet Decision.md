> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# NotProcessedYet Decision

`Enum.ProductPurchaseDecision.NotProcessedYet` tells Roblox the grant didn't finish, so the receipt should be retried later.

- Return it when: the player is no longer in the server, the DataStore save failed, the profile isn't loaded yet, or the product ID is unknown.
- Roblox will call ProcessReceipt again later, typically when the player next joins a server of the experience.
- The player has already been charged; until you grant, they paid for nothing. Fix failures fast.
- Never return `PurchaseGranted` "optimistically" before saving; a crash then loses the purchase for good.
- Pair with [[ProcessReceipt Idempotency]] so retries never double-grant.
- Gotcha: an error thrown inside the callback is treated like not processed, but log it so you notice ([[Revenue Analytics]]).

## Links
[[Monetization and Economy]] ProcessReceipt [[ProcessReceipt Idempotency]] [[Receipt Handling with DataStores]] [[Refunds and Chargebacks]] DataStoreService [[Roblox Wiki]]
