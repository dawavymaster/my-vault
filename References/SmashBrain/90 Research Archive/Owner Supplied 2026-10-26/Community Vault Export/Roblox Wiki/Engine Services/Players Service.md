> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Players Service

The Players service holds one `Player` object per connected user and fires the join/leave events every game is built around.

- Events: `PlayerAdded`, `PlayerRemoving`; per player `CharacterAdded`, `CharacterRemoving`. `CharacterAdded` fires before the character is parented to `Workspace`. Clothes can arrive later. See [[Character Spawn Order]].
- `Players.LocalPlayer` exists only on the client.
- Lookups: `GetPlayers()`, `GetPlayerByUserId(id)`, `GetPlayerFromCharacter(model)`, `GetNameFromUserIdAsync`, `GetUserIdFromNameAsync`. Online friends are [[Player Friends]], not a method on this service.
- Outfits: [[HumanoidDescription]] via `GetHumanoidDescriptionFromUserIdAsync`. `CreateHumanoidModelFromDescriptionAsync` needs the description and a rig type. See [[Apply Humanoid Description]].
- Settings: `CharacterAutoLoads`, `RespawnTime`, `MaxPlayers` (read-only, set in game settings). With `CharacterAutoLoads` false, StarterGui does not copy into `PlayerGui` until `LoadCharacterAsync()`. See [[ScreenGuis]].
- Gotcha: a player can join before your script connects `PlayerAdded`. Loop `GetPlayers()` once at startup too.
- Load data in `PlayerAdded`, save in `PlayerRemoving` and [[BindToClose and Server Shutdown]].
- Always key saves by `player.UserId`, never by name (names can change).

```lua
local function onJoin(p) --[[ load data, make leaderstats ]] end
Players.PlayerAdded:Connect(onJoin)
for _, p in Players:GetPlayers() do task.spawn(onJoin, p) end
```

## Links
[[Engine Services]] - [[Character Spawn Order]] - [[Player Friends]] - [[ScreenGuis]] - [[Leaderstats Convention]] - DataStoreService - [[GetUserThumbnailAsync]] - StarterPlayer - GroupService - [[Client-Server Model]] - [[Roblox Wiki]]
