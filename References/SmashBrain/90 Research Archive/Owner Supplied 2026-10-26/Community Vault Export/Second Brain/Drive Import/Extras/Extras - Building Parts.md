> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-building-parts
---
# Extras - Building Parts

Added on top of the Drive notes in [[skill_building_parts]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** in a model, move it with `Model:PivotTo(cf)` and read it with `GetPivot()`. Setting `PrimaryPart.CFrame` is the older pattern and leaves unwelded parts behind.
- **Gap filled:** anchor static builds and turn off `CanTouch`/`CanQuery` on pure decoration. That's cheaper for physics and raycasts.
- **Tip:** CSG unions are fine for a few cut-outs. For many repeated pieces, use a MeshPart.

## Original Luau example
```lua
-- Place copies of a prop in a ring
local template = workspace.Props.Lamp
for i = 1, 12 do
	local a = math.rad(i * 30)
	local c = template:Clone()
	c:PivotTo(CFrame.new(math.cos(a) * 40, 0, math.sin(a) * 40) * CFrame.Angles(0, -a, 0))
	c.Parent = workspace.Props
end
```

## Links
Drive hub: [[skill_building_parts]] · Second Brain: Skill - Map Building · Skill - Studio Basics · Second Brain Home · Index: [[Drive Import Home]]
