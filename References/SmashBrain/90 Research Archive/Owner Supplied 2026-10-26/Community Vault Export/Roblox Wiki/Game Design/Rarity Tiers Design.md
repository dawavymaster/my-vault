> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Rarity Tiers Design
Rarity tiers name and colour how rare an item is, so players instantly read value. A clean ladder of 5 to 8 tiers is easier to learn than dozens.

- **What it is:** e.g. Common (grey), Uncommon (green), Rare (blue), Epic (purple), Legendary (gold/orange), Mythic (red/pink), Secret (rainbow or black).
- **How to use:** each tier step roughly 3x to 10x rarer and noticeably stronger or flashier. Keep the same colours in every UI (hatch popup, inventory border, chat announce). Announce server-wide only for top tiers.
- **Gotchas:** tier inflation (adding "Ultra Secret Divine") cheapens older tiers; add variants (shiny, mutation) instead. Colour-blind players need a label or icon, not colour alone.
- **Data:** store rarity in a shared ModuleScript table so client UI and server rolls agree.

```lua
return { Common={w=600,c=Color3.fromRGB(170,170,170)},
  Rare={w=100,c=Color3.fromRGB(60,140,255)}, Legendary={w=5,c=Color3.fromRGB(255,170,0)} }
```

## Links
[[Game Design]] · [[Eggs and Gacha]] · [[Mutations and Modifiers]] · [[Collection Index Systems]] · [[Luck Multipliers]] · [[Pet Collection Genre]] · [[Roblox Wiki]]
