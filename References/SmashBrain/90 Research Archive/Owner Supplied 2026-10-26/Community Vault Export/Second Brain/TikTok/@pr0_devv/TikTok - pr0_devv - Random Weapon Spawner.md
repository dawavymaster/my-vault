> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Random Weapon Spawner"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7593000810347269398
source: https://www.tiktok.com/@pr0_devv/video/7593000810347269398
date: 2026-01-08
upload_time_utc: 2026-01-08T14:41:12Z
duration_seconds: 65
views: 5872
likes: 117
comments: 12
shares: 4
saves: 48
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["coding", "luau", "request", "robloxfyp", "robloxgamedev", "robloxstudio", "robloxstudiotutorial"]
video_id: "7593000810347269398"
transcript_language: "en"
quality: keep
quality_reason: "server-side timed random spawner: ServerStorage folder, Clone, PivotTo, configurable interval and points"
---

# Random Weapon Spawner

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7593000810347269398) · 2026-01-08 · 1:05

**Stats (as reported by TikTok):** 5,872 views · 117 likes · 12 comments · 4 shares · 48 saves

![[pr0_devv-7593000810347269398-01.jpg|240]]

## Summary

A viewer request: a server Script that clones a random Tool from a `Weapons` folder in ServerStorage at a spawn point on a timer. Each weapon must have its primary part set so it can be positioned with `PivotTo`.

## Steps

1. Make each weapon a Tool and set its primary part.
2. Put them in a folder `Weapons` in ServerStorage, which is server-only, so clients can't see or steal the templates.
3. Create a Script in ServerScriptService named WeaponSpawner.
4. Add config variables: the spawn interval and the spawn location(s).
5. Write `spawnWeapon(position)`: pick `weapons[math.random(1, #weapons)]`, `:Clone()` it, `:PivotTo()` it, and parent it to workspace.
6. Loop with `task.wait(interval)` and call it.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `ServerStorage`
- `Instance:GetChildren`
- `Instance:Clone`
- `PVInstance:PivotTo`
- `Model.PrimaryPart`
- `task.wait`
- `Random.new`

## Gotchas

- Without a cap, an unattended spawner floods the map. Check whether a weapon already sits at that point, or limit the total.
- `PivotTo` works on Tools because they're PVInstances. Set the pivot or primary part, or the weapon lands offset.
- Use `Random.new()` instead of `math.random` when you want a separately seeded stream.
- Don't anchor the Handle, or players can't pick the tool up properly.

## Example (original Luau, not the creator's code)

```lua
-- ServerScriptService/WeaponSpawner
local ServerStorage = game:GetService("ServerStorage")
local templates = ServerStorage:WaitForChild("Weapons"):GetChildren()
local pads = workspace:WaitForChild("WeaponPads"):GetChildren()
local INTERVAL = 15
local rng = Random.new()

local function padIsFree(pad: BasePart)
	return pad:FindFirstChild("Spawned") == nil
end

while true do
	task.wait(INTERVAL)
	for _, pad in pads do
		if padIsFree(pad) then
			local tool = templates[rng:NextInteger(1, #templates)]:Clone()
			tool:PivotTo(pad.CFrame + Vector3.new(0, 3, 0))
			local marker = Instance.new("ObjectValue")
			marker.Name = "Spawned"
			marker.Value = tool
			marker.Parent = pad
			tool.Parent = workspace
			tool.AncestryChanged:Once(function() marker:Destroy() end) -- freed when picked up
		end
	end
end
```

## Caption

WEAPON SPAWNER IN ROBLOX STUDIO #request #robloxfyp #robloxstudio #luau #coding #robloxgamedev #robloxstudiotutorial

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` Hello everyone, ProDev here.
- `[0:03]` Multiple people have requested I make a random weapon spawner, let's do it.
- `[0:08]` Here are the weapon placeholders I'm using, each of them is a tool.
- `[0:13]` It's important that they have their primary part set.
- `[0:16]` Start by adding a folder, named weapons, to server storage, then move all your weapons
- `[0:21]` here.
- `[0:22]` Next, create a new script inside server script service, calling it weapon spawner.
- `[0:28]` We'll start by getting some references.
- `[0:31]` I define some variables.
- `[0:34]` These determine how long it takes for weapons to spawn, as well as where they spawn.
- `[0:38]` You can change these to configure the system.
- `[0:41]` We'll write a function to let us spawn a single weapon, at a given point.
- `[0:46]` This works by picking a random weapon from the folder, cloning it, and adding it to
- `[0:50]` the workspace.
- `[0:51]` Finally, set up some simple logic to call this function, at our given interval.
- `[0:57]` And that's it.
- `[1:03]` If you found this video helpful, leave a like.

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:07**

![[pr0_devv-7593000810347269398-01.jpg]]

**0:16**

![[pr0_devv-7593000810347269398-02.jpg]]

**0:23**

![[pr0_devv-7593000810347269398-03.jpg]]

**0:43**

![[pr0_devv-7593000810347269398-04.jpg]]

**0:50**

![[pr0_devv-7593000810347269398-05.jpg]]

**0:57**

![[pr0_devv-7593000810347269398-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - Swapping a Tool Model (Handle, Welds and Grip)]]
- [[TikTok - pr0_devv - Fixing an NPC Touch Trigger with Pathfinding]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - Game Design

**In the vault:**

- Tools
- g_weapons_kit_config
- e_tools_and_leaderboards

**Other TikTok creators:** [[TikTok Creators]]
