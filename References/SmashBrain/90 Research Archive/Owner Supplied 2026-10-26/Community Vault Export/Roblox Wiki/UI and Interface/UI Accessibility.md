> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UI Accessibility

Accessible UI is readable, usable and understandable for players with low vision, colour blindness, motor difficulties or young reading levels, which on Roblox is a big share of players.

- **Contrast:** aim for about 4.5:1 between text and background (WCAG AA); outline text with UIStroke when it sits over the 3D world.
- **Text size:** body text not below about 14 px on phones; clamp with [[UITextSizeConstraint]]. Plain readable fonts for body ([[Roblox Fonts and FontFace]]).
- **Colour:** never use colour as the only signal; see [[Colourblind-Friendly UI]].
- **Motion:** honour `GuiService.ReducedMotionEnabled`; skip shakes and big zooms when it is on ([[Tweening UI]]).
- **Transparency:** `GuiService.PreferredTransparency` reflects the player's background-transparency setting; multiply your panel transparency by it.
- **Input:** big [[Touch Target Size]], full [[Gamepad UI Navigation]], no time-pressure-only interactions.
- **Words:** short, simple copy and icons next to labels help young and non-native readers ([[Localization-Friendly UI]]).

```lua
local GuiService = game:GetService("GuiService")
local reduce = GuiService.ReducedMotionEnabled
panel.BackgroundTransparency = 0.2 * GuiService.PreferredTransparency
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[Colourblind-Friendly UI]] · [[UITextSizeConstraint]] · [[Touch Target Size]] · [[Gamepad UI Navigation]] · [[Mobile UI Design]] · [[Age Groups and Parental Controls]]
