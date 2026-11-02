> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BrickColor

> [!success] Checked 2026-10-22
> [BrickColor](https://create.roblox.com/docs/reference/engine/datatypes/BrickColor).

A `BrickColor` is a named color from a fixed list. It is not a free Color3. `BrickColor.new` accepts the name, the number from that list, or three RGB values from 0 to 1. An RGB call still returns one of the named colors. `palette` uses the palette index. A value that cannot be resolved becomes the same color as `BrickColor.Gray()`, which is Medium stone grey, not the color named Grey.

`random()` picks from the 128-color palette. `Name`, `Number`, and `Color` are read-only. `r`, `g`, and `b` are that color's components from 0 to 1.

## Links
Color3 · [[NumberRange]] · [[Luau Language]]
