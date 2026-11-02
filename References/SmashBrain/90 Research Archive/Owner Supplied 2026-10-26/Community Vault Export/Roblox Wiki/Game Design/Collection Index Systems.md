> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Collection Index Systems
A collection index (pet index, seed book, "Pokedex") lists every item in the game, showing which the player has found. Completing sets grants rewards, giving reasons to chase commons as well as rares.

- **What it is:** a grid with silhouettes for undiscovered items and full art for found ones; per-world completion percent; rewards for 100%.
- **How to use:** store discovered ids as a set (`data.Index[id] = true`) separately from inventory, so trading or deleting a pet does not un-discover it. Reward milestones (25/50/100%) with permanent boosts or slots.
- **Gotchas:** rare or event-only items make 100% impossible later; keep them in a separate "limited" section. Show hints for unfound items (which egg, which weather).

```lua
local found = 0
for id in Catalog do if data.Index[id] then found += 1 end end
```

## Links
[[Game Design]] · [[Pet Collection Genre]] · [[Rarity Tiers Design]] · [[Mutations and Modifiers]] · [[Quests and Achievements]] · [[Inventory Design]] · [[Luau Tables]] · [[Roblox Wiki]]
