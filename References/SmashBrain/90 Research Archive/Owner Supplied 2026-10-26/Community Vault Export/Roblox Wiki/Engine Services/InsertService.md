> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# InsertService

InsertService loads assets (models, meshes, accessories) from the website into a running game by asset id.

- `LoadAsset(assetId)` yields and returns a Model. Wrap it in `pcall`. It can load an asset the experience creator owns, an asset the owner shared, an asset Roblox owns, or a benign open-use type such as a shirt, pants, or an avatar accessory. Checked 2026-10-22 on [InsertService](https://create.roblox.com/docs/reference/engine/classes/InsertService).
- Free Creator Store models do not pass that check. Use `AssetService:LoadAssetAsync` and turn on Allow Loading Third Party Assets. See [[AssetService]].
- Do not load API keys through this service. Use `HttpService:GetSecret`.
- `GetLatestAssetVersionAsync` plus `LoadAssetVersion` loads the latest version of an asset the place creator made, even if it changes while servers are running.
- `GetFreeModels` and `GetFreeDecals` are deprecated. The Async versions still exist.
- Plugins use `DataModel:GetObjects`.

```lua
local IS = game:GetService("InsertService")
local ok, model = pcall(IS.LoadAsset, IS, EVENT_MAP_ID)
if ok then model.Parent = workspace end
```

## Links
[[Engine Services]] - [[AssetService]] - [[Script Capabilities]] - ServerStorage - [[Live Events and Updates]] - [[MeshParts]] - [[Roblox Wiki]]
