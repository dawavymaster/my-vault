> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Game Pass Ownership

> [!success] Checked 2026-10-22
> [UserOwnsGamePassAsync](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#UserOwnsGamePassAsync). The prompt finished event stays on [[Game Pass Prompt]].

`MarketplaceService:UserOwnsGamePassAsync(userId, gamePassId)` returns true when that user owns the pass. The page says the call yields. Security is `None`. Thread safety is `Unsafe`. The capability is `AssetRead`.

The page says you can call it on the client and on the server. `gamePassId` is the pass id, not an asset id. The signature types `userId` as `User`. The parameter text calls it the user's `UserId`.

The method text does not say the call throws, and it does not say a failed call should be treated as not owned. The sample wraps the call in `pcall` and counts the pass only when that call succeeds and returns true. It does not say a failure means the user does not own the pass.

Results are cached. The page does not publish a numeric cache duration. A pass bought outside the experience, while the player stays in the same session, can take several minutes to show up in that cache. The first time the user enters a server after buying the pass, the page says the call always returns true. `PromptGamePassPurchaseFinished` updates the cache to the latest ownership of that pass.

Calling it several times at once with `task.spawn` lets the engine batch those calls into fewer HTTP requests.

## Links

[[Game Pass Prompt]] · [[UserOwnsGamePassAsync]] · [[Game Passes]] · MarketplaceService
