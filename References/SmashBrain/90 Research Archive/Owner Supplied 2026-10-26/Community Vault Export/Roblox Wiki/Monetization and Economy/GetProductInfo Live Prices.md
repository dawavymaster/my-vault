> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GetProductInfo Live Prices

Show the price Roblox returns for that player. A hard-coded label is wrong once regional pricing, Plus, or a test price moves it.

> [!warning] Checked 2026-10-22
> [MarketplaceService](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService). `GetProductInfo` is deprecated and superseded by `GetProductInfoAsync`. The pass prompt parameter still names the old call for `TargetId`. See PromptGamePassPurchase.

- `GetProductInfoAsync(id, infoType)` yields. A missing id throws. `InfoType.GamePass` is a pass, `Product` is a developer product, and `Asset` is a catalog item.
- The dictionary can include `PriceInRobux`, `Name`, `Description`, `IconImageAssetId`, and `TargetId`. Not every key is present for every product type. `PriceDiscountDetails` is where a Plus discount shows up.
- `TargetId` is described as the id of the product or asset. The pass prompt still tells you to read that key from the deprecated call.

```lua
local ok, info = pcall(function()
	return MarketplaceService:GetProductInfoAsync(VIP_ID, Enum.InfoType.GamePass)
end)
if ok and info.PriceInRobux then
	label.Text = info.PriceInRobux .. " R$"
end
```

## Links
PromptGamePassPurchase · PromptProductPurchase · [[Game Passes]] · [[Developer Products]] · [[Roblox Plus]] · [[Managed Pricing]] · MarketplaceService · [[Monetization and Economy]]
