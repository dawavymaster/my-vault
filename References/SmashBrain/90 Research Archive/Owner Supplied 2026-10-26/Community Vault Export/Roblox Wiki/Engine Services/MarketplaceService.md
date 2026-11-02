> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MarketplaceService

MarketplaceService handles everything Robux: prompting purchases of game passes, developer products, Premium and avatar items, and checking ownership.

- Prompts (client or server): `PromptGamePassPurchase(player, id)`, `PromptProductPurchase(player, id)`, `PromptPremiumPurchase(player)`, `PromptPurchase(player, assetId)`.
- Ownership: `UserOwnsGamePassAsync(userId, passId)` (cached; check on join and also listen to `PromptGamePassPurchaseFinished`).
- Developer products must be granted in the `ProcessReceipt` callback on the server (ProcessReceipt).
- Info: `GetProductInfo` is superseded by `GetProductInfoAsync`. Product lists still use `GetDeveloperProductsAsync`. The product prompt is not the grant. See PromptProductPurchase.
- Never trust the client to say it bought something; grant only from server-side callbacks.
- Purchases cannot be tested with real Robux in Studio; Studio simulates them.

```lua
local MPS = game:GetService("MarketplaceService")
if MPS:UserOwnsGamePassAsync(player.UserId, VIP_PASS) then giveVip(player) end
MPS:PromptProductPurchase(player, COINS_1000)
```

## Links
[[Engine Services]] - PromptProductPurchase - [[Game Passes]] - [[Developer Products]] - ProcessReceipt - [[Premium Payouts]] - PolicyService - Monetization - [[Roblox Wiki]]
