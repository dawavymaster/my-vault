> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UI Icon Style Consistency

A game's UI reads as polished when every icon, button and panel shares one visual style, and as cheap when icons come from five different packs.

- **Pick one style:** e.g. chunky cartoon with a thick dark outline and soft shading, or flat single-colour glyphs. Never mix outline and filled, or 3D-rendered and flat, in one bar.
- **Shared rules:** same canvas size (e.g. 256 px), same padding inside the canvas, same outline width, same light direction, same corner radius on buttons (UICorner).
- **Icon packs:** buy or make one coherent pack; Creator Store packs are fine if you stick to one. Upload white glyphs and tint with `ImageColor3` for variants ([[ImageLabel and ImageButton]]).
- **Sprite sheet:** pack icons into one atlas for fewer loads.
- **Design tokens:** keep colours, radii, stroke widths and fonts in one [[ModuleScripts]] style table so code-built UI matches Studio-built UI.
- **Match the marketing:** in-game icons and the game's Thumbnails and Icons should feel like the same product.

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[ImageLabel and ImageButton]] · [[Image ScaleType and 9-Slice]] · [[Roblox Fonts and FontFace]] · Thumbnails and Icons · [[Colourblind-Friendly UI]]
