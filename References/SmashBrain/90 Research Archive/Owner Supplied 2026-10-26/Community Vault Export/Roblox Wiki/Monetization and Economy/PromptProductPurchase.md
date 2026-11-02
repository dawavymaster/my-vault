> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# PromptProductPurchase

> [!success] Checked 2026-10-22
> [MarketplaceService](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService).

`PromptProductPurchase(player, productId)` opens the developer-product prompt. The third argument, `equipIfPurchased`, and the fourth, `currencyType`, are ignored.

`PromptProductPurchaseFinished` fires when the prompt closes, including Cancel and the OK on a success or error message. The class page says not to grant from that event. The purchase can still fail after the prompt closes. Grant only from ProcessReceipt. A Robux transfer uses [[BindReceiptHandler]] instead.

`GetProductInfo` is superseded by `GetProductInfoAsync`. A missing id throws.

## Links
MarketplaceService · [[Marketplace Prompt Types]] · ProcessReceipt · [[BindReceiptHandler]] · [[Developer Products]] · [[Monetization and Economy]]
