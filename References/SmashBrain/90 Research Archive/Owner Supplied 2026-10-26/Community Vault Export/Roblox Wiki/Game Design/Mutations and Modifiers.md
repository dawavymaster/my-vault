> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Mutations and Modifiers
Mutations are random extra traits on an item (Golden, Shiny, Frozen, Rainbow) that multiply its value or power. They add a second roll on top of rarity, so even common items can become exciting.

- **What it is:** a modifier table with chance and multiplier; an item may hold zero, one or several modifiers. Sources: hatch roll, weather events, machines, crafting.
- **How to use:** store modifiers as a list on the item record; compute final value as `base * product(mult)`. Show the mutation with a visual (colour, particles, name prefix).
- **Gotchas:** stacking multiple multipliers explodes values; cap stacks or make them additive within a category. Visual particles on every mutated item lag; use them only on display and equipped items.

```lua
local Muts = { Golden={chance=0.02, mult=3}, Rainbow={chance=0.002, mult=10} }
local v = base
for _,m in item.muts do v *= Muts[m].mult end
```

## Links
[[Game Design]] · [[Rarity Tiers Design]] · [[Weather and World Events]] · [[Gardening and Farming Genre]] · [[Luck Multipliers]] · [[Pet Equip and Fuse Systems]] · [[Collection Index Systems]] · [[Roblox Wiki]]
