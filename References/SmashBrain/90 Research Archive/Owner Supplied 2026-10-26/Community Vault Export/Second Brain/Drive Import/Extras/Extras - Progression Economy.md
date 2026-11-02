> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-progression-economy
---
# Extras - Progression Economy

Added on top of the Drive notes in [[skill_progression_economy]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** price rule of thumb: a new player should afford the first upgrade in under 2 minutes, and each next tier should cost about 1.5–2.5× the last while income grows slower. Then check with the expected-value math in [[h_virtual_economy_balancing]].
- **Gap filled:** every currency needs **sinks** (upgrades, rebirth, cosmetics), or inflation makes rewards feel worthless.

## Original Luau example
```lua
-- Upgrade cost curve
local function upgradeCost(level: number): number
	return math.floor(25 * 1.8 ^ (level - 1))
end
for l = 1, 5 do print(l, upgradeCost(l)) end -- 25, 45, 81, 145, 262
```

## Links
Drive hub: [[skill_progression_economy]] · Second Brain: Skill - Monetization · Skill - Data Saving · Second Brain Home · Index: [[Drive Import Home]]
