> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GamePassService

> [!warning] Legacy
> Checked 2026-10-22. [GamePassService](https://create.roblox.com/docs/reference/engine/classes/GamePassService). Use MarketplaceService for every new pass.

`GamePassService` only understands the old asset-id passes. `PlayerHasPass` does not work for a pass that only has a pass id, and its result can be cached.

| | Old asset id | Current pass id |
| --- | --- | --- |
| Ownership | `PlayerHasPass` | [[UserOwnsGamePassAsync]] |
| Prompt | `PromptPurchase` | PromptGamePassPurchase |
| Closed | `PromptPurchaseFinished` | `PromptGamePassPurchaseFinished` |

A new pass has a pass id and no separate asset id to prompt. `PlayerHasPass` wants that old asset id, not the pass id.

## Links
[[Game Passes]] · PromptGamePassPurchase · [[UserOwnsGamePassAsync]] · [[Marketplace Prompt Types]] · [[Monetization and Economy]]
