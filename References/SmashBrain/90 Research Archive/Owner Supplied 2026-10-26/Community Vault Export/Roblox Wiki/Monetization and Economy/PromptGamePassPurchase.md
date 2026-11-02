> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# PromptGamePassPurchase

`MarketplaceService:PromptGamePassPurchase(player, gamePassId)` opens Roblox's purchase dialog for a current [[Game Passes|pass]].

> [!success] Checked 2026-10-22
> [MarketplaceService](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService).

- `gamePassId` is the pass id. The parameter text still says it is the `TargetId` from `GetProductInfo` when `InfoType` is `GamePass`. The same class page marks `GetProductInfo` deprecated and superseded by `GetProductInfoAsync`, and that async dictionary also has a `TargetId` key. The prompt sentence was not updated. It is not the asset id and not a developer-product id. An old asset-id pass still uses `PromptPurchase`. See [[GamePassService]], [[Marketplace Prompt Types]], and [[GetProductInfo Live Prices]].
- Listen to `PromptGamePassPurchaseFinished` from a server script. On the server, `wasPurchased` is the final outcome. On a LocalScript, do not use that boolean for the grant.
- The same event updates the [[UserOwnsGamePassAsync]] cache.
- If the player already owns it, Roblox shows an "already owned" message. Hide the buy button for owners instead.
- Prompt from a button press, not from spawn. See [[Purchase Prompt UX]].

```lua
-- Server script. A LocalScript must not grant from this event.
MarketplaceService.PromptGamePassPurchaseFinished:Connect(function(plr, id, bought)
	if bought and id == VIP_ID then plr:SetAttribute("VIP", true) end
end)
```

## Links
[[Monetization and Economy]] [[Game Passes]] [[UserOwnsGamePassAsync]] [[GamePassService]] [[Marketplace Prompt Types]] [[MarketplaceService Purchase Events]] [[Purchase Prompt UX]] MarketplaceService [[Age Groups and Parental Controls]] [[Roblox Wiki]]
