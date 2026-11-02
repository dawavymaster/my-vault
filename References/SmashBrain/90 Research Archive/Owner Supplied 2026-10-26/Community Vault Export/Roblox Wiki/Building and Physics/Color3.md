> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Color3

> [!success] Checked 2026-10-22
> [Color3](https://create.roblox.com/docs/reference/engine/datatypes/Color3).

`Color3.new` components should be 0 to 1. `fromRGB` components should be 0 to 255. The page says "should be" in that range. It does not say the value is clamped. A constructor written as `Color3.new(25, 27, 29)` is outside the `new` range. See [[Chat Window Configuration]].

`fromHSV` takes hue, saturation, and value, each 0 to 1. `:ToHSV()` is the inverse. The constructor list marks `Color3.toHSV` deprecated.

`fromHex` accepts three or six hex characters, ignores a leading `#`, and ignores case. `#FA0` is the same color as `#FFAA00`. `:ToHex()` returns six characters and does not add `#`.

`:Lerp` expects `alpha` from 0 to 1. `0` is this color and `1` is the target. The page does not say what an alpha outside that range does.

## Links
[[Luau math Library]] · [[Chat Window Configuration]] · [[Vector3 Math]] · [[Building and Physics]]
