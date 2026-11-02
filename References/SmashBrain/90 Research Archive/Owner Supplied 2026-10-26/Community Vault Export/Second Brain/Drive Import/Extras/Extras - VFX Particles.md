> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-vfx-particles
---
# Extras - VFX Particles

Added on top of the Drive notes in [[skill_vfx_particles]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Checked:** "keep Rate low and use `:Emit(n)` for bursts" is correct and is the biggest VFX performance win.
- **Gap filled:** play one-shot effects on the **client** (the server tells clients where to play them) to save server bandwidth.

## Original Luau example
```lua
-- Client: burst an effect at a position, then clean up
local function burst(template: Attachment, pos: Vector3)
	local part = Instance.new("Part")
	part.Anchored, part.CanCollide, part.CanQuery, part.Transparency = true, false, false, 1
	part.Size, part.Position, part.Parent = Vector3.one, pos, workspace
	local fx = template:Clone(); fx.Parent = part
	for _, e in fx:GetChildren() do
		if e:IsA("ParticleEmitter") then e:Emit(e:GetAttribute("Count") or 20) end
	end
	game:GetService("Debris"):AddItem(part, 3)
end
```

## Links
Drive hub: [[skill_vfx_particles]] · Second Brain: Skill - VFX and Particles · Second Brain Home · Index: [[Drive Import Home]]
