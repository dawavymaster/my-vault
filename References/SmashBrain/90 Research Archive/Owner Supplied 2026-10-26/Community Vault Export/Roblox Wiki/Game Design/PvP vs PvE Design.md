> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# PvP vs PvE Design
PvP (player versus player) creates competition and stories; PvE (player versus environment) gives reliable, solo-friendly progress. Most successful Roblox games lean PvE with optional PvP.

- **PvP strengths:** endless content from other players, status, streamable moments. Weaknesses: new players get crushed, toxicity, exploit target.
- **PvE strengths:** predictable pacing, kid-friendly, easier to balance. Weaknesses: content runs out; needs live-ops.
- **How to use:** keep PvP opt-in (arenas, toggles, safe zones at spawn). Match by power or level where possible. Use separate stats for PvP so pay-to-win items do not dominate.
- **Gotchas:** forced PvP in a simulator kills retention for younger players. Spawn camping needs spawn protection (ForceField for a few seconds).

```lua
local ff = Instance.new("ForceField"); ff.Parent = char
task.delay(5, function() ff:Destroy() end)
```

## Links
[[Game Design]] · [[Battlegrounds Fighting Genre]] · [[Shooter Genre]] · [[Boss Fight Design]] · [[Difficulty Curves]] · [[Brainrot and Steal-a Trend]] · [[Exploits and Cheaters]] · [[Roblox Wiki]]
