> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Product Prompt

> [!warning] Checked 2026-10-22
> [PromptProductPurchase](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#PromptProductPurchase) and [PromptProductPurchaseFinished](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#PromptProductPurchaseFinished). Pass ownership stays on [[Game Pass Ownership]].

`PromptProductPurchase(player, productId)` prompts that player to buy the developer product with that `productId`. It returns nothing. Security is `None`. Thread safety is `Unsafe`. The capability is `PromptExternalPurchase`. The method page does not say the call yields. It does not name which side can call it. The sample reads `Players.LocalPlayer` and calls the method from that script.

`equipIfPurchased` defaults to `true` and is ignored. `currencyType` defaults to `Default` and is ignored. The page publishes no price.

`PromptProductPurchaseFinished` fires when the developer-product prompt closes. The examples are Cancel, and OK on a success or error message. The event passes `userId`, `productId`, and `isPurchased`. The page names that boolean `isPurchased`. It does not name `wasPurchased`. `userId` is the `Player.UserId` of the player who received the prompt, not a `Player` reference. `productId` is the developer product shown in the prompt, not an asset id.

`isPurchased` true means the user pressed OK. False means Cancel, or the prompt errored. The same event says the firing does not mean the user successfully purchased the item, and says not to use `isPurchased` to process the purchase. A purchase can still fail after the prompt closes, including when a Roblox system is offline or the product price has changed. Process the purchase from ProcessReceipt.

## Links

[[Game Pass Ownership]] · [[Game Pass Prompt]] · ProcessReceipt · [[Developer Products]] · PromptProductPurchase · MarketplaceService

Left flagged: true means the user pressed OK, and the opening includes OK on an error message, while false includes "the purchase prompt errored." The same event says firing does not mean the purchase succeeded.
