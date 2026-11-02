> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GetUserThumbnailAsync

`Players:GetUserThumbnailAsync` returns an image URL of a user's avatar for use in ImageLabels, like leaderboards and friend lists.

- Signature: `Players:GetUserThumbnailAsync(userId, thumbnailType, thumbnailSize)` returns `(content, isReady)`.
- Types: `Enum.ThumbnailType.HeadShot`, `AvatarBust`, `AvatarThumbnail`.
- Sizes: e.g. `Enum.ThumbnailSize.Size48x48`, `Size150x150`, `Size420x420`.
- It yields and can fail; wrap in `pcall`.
- Shortcut without a call: set `Image = "rbxthumb://type=AvatarHeadShot&id=" .. userId .. "&w=150&h=150"`.
- Use for global leaderboards built on [[Ordered DataStores]].

```lua
local ok, img = pcall(Players.GetUserThumbnailAsync, Players,
  userId, Enum.ThumbnailType.HeadShot, Enum.ThumbnailSize.Size150x150)
if ok then imageLabel.Image = img end
```

## Links
[[Engine Services]] - [[Players Service]] - [[Ordered DataStores]] - [[ScreenGuis]] - [[AvatarEditorService]] - [[Roblox Wiki]]
