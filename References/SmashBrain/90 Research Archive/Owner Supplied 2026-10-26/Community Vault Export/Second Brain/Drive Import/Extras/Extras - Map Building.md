> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-map-building
---
# Extras - Map Building

Added on top of the Drive notes in [[skill_map_building]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** greybox first, then test the layout with real players before any art. Changing a greybox costs minutes, while changing a finished map costs days.
- **Gap filled:** turn on `Workspace.StreamingEnabled` for big maps. Client scripts must then use `WaitForChild` on far parts or check if they're streamed in.

## Original Luau example
```lua
-- LocalScript: safe access to a part that may stream out
local door = workspace:WaitForChild("Town"):WaitForChild("ShopDoor", 10)
if door then
	-- use door
end
```

## Links
Drive hub: [[skill_map_building]] · Second Brain: Skill - Map Building · Second Brain Home · Index: [[Drive Import Home]]
