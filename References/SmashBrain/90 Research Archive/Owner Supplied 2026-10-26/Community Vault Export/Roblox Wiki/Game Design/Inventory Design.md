> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Inventory Design
Inventory design covers how players store, sort, find and manage items (pets, tools, seeds). In collection games the inventory is opened constantly, so it must be fast and clear on mobile.

- **What it is:** a grid of items with rarity borders, sort/filter, search, lock, multi-delete, equip toggles and a capacity counter.
- **Data:** store items as records with unique ids (`{uid, id, level, muts}`), or stack identical simple items by count. Stacking saves DataStore space; unique ids are needed for trading and mutations.
- **How to use:** sort by power by default; show equipped first. Use `UIGridLayout` inside a ScrollingFrame with `AutomaticCanvasSize`. Big touch targets (about 44px or more).
- **Gotchas:** thousands of item frames lag; reuse frames or paginate. Capacity limits drive pass sales but too low feels punishing. Data size grows; the per-key DataStore limit is about 4 MB.

```lua
local item = {uid = HttpService:GenerateGUID(false), id="Cat", lvl=1, muts={}}
```

## Links
[[Game Design]] · [[Pet Equip and Fuse Systems]] · [[Collection Index Systems]] · [[Pet Collection Genre]] · [[Mobile UI Design]] · [[UI Layouts]] · [[HttpService]] · [[Roblox Wiki]]
