> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - Custom Sprint and Stamina

**Use this for:** hold Shift (or a gamepad / touch button) to run, with a stamina bar that drains and refills.

## Steps
1. Put a **LocalScript** in `StarterPlayer > StarterCharacterScripts`. It re-runs on every respawn, so `script.Parent` is the character.
2. Bind the input with `ContextActionService:BindAction("Sprint", handler, true, Enum.KeyCode.LeftShift, Enum.KeyCode.ButtonL3)`. The `true` creates an on-screen touch button on phones.
3. In the handler, `Enum.UserInputState.Begin` = start wanting to sprint; `End` or `Cancel` = stop.
4. Every frame (`RunService.Heartbeat`, using `dt`): if sprinting **and moving** (`Humanoid.MoveDirection.Magnitude > 0`), drain stamina; otherwise regenerate.
5. Set `Humanoid.WalkSpeed` to the run or walk speed. Character movement is client-owned, so a client WalkSpeed change really moves you.
6. Show stamina in a bar (a Frame whose `Size` X scale = stamina / max). Tween it for polish ([[Guide - Tweening UI]]).
7. Clean up on `Humanoid.Died`: disconnect the loop and `UnbindAction("Sprint")`.

## Code (LocalScript in StarterCharacterScripts)
```lua
local ContextActionService = game:GetService("ContextActionService")
local RunService = game:GetService("RunService")

local character = script.Parent
local humanoid = character:WaitForChild("Humanoid")

local WALK, RUN = 16, 26
local MAX_STAMINA, DRAIN, REGEN = 100, 25, 15 -- per second
local stamina = MAX_STAMINA
local wantsSprint = false
local exhausted = false -- must let go after running dry

local function onSprint(_actionName, inputState)
	if inputState == Enum.UserInputState.Begin then
		wantsSprint = true
	elseif inputState == Enum.UserInputState.End or inputState == Enum.UserInputState.Cancel then
		wantsSprint = false
		exhausted = false
	end
	return Enum.ContextActionResult.Pass
end

ContextActionService:BindAction("Sprint", onSprint, true, Enum.KeyCode.LeftShift, Enum.KeyCode.ButtonL3)
ContextActionService:SetTitle("Sprint", "Run")

local loop = RunService.Heartbeat:Connect(function(dt)
	local moving = humanoid.MoveDirection.Magnitude > 0
	local sprinting = wantsSprint and moving and not exhausted
	if sprinting then
		stamina = math.max(stamina - DRAIN * dt, 0)
		if stamina == 0 then exhausted = true end
	else
		stamina = math.min(stamina + REGEN * dt, MAX_STAMINA)
	end
	humanoid.WalkSpeed = if sprinting then RUN else WALK
	character:SetAttribute("Stamina", stamina) -- local-only; your UI script reads it
end)

humanoid.Died:Connect(function()
	loop:Disconnect()
	ContextActionService:UnbindAction("Sprint")
end)
```

## Gotchas
- **LeftShift is also Shift Lock.** If shift lock is enabled the key does both. Either turn off `StarterPlayer.EnableMouseLockOption` or use `LeftControl`.
- Only drain while moving; otherwise standing still with Shift held empties the bar.
- Attributes set on the client **don't replicate** to the server. That's fine for a local UI bar; it's not for gameplay checks.
- Exploiters can set any WalkSpeed on their own client. Don't trust it: on the server, compare how far the HumanoidRootPart moved each second with your max RUN speed (plus some slack for lag and knockback) ([[Guide - RemoteEvent Security and Server Validation]]).
- Other scripts that change WalkSpeed (slow debuffs, emotes) will fight this loop. Keep one owner of WalkSpeed and feed it modifiers.
- Want the newer input setup? An `InputAction` named e.g. `CharacterSprint` with keyboard/gamepad/touch `InputBinding`s does the same binding without code; see [[Guide - Mobile and Console Input]].

## Official / source docs
- https://create.roblox.com/docs/reference/engine/classes/ContextActionService
- https://create.roblox.com/docs/reference/engine/classes/Humanoid
- https://create.roblox.com/docs/input/input-action-system

## Related notes
- [[Guide - Mobile and Console Input]]
- [[Guide - Tweening UI]]
- [[Guide - RemoteEvent Security and Server Validation]]

## Skills
- Skill - Player Movement and Character Controllers
- Skill - Scripting (Luau)
- Skill - UI and GUI

## In my existing vault
- Movement
- Humanoid Basics
- Instance Attributes

Back to Second Brain Home
