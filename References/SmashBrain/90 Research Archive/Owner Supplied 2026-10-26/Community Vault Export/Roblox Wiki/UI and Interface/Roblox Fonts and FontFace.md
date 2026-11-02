> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roblox Fonts and FontFace

Text objects pick their typeface through `FontFace`, a `Font` datatype holding family, weight and style; the older `Font` enum property still works but offers fewer options.

- **Font datatype:** `Font.new` takes a family Content string (`rbxasset://` or `rbxassetid://`), then weight and style. Defaults are `Regular` and `Normal`. `Font.fromName` allows letters, digits, `_`, and `-`, and rejects spaces. `Font.fromEnum` throws on `Enum.Font.Unknown`. `Font.fromId` takes the asset number. Checked 2026-10-22 on [Font](https://create.roblox.com/docs/reference/engine/datatypes/Font).
- **Bold:** setting `Bold` true forces weight `Bold`. A weight of `SemiBold` or thicker sets `Bold` true.
- **Weights:** `Enum.FontWeight` from Thin to Heavy (only where the family ships that weight).
- **Builder Sans:** Roblox's own UI family, clean and readable, with many weights. A safe default for body text and menus.
- **Fredoka One:** the rounded, chunky font used by a huge share of simulators for titles and numbers; pair with a black UIStroke.
- **Other popular picks:** Gotham-style "Montserrat", "Luckiest Guy" for cartoon titles, "Press Start 2P" for retro.
- **Gotchas:**
  - Use two fonts at most: one display font for titles and numbers, one readable font for body text ([[UI Icon Style Consistency]]).
  - Decorative fonts hurt readability at small sizes ([[UI Accessibility]]).
  - Not every font covers every script (e.g. CJK, Arabic); Roblox falls back automatically, which can look inconsistent ([[Localization-Friendly UI]]).

```lua
label.FontFace = Font.new("rbxasset://fonts/families/BuilderSans.json", Enum.FontWeight.Bold)
title.FontFace = Font.fromEnum(Enum.Font.FredokaOne)
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[TextLabel and TextButton]] · [[RichText]] · UIStroke · [[UI Accessibility]] · [[Localization-Friendly UI]]
