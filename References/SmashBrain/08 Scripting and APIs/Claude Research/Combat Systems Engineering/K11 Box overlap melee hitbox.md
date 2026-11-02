---
title: K11 Box overlap melee hitbox
tags: [research, combat, hitbox, luau, pattern]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K11 Box overlap melee hitbox

**Purpose:** a complete server-side box-overlap hitbox for melee strikes, the pattern most battlegrounds-style games are reported to use, written so it plugs into the Smash move data.

## Mechanism

A box overlap hitbox places an invisible oriented box in front of the attacker at each server step of the move's active window, asks `GetPartBoundsInBox` which parts touch it, maps parts to character models, and resolves each new model once. Because the box is instantaneous, it is checked every step; because bounds queries over-report slightly, results are filtered to known fighters.

## Luau sketch (server)

```lua
--!strict
local RunService = game:GetService("RunService")

export type BoxSpec = { size: Vector3, forward: number, up: number }

-- Calls onHit(target) once per target while the window is open.
-- Returns a cancel function so a parry, death or stun can close the window early.
local function runBoxWindow(attacker: Model, spec: BoxSpec, duration: number,
	params: OverlapParams, onHit: (Model) -> boolean): () -> ()
	local root = attacker:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not root then return function() end end
	local seen: { [Model]: boolean } = {}
	local endsAt = workspace:GetServerTimeNow() + duration
	local conn: RBXScriptConnection
	local function stop() if conn then conn:Disconnect() end end
	conn = RunService.Heartbeat:Connect(function()
		if workspace:GetServerTimeNow() > endsAt or not root.Parent then stop() return end
		local cf = root.CFrame * CFrame.new(0, spec.up, -spec.forward)
		for _, part in workspace:GetPartBoundsInBox(cf, spec.size, params) do
			local model = part:FindFirstAncestorOfClass("Model")
			if model and model ~= attacker and not seen[model] and model:FindFirstChildOfClass("Humanoid") then
				seen[model] = true
				if onHit(model) then stop() return end -- single-target move stops at first hit
			end
		end
	end)
	return stop
end
```

Sizing for an R6 M1, as a starting point to test, not a rule: box 4 x 5 x 4.5 studs, centered 2.6 studs forward and 0.3 up, scaled by `GetScale()`. That roughly matches the export's 5.9-stud reach.

## Application to Smash Universe

- Use the box for abilities whose damage area is a visible volume in front of the hero (a shoulder charge, a shield bash); keep the math cone for M1 if the owner is happy with M1 feel.
- Read size, offset and duration from move data ([K57](K57%20Data-driven%20move%20definitions.md)) so the cue module and server share one number.
- Combine with line of sight: after the box, raycast from the attacker's chest to the target root with fighters excluded, so punches do not pass through walls.
- Add the rewind of [K22](K22%20Server%20rewind%20for%20melee.md) if testing shows high-ping attackers whiffing visible hits.

## Failure checklist
- Box evaluated once at a fixed delay (a strafing target escapes; the export notes the same lesson).
- No dedupe per activation, so a target is hit every frame.
- Box anchored to the root while the visible fist travels much further (visible promise broken).
- Connection never disconnected when the attacker dies.

## Sources
- [WorldRoot:GetPartBoundsInBox](https://create.roblox.com/docs/reference/engine/classes/WorldRoot): read description and parameters.
- [DevForum: what is the most ideal way for a melee system](https://devforum.roblox.com/t/what-is-the-most-ideal-way-for-a-melee-system/3915571) (lead: community preference for box bounds).
- Search-result summary of a third-party "combat system" skill page claiming battlegrounds games use GetPartBoundsInBox (lead only, not opened).
- Local export: the comment in `SpiderCombat.punch` about re-sampling during the swing.

## Evidence limits
Sizes are untested proposals. Heartbeat runs once per server frame; the frame rate was not measured.

## Next exercise
Implement the function in a throwaway place with two R6 dummies and a debug box ([K16](K16%20Hitbox%20debug%20visualizer.md)); confirm one hit per activation at walking and dashing speeds.

Related: [K Combat Systems Engineering](INDEX.md) · [K12 Swept melee hitboxes](K12%20Swept%20melee%20hitboxes.md) · [K14 Active windows and multi-hit rules](K14%20Active%20windows%20and%20multi-hit%20rules.md) · [K08 Spatial query reference for melee](K08%20Spatial%20query%20reference%20for%20melee.md)
