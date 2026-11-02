> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-player-movement
---
# Extras - Player Movement

Added on top of the Drive notes in [[skill_player_movement]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** sprint must be checked on the server if speed matters for gameplay. Exploiters can set their own WalkSpeed, so the server should check the distance moved per second.
- **Gap filled:** bind keys with `ContextActionService` so the same action gets a touch button on mobile.

## Original Luau example
```lua
-- LocalScript: sprint with mobile button
local CAS = game:GetService("ContextActionService")
local hum = game.Players.LocalPlayer.Character:WaitForChild("Humanoid")
CAS:BindAction("Sprint", function(_, state)
	hum.WalkSpeed = (state == Enum.UserInputState.Begin) and 24 or 16
	return Enum.ContextActionResult.Sink
end, true, Enum.KeyCode.LeftShift, Enum.KeyCode.ButtonL3)
```

## Links
Drive hub: [[skill_player_movement]] · Second Brain: Skill - Player Movement and Character Controllers · Second Brain Home · Index: [[Drive Import Home]]
