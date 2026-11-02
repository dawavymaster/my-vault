> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roblox Topbar

The topbar is the row of Roblox buttons along the top of the screen (Roblox menu, chat, leaderboard/backpack toggles, and others); games cannot remove it and must lay out around it.

- **Size:** there is no documented fixed height. A sample on the GuiService page prints 58 as one device's return value, not a spec. Read `GetGuiInset` or `TopbarInset` and listen for changes ([[GuiService Inset Queries]]).
- **Adding your own topbar buttons:** `ScreenInsets = TopbarSafeInsets` is only the free rectangle inside the top bar. It moves when Roblox shows or hides controls. See [[ScreenGui ScreenInsets]].
- **What you can hide:** the toggles for chat, player list, backpack via [[CoreGui and SetCoreGuiEnabled]]; the Roblox menu button always stays.
- **Gotchas:**
  - `TopbarTransparencyEnabled` and other old topbar SetCore options were removed or changed with the redesign; do not rely on legacy tutorials.
  - On phones the topbar collapses into fewer buttons, freeing a little room.
  - Keep critical HUD (currency) out from under the topbar strip.

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[GuiInset and Safe Areas]] · [[ScreenGui ScreenInsets]] · [[IgnoreGuiInset]] · [[CoreGui and SetCoreGuiEnabled]] · [[Simulator HUD Layout]]
