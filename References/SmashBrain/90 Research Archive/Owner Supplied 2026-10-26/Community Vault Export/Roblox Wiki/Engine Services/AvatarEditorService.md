> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# AvatarEditorService

> [!success] Checked 2026-10-22
> [AvatarEditorService](https://create.roblox.com/docs/reference/engine/classes/AvatarEditorService).

This service reads the catalog and the local player's inventory, and it prompts that player to save their platform avatar. It does not grant items. Buying stays on MarketplaceService. Applying a look inside the experience stays on [[Apply Humanoid Description]].

The prompt methods and the inventory reads name `Players.LocalPlayer`. The class page does not say whether the service replicates.

The current calls are the async ones. `SearchCatalog`, `GetItemDetails`, and `GetInventory` are deprecated.

- `SearchCatalogAsync(CatalogSearchParams)` returns `CatalogPages`. `SalesTypeFilter.TimedOptions` limits the search to items that can be owned for a limited time.
- `GetItemDetailsAsync(itemId, AvatarItemType)` adds `Owned` and `IsPurchasable` on top of the shared item record.
- `PromptAllowInventoryReadAccess` asks the local player. Permission does not last past the session. After they accept, `GetInventoryAsync`, `GetOutfitsAsync`, and `GetFavoriteAsync` are allowed. `PromptAllowInventoryReadAccessCompleted` can return only Success or PermissionDenied, because that prompt does not make a web request.
- `PromptSaveAvatar(description, rigType)` does not yield. The result is `PromptSaveAvatarCompleted`. Create, delete, and rename outfit prompts also do not yield. `PromptCreateOutfit` takes a description and a rig type. Its optional `outfitOptions` table must be empty or omitted.
- `GetOutfitsAsync` defaults both filters to `All`.

> [!warning] Doc conflict
> `GetHeadShapesAsync` says it requires the inventory prompt. The prompt method does not list that call.
> `PromptCreateOutfitCompleted` says it fires for `PromptSaveOutfit`. The method on this page is `PromptCreateOutfit`.
> `PromptUpdateOutfit` does not say whether it yields. The other outfit prompts say they do not.
> The `GetOutfitsAsync` sample uses `Id`, `Name`, and `IsEditable`. The field table under it uses `id`, `name`, and `isEditable`.

These endpoints share one experience budget of 100 requests per second, across every server: `GetItemDetailsAsync`, `GetBatchItemDetailsAsync`, `GetRecommendedAssetsAsync`, `GetRecommendedBundlesAsync`, `SearchCatalogAsync`, `PromptSetFavorite`, and `GetFavoriteAsync`. Past that, the call returns HTTP 429.

## Links
[[HumanoidDescription]] · [[Apply Humanoid Description]] · MarketplaceService · [[Players Service]] · [[Engine Services]]
