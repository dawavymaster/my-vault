> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Fixing an NPC Touch Trigger with Pathfinding"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7567680062376381718
source: https://www.tiktok.com/@pr0_devv/video/7567680062376381718
date: 2025-11-01
upload_time_utc: 2025-11-01T14:45:00Z
duration_seconds: 72
views: 1644
likes: 27
comments: 1
shares: 0
saves: 4
music: "Cozy Day (Lofi) - The Machinist Beats"
hashtags: ["coding", "lua", "npc", "robloxfyp", "robloxgamedev", "robloxstudio", "robloxstudiotutorial"]
video_id: "7567680062376381718"
transcript_language: "en"
quality: keep
quality_reason: "two real bug fixes: validate Touched hits belong to a player, and switch MoveTo to PathfindingService"
---

# Fixing an NPC Touch Trigger with Pathfinding

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7567680062376381718) · 2025-11-01 · 1:12

**Stats (as reported by TikTok):** 1,644 views · 27 likes · 1 comments · 0 shares · 4 saves

![[pr0_devv-7567680062376381718-01.jpg|240]]

## Summary

A follow-up that fixes two bugs viewers found in his NPC script. (1) Any part touching the trigger started the NPC, so he checks that the touching part belongs to a player's character with `Players:GetPlayerFromCharacter(hit.Parent)`. (2) The NPC got stuck on obstacles with a straight `Humanoid:MoveTo`, so he swaps to `PathfindingService` waypoints.

## Steps

1. In the `Touched` handler, `hit` is the part that touched. Its `Parent` is the character model if it's a player's body part.
2. Call `Players:GetPlayerFromCharacter(hit.Parent)` and return early if it gives nil (a random part, an NPC, a tool).
3. Replace a direct `MoveTo(target)` with `PathfindingService:CreatePath()`, then `path:ComputeAsync(start, goal)`.
4. If `path.Status` is Success, loop through `path:GetWaypoints()`, calling `humanoid:MoveTo(wp.Position)` and waiting on `MoveToFinished`. Jump on waypoints whose `Action` is Jump.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `BasePart.Touched`
- `Players:GetPlayerFromCharacter`
- `PathfindingService:CreatePath`
- `Path:ComputeAsync`
- `Path:GetWaypoints`
- `Path.Status`
- `Humanoid:MoveTo`
- `Humanoid.MoveToFinished`
- `Enum.PathWaypointAction`

## Gotchas

- Touched fires many times per contact, and also for accessories (hit.Parent is then an Accessory). Add a debounce, or use `FindFirstAncestorOfClass("Model")`.
- `ComputeAsync` can error, so wrap it in `pcall`. Check `path.Status` before using the waypoints.
- `Humanoid:MoveTo` gives up after about 8 seconds. Move to each waypoint in turn instead of one far target.
- Pass agent parameters (radius, height, CanJump) to `CreatePath` for big NPCs.

## Example (original Luau, not the creator's code)

```lua
local Players = game:GetService("Players")
local PathfindingService = game:GetService("PathfindingService")

local npc = workspace:WaitForChild("Guide")
local humanoid = npc:WaitForChild("Humanoid")
local trigger = workspace:WaitForChild("TalkPad")
local busy = false

local function walkTo(goal: Vector3)
	local path = PathfindingService:CreatePath({ AgentRadius = 2, AgentCanJump = true })
	local ok = pcall(function()
		path:ComputeAsync(npc.PrimaryPart.Position, goal)
	end)
	if not ok or path.Status ~= Enum.PathStatus.Success then return end
	for _, wp in path:GetWaypoints() do
		if wp.Action == Enum.PathWaypointAction.Jump then humanoid.Jump = true end
		humanoid:MoveTo(wp.Position)
		humanoid.MoveToFinished:Wait()
	end
end

trigger.Touched:Connect(function(hit)
	local player = Players:GetPlayerFromCharacter(hit.Parent)
	if not player or busy then return end
	busy = true
	walkTo(trigger.Position + Vector3.new(0, 0, 6))
	busy = false
end)
```

## Caption

Fixing my code! #robloxfyp #robloxstudio #robloxgamedev #robloxstudiotutorial #coding #lua #npc

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` Hello everyone.
- `[0:02]` I coded a viewer's request in a previous video, but some of you guys pointed out some errors.
- `[0:07]` So today, I'm going to fix them.
- `[0:10]` Let's begin.
- `[0:11]` Issue 1.
- `[0:12]` Any part is able to trigger the NPC movement.
- `[0:15]` We'll fix this by validating that whatever was touched belongs to a player object.
- `[0:22]` Hit refers to the part, which was touched.
- `[0:25]` If it is a player, then its parent will be its character.
- `[0:28]` If the character object, we can get the player object by calling this method.
- `[0:33]` Then, we just check if the player object exists.
- `[0:41]` And it's working.
- `[0:42]` Issue 2.
- `[0:50]` If there is something in the way of the NPC, it will get stuck.
- `[0:54]` To fix this we will use the pathfinding service.
- `[0:58]` If you don't understand any part of this code, leave a comment.
- `[1:03]` And it works.
- `[1:09]` As always, thanks for watching.
- `[1:12]` What should I make next?

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:02**

![[pr0_devv-7567680062376381718-01.jpg]]

**0:17**

![[pr0_devv-7567680062376381718-02.jpg]]

**0:33**

![[pr0_devv-7567680062376381718-03.jpg]]

**0:40**

![[pr0_devv-7567680062376381718-04.jpg]]

**0:56**

![[pr0_devv-7567680062376381718-05.jpg]]

**1:03**

![[pr0_devv-7567680062376381718-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - RemoteEvents in Two Minutes]]
- [[TikTok - pr0_devv - Random Weapon Spawner]]

**Skill hubs:**

- Skill - NPCs and AI
- Skill - Bug Fixing and Debugging
- Skill - Scripting (Luau)

**In the vault:**

- PathfindingService
- Guide - NPC Pathfinding Patrol and Chase
- k_pathfinding_follow_wrapper
- n_npc_pathfinding_state_rules

**Other TikTok creators:** [[TikTok Creators]]
