> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-lighting-atmosphere
---
# Extras - Lighting Atmosphere

Added on top of the Drive notes in [[skill_lighting_atmosphere]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Checked:** the lighting notes use Future lighting values. Note that `Lighting.Technology` is set in Studio. Players on low graphics settings may see less, so test at a low quality level too.
- **Gap filled:** day/night with `Lighting.ClockTime` on the server, then everyone sees the same time.

## Original Luau example
```lua
-- Server: 10-minute day cycle
local Lighting = game:GetService("Lighting")
local DAY_SECONDS = 600
game:GetService("RunService").Heartbeat:Connect(function(dt)
	Lighting.ClockTime = (Lighting.ClockTime + dt * 24 / DAY_SECONDS) % 24
end)
```

## Links
Drive hub: [[skill_lighting_atmosphere]] · Second Brain: Skill - Map Building · Second Brain Home · Index: [[Drive Import Home]]
