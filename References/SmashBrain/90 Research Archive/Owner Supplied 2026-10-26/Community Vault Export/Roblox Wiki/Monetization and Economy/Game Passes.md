> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Game Passes

A Game Pass is a one-time Robux purchase that permanently unlocks something in one experience (VIP, 2x coins, extra slots).

- Created in the Creator Dashboard under the experience's Monetization > Passes; you set the price there and can change it later.
- Ownership belongs to the user forever and survives across servers; you don't need to save it in a DataStore.
- Check ownership with [[UserOwnsGamePassAsync]] on join. The id is the pass id, not an old asset id. Sell it with PromptGamePassPurchase.
- Grant the perk from a server `PromptGamePassPurchaseFinished`. That event also refreshes the ownership cache. A client listener is not the grant. See [[GamePassService]] for the old asset-id API.
- Creator gets about 70% of the price (see [[Creator Revenue Share]]).
- Good passes: permanent multipliers, cosmetics, convenience ([[Boosts and Time Savers]]). Avoid pure power walls ([[Cosmetics vs Pay-to-Win]]).
- For repeatable purchases (currency, revives) use [[Developer Products]] instead.

```lua
local owns = MarketplaceService:UserOwnsGamePassAsync(player.UserId, VIP_ID)
```

## Links
[[Monetization and Economy]] [[Developer Products]] [[UserOwnsGamePassAsync]] PromptGamePassPurchase [[Pricing Psychology]] MarketplaceService [[Server Authority]] [[Roblox Wiki]]
