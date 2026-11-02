> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Game Pass Prompt

> [!warning] Checked 2026-10-22
> [PromptGamePassPurchase](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#PromptGamePassPurchase) and [PromptGamePassPurchaseFinished](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#PromptGamePassPurchaseFinished). Avatar item prompts are [[Avatar Item Prompt]].

`PromptGamePassPurchase(player, gamePassId)` prompts that player to buy the pass. It returns nothing. Security is `None`. Thread safety is `Unsafe`. The capability is `PromptExternalPurchase`. The method page does not name which side can call it.

`gamePassId` is the `TargetId` returned by `GetProductInfo` when `InfoType` is `GamePass`. It is not the pass asset id and not its `ProductId`. The same class page marks `GetProductInfo` deprecated and superseded by `GetProductInfoAsync`. The prompt sentence still names `GetProductInfo`. `GetProductInfoAsync` includes a `TargetId` key, described as the id of the product or asset. The prompt page does not say to pass that async key. The page publishes no price.

`PromptGamePassPurchaseFinished(player, gamePassId, wasPurchased)` fires when the pass prompt closes. The examples are Cancel, and OK on a success or error message. `player` is the player who received the prompt. `gamePassId` is the pass id shown in the prompt, not an asset id.

`wasPurchased` true means the user pressed OK. False means Cancel, or the prompt errored. The same cell says the event updates the [[UserOwnsGamePassAsync]] cache to the current ownership state. It says to listen only from a server script. On the server, it says values such as `wasPurchased` reflect the final outcome of the purchase attempt. On a LocalScript, it says not to use those values for validation or game logic.

## Links

[[Avatar Item Prompt]] · [[UserOwnsGamePassAsync]] · [[GetProductInfo Live Prices]] · MarketplaceService · [[Game Passes]]

Left flagged: true means the user pressed OK, and the same cell says a server listener's value is the final outcome. The intro includes OK on an error message, while false includes "the purchase prompt errored." The event says to listen only on the server, and then describes a LocalScript listener.
