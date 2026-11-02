> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-animation
---
# Extras - Animation

Added on top of the Drive notes in [[skill_animation]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Checked:** "use `Animator:LoadAnimation`, never the old `Humanoid:LoadAnimation`" is correct. The Humanoid version is deprecated.
- **Gap filled:** load each track **once** and cache it. Loading again on every click leaks tracks and eventually hits the 256-track limit per Animator.
- **Gap filled:** use `track:GetMarkerReachedSignal("Hit")` for the moment damage happens instead of `task.wait(0.3)`, so timing survives speed changes.

## Original Luau example
```lua
-- LocalScript: cache tracks, fire on an animation marker
local animator = script.Parent:WaitForChild("Humanoid"):WaitForChild("Animator")
local cache = {}
local function track(anim: Animation)
	cache[anim] = cache[anim] or animator:LoadAnimation(anim)
	return cache[anim]
end
local swing = track(script:WaitForChild("Swing"))
swing:GetMarkerReachedSignal("Hit"):Connect(function()
	script.HitRemote:FireServer() -- server still checks range + cooldown
end)
swing:Play()
```

## Links
Drive hub: [[skill_animation]] · Second Brain: Skill - Animation · Second Brain Home · Index: [[Drive Import Home]]
