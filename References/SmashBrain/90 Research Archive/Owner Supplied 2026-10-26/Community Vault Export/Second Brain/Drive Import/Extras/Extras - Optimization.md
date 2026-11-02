> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-optimization
---
# Extras - Optimization

Added on top of the Drive notes in [[skill_optimization]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Checked:** "don't do heavy work every Heartbeat; spread jobs with `task.wait()`; profile with the MicroProfiler" is correct.
- **Gap filled:** first find out *what* is slow. Open the Developer Console (F9) > Memory / ScriptProfiler before changing anything. The usual culprits are too many unanchored parts, lights with shadows, huge ParticleEmitter rates, and loops over `workspace:GetDescendants()`.

## Original Luau example
```lua
-- Process a big list without freezing the server
local function forEachSpread(list, perFrame, fn)
	for i, v in list do
		fn(v)
		if i % perFrame == 0 then task.wait() end
	end
end
forEachSpread(workspace.Trees:GetChildren(), 200, function(tree) tree:SetAttribute("Choppable", true) end)
```

## Links
Drive hub: [[skill_optimization]] · Second Brain: Skill - Performance · Second Brain Home · Index: [[Drive Import Home]]
