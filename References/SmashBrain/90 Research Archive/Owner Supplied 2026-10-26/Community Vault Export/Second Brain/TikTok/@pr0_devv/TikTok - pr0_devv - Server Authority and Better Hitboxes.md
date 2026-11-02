> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Server Authority and Better Hitboxes"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7678725136031468803
source: https://www.tiktok.com/@pr0_devv/video/7678725136031468803
date: 2026-08-27
upload_time_utc: 2026-08-27T14:55:22Z
duration_seconds: 58
views: 78200
likes: 5182
comments: 178
shares: 741
saves: 1613
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["coding", "competitive", "gamedev", "howtocode", "luau", "roblox", "robloxdev", "robloxfyp", "robloxstudio", "robloxstudiotips"]
video_id: "7678725136031468803"
transcript_language: "en"
quality: keep
quality_reason: "explains Roblox's new server authority model (AuthorityMode = Server, prediction, rollback) and why it stops speed and fly hacks"
---

# Server Authority and Better Hitboxes

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7678725136031468803) · 2026-08-27 · 0:58

**Stats (as reported by TikTok):** 78,200 views · 5,182 likes · 178 comments · 741 shares · 1,613 saves

![[pr0_devv-7678725136031468803-01.jpg|240]]

## Summary

An explainer on Roblox's server authority model, turned on by setting the Workspace's `AuthorityMode` to Server. In the legacy model, clients had network ownership of their characters and nearby parts, so the server trusted client movement (which allowed speed hacks and flying). In the new model, the server owns the simulation and only trusts inputs. Clients predict ahead to hide latency, and roll back and resimulate when the server's state disagrees. That gives fairer hitboxes for competitive and fighting games.

## Steps

1. Select Workspace → Properties → Server Authority → set `AuthorityMode` to Server.
2. Setting it to Server also sets NextGenerationReplication, PlayerScriptsUseInputActionSystem, SignalBehavior = Deferred, UseFixedSimulation and StreamingEnabled (per the docs).
3. Move gameplay input to the Input Action System (see [[TikTok - pr0_devv - Shift to Sprint with the Input Action System]]) so the server can process it.
4. Put shared simulation logic in a ModuleScript bound with `RunService:BindToSimulation`, and use `RunService:SetPredictionMode` for instances that need it.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Workspace.AuthorityMode`
- `Enum.AuthorityMode.Server`
- `RunService:BindToSimulation`
- `RunService:SetPredictionMode`
- `BasePart:SetNetworkOwner`
- `InputAction`

## Gotchas

- `AuthorityMode` is a Studio property (RobloxScriptSecurity), so you can't toggle it from a game script.
- Deferred signals change when events fire. Older code that relies on immediate events may break.
- UserInputService-driven movement won't be authoritative. Use InputActions for anything the simulation reads.
- Mispredictions show up as snaps. Keep server-only logic out of predicted systems where you can.
- It's new, so check the [Server authority docs](https://create.roblox.com/docs/projects/server-authority) for current limits. Server-side validation of remotes is still needed.

## Example (original Luau, not the creator's code)

```lua
-- Even without server authority: a server-side hitbox check (never trust the client's hit claim)
local Players = game:GetService("Players")
local params = OverlapParams.new()
params.FilterType = Enum.RaycastFilterType.Exclude

local function serverSwing(attacker: Player)
	local char = attacker.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if not root then return end
	params.FilterDescendantsInstances = { char }
	local boxCFrame = root.CFrame * CFrame.new(0, 0, -3)
	local hitHumanoids = {}
	for _, part in workspace:GetPartBoundsInBox(boxCFrame, Vector3.new(5, 5, 5), params) do
		local hum = part.Parent:FindFirstChildOfClass("Humanoid")
		if hum and not hitHumanoids[hum] then
			hitHumanoids[hum] = true
			hum:TakeDamage(10)
		end
	end
end
```

## Caption

BETTER HITBOXES FOR ROBLOX? Server Authority Explained #roblox #robloxstudio #robloxdev #gamedev #coding #luau #robloxfyp #robloxstudiotips #howtocode #competitive

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` Roblox has officially released their new server authority model.
- `[0:04]` This feature can be enabled by setting the the workspace authority mode to server.
- `[0:08]` It promises fairer competitive gains with its rollback netcode,
- `[0:12]` client side prediction, and implicit anti-cheat.
- `[0:15]` The legacy system meant that clients had network ownership of their characters,
- `[0:19]` as well as nearby objects. This meant that the server trusted whatever your client did with
- `[0:24]` your character. This enabled easy cheats such as speed hack and flying.
- `[0:30]` However, in the new system, the server only trusts client inputs
- `[0:34]` and all network ownership is handled server side.
- `[0:37]` To avoid horrible lag, the clients predict what the game state will be
- `[0:41]` and simulate it on their end as the packets are sent.
- `[0:44]` Any mis predictions are corrected as the server's truth is received a few
- `[0:48]` milliseconds later, which is known as a rollback.
- `[0:52]` So what do you think of this feature?
- `[0:53]` Will you use it in your games and is this the revolution for Roblox fighting games?

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:08**

![[pr0_devv-7678725136031468803-01.jpg]]

**0:14**

![[pr0_devv-7678725136031468803-02.jpg]]

**0:20**

![[pr0_devv-7678725136031468803-03.jpg]]

**0:38**

![[pr0_devv-7678725136031468803-04.jpg]]

**0:44**

![[pr0_devv-7678725136031468803-05.jpg]]

**0:50**

![[pr0_devv-7678725136031468803-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - RemoteEvents in Two Minutes]]
- [[TikTok - pr0_devv - Shift to Sprint with the Input Action System]]

**Skill hubs:**

- Skill - Security and Anti-Exploit
- Skill - Networking and Client-Server
- Skill - Performance

**In the vault:**

- Server Authority Model
- Server Authority
- Server Authority Inputs
- Network Ownership of Parts
- Guide - Tools and Combat Hitboxes

**Other TikTok creators:** [[TikTok Creators]]
