> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Bulk Purchase

> [!warning] Checked 2026-10-22
> [MarketplaceService](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService). There is no separate bulk-purchase guide. The method, the finished event, and the developer-product callback are on that class page. Prompt status names are on [MarketplaceBulkPurchasePromptStatus](https://create.roblox.com/docs/reference/engine/enums/MarketplaceBulkPurchasePromptStatus).

`PromptBulkPurchase(player, lineItems, options)` opens the prompt. It runs from a server script only. It sells avatar items by asset id or bundle id, and it does not work with non-avatar items. One prompt holds at most 20 items. The `options` dictionary is not available.

- A line item is `Type` (`MarketplaceProductType`), `Id` (string), and an optional `PurchaseOptions` array. Omitting that array prompts a permanent purchase. The array allows one entry. A second entry throws. `TimedOption` needs `Value` as seconds. `Permanent` is the standard purchase. Do not hardcode a duration. Read it from `GetProductInfoAsync`, `GetItemDetailsAsync`, `GetBatchItemDetailsAsync`, or `SearchCatalogAsync`.
- For a limited, original copies are prompted until they run out, regardless of price. Resale copies are prompted after that.
- `PromptBulkPurchaseFinished` fires when the prompt closes, including Cancel and the OK on a success or error message. The arguments are the player, a `MarketplaceBulkPurchasePromptStatus`, and a results dictionary. `Completed` means the user confirmed and the transaction was processed. `Aborted` means the user closed the prompt. `Error` means the user confirmed, but the transaction could not be sent to the backend.
- The results dictionary is `RobuxSpent` plus `Items`. Each item is `type`, `id`, and `status` (`MarketplaceItemPurchaseStatus`). The page says this event is not trusted. Check ownership with `PlayerOwnsAssetAsync` or `PlayerOwnsBundleAsync`.

`ProcessReceipt` still grants [[Developer Products]]. The callback says to use it over any other granting method, once, in one server script. Bulk purchase does not replace that. A bulk prompt cannot sell a developer product.

## Links

ProcessReceipt · [[BindReceiptHandler]] · [[Developer Products]] · PromptProductPurchase · MarketplaceService

Left flagged: the class description says [[BindReceiptHandler]] processes developer-product receipts instead of the single `ProcessReceipt` callback. The callback section still says to grant developer products from `ProcessReceipt` over any other method. `Completed` says the transaction was processed, and the same event says not to trust it. The client sample blurb says the prompt runs when the player joins. The sample is a `ClickDetector`.
