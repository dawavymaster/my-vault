> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# AssetService

AssetService works with assets at runtime: places of the experience, bundles, mesh creation and editable images and meshes.

- The service is not replicated. `LoadAssetAsync(assetId)` is the current loader. It returns a Model of the latest version. That Model is sandboxed with no script capabilities, so untrusted scripts inside it do not run until you grant a set you trust. See [[Script Capabilities]]. Checked 2026-10-22 on [AssetService](https://create.roblox.com/docs/reference/engine/classes/AssetService).
- `AllowInsertFreeAssets` is the Experience Settings switch Allow Loading Third Party Assets. It defaults to false. A script cannot read or write it. While it is false, `LoadAssetAsync` uses the same ownership rules as [[InsertService]]. While it is true, public free Creator Store assets can load too.
- `CreateMeshPartAsync(meshContent, options)` takes a Content value. The options table can set `CollisionFidelity`, `RenderFidelity`, and `FluidFidelity`. `MeshId` is read-only, so this is how a script makes a mesh without cloning one.
- `CreateEditableImage` and `CreateEditableMesh`, plus the Async forms that start from an asset, are the pixel and vertex editors.
- `PromptCreatePlatformContentAsync(player, object, assetType)` is the server publish prompt. The class page does not list `PromptCreateAssetAsync`.
- `CreatePlaceAsync(placeName, templatePlaceId, description)` clones a template whose place settings allow template copying, and returns the new PlaceId for TeleportService.

## Links
[[Engine Services]] - [[InsertService]] - [[Script Capabilities]] - [[MeshParts]] - TeleportService - [[AvatarEditorService]] - [[Roblox Wiki]]
