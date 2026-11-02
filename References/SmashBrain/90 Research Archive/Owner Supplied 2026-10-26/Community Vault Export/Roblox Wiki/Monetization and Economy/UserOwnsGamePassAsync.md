> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UserOwnsGamePassAsync

`MarketplaceService:UserOwnsGamePassAsync(userId, gamePassId)` returns true if the user owns a current [[Game Passes|pass]]. The id is the pass id, not an asset id. It works on the client and the server.

> [!success] Checked 2026-10-22
> [MarketplaceService](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService).

- It yields. Wrap it in `pcall`. A failed call is unknown, not "does not own."
- Results are cached. `PromptGamePassPurchaseFinished` updates that cache for the pass in the prompt.
- A pass bought on the website while the player stays in the same server can take several minutes to show up. The first time they enter a server after buying it, the call returns true.
- Spawn several checks with `task.spawn` and the engine batches them into fewer HTTP requests.
- Do not grant from a client result. See [[Purchase Granting Security]]. An old asset-id pass uses [[GamePassService]] instead, and that call does not see a new pass.

```lua
local ok, owns = pcall(function()
	return MarketplaceService:UserOwnsGamePassAsync(player.UserId, PASS_ID)
end)
if ok and owns then player:SetAttribute("VIP", true) end
```

## Links
[[Monetization and Economy]] [[Game Passes]] PromptGamePassPurchase [[GamePassService]] [[Purchase Granting Security]] MarketplaceService [[Players Service]] [[Roblox Wiki]]
