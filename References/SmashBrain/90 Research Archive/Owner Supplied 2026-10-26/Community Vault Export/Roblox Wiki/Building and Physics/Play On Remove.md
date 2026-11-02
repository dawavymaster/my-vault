> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Play On Remove

> [!success] Checked 2026-10-22
> [Sound.PlayOnRemove](https://create.roblox.com/docs/reference/engine/classes/Sound#PlayOnRemove). The page publishes no default. It saves. When true, removing the sound plays it. The page states no lifetime.

`PlayOnRemove` is a boolean. It is `ReadWrite`, security `None`, and it loads and saves. Thread safety is `ReadSafe`. The capability is `LegacySound`. The page publishes no true or false default.

When it is `true`, the `Sound` plays when it is removed from the experience by parenting the `Sound`, or one of its ancestors, to `nil`. The page says these all do that:

- `sound:Destroy()`
- `sound.Parent = nil`
- `sound.Parent.Parent = nil`

The page does not say how long that playback lasts. It does not describe `false` beyond the `true` case.

## Links
[[Sound Playback Speed]] · [[Sound Group]] · [[Sound Loaded]] · [[Sound Loop]] · [[Sound Content]] · [[Sound RollOff]] · [[Sound Objects and 3D Audio]] · [[Building and Physics]]
