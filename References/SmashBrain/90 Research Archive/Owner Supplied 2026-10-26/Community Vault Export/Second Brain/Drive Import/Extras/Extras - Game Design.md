> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-game-design
---
# Extras - Game Design

Added on top of the Drive notes in [[skill_game_design]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Checked:** "every `while` loop needs a yield" is correct. Also: old Dungeon Life code uses `wait()`. Use `task.wait()` in new code, since `wait()` is deprecated and throttled.
- **Gap filled:** drive round loops from a **single server state value** (an attribute on ReplicatedStorage) so the UI just listens and never guesses.

## Original Luau example
```lua
-- Server: tiny round loop that clients can watch
local RS = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local function setState(s, t) RS:SetAttribute("RoundState", s); RS:SetAttribute("RoundEnds", os.time() + t) end
while true do
	setState("Intermission", 15); task.wait(15)
	if #Players:GetPlayers() >= 2 then
		setState("Playing", 120); task.wait(120)
		setState("Results", 8); task.wait(8)
	end
end
-- Client: RS:GetAttributeChangedSignal("RoundState"):Connect(updateUI)
```

## Links
Drive hub: [[skill_game_design]] · Second Brain: Skill - Game Design · Second Brain Home · Index: [[Drive Import Home]]
