> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Pet Equip and Fuse Systems
Equip systems let players choose which owned pets are active (giving boosts); fuse or craft systems combine duplicate or weak pets into a stronger one, turning spare hatches into progress.

- **Equip:** limited slots (often 3 at start, more from passes or rebirths). "Equip Best" auto-picks highest power. Total boost = sum or product of equipped pets.
- **Fuse/craft:** e.g. 5 identical pets -> Golden version; 5 golden -> Rainbow. Each step a fixed multiplier. Fusing consumes items, so confirm first.
- **How to use:** handle equip/fuse via RemoteFunctions validated on the server (ownership by unique id, not locked, not in a trade).
- **Gotchas:** "Equip Best" must break ties consistently. Deleting pets in bulk needs a lock toggle to protect favourites. Fused pets should be visibly different (colour/shine).

```lua
table.sort(pets, function(a,b) return a.power > b.power end)
for i=1, slots do equip(pets[i].uid) end
```

## Links
[[Game Design]] · [[Pet Collection Genre]] · [[Eggs and Gacha]] · [[Inventory Design]] · [[Mutations and Modifiers]] · [[Upgrade Trees]] · [[RemoteFunctions]] · [[Roblox Wiki]]
