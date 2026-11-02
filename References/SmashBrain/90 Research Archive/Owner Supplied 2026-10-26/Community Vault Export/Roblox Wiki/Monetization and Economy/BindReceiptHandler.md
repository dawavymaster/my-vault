> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BindReceiptHandler

> [!success] Checked 2026-10-22
> [MarketplaceService](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService).

`BindReceiptHandler(transactionType, handler)` is a different callback from ProcessReceipt. The developer-product callback still returns `Enum.ProductPurchaseDecision`. This one returns `Enum.ReceiptDecision`.

The class page shows two transfer types: `ReceiptType.RobuxTransferSender` and `ReceiptType.RobuxTransferReceiver`. If `GetPlayerByUserId` finds nobody, return `ReceiptDecision.NotProcessedYet` so the receipt is delivered again to a server where that player is present. Return `ReceiptDecision.Processed` after you handle it.

A persistent grant must `UpdateAsync` on `TransferRequestId`. The same receipt can be delivered to more than one server. Do not treat `Processed` as proof that no other server saw it.

## Links
ProcessReceipt · [[ProcessReceipt Idempotency]] · [[Robux Transfers in Experience]] · MarketplaceService · [[Monetization and Economy]]
