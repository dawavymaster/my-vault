> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Idle and Walk Animations for Tools"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7599322683100237078
source: https://www.tiktok.com/@pr0_devv/video/7599322683100237078
date: 2026-01-25
upload_time_utc: 2026-01-25T15:33:16Z
duration_seconds: 66
views: 80800
likes: 2479
comments: 53
shares: 190
saves: 1534
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["coding", "robloxfyp", "robloxgamedev", "robloxstudio", "robloxstudiogame", "robloxstudiotutorial"]
video_id: "7599322683100237078"
transcript_language: "en"
quality: keep
quality_reason: "full equip/unequip animation state logic using Humanoid.MoveDirection with edge-case handling"
---

# Idle and Walk Animations for Tools

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7599322683100237078) · 2026-01-25 · 1:06

**Stats (as reported by TikTok):** 80,800 views · 2,479 likes · 53 comments · 190 shares · 1,534 saves

![[pr0_devv-7599322683100237078-01.jpg|240]]

## Summary

Tool-specific idle and walk animations. A LocalScript in the Tool holds two Animation objects (idle and walk). On `Equipped` it loads both through the Animator and plays the right one. A listener on `MoveDirection` changes switches between them, and on `Unequipped` it stops both and cleans up.

## Steps

1. Animate an idle and a walk cycle for holding the tool, then publish both and copy their ids.
2. Add a LocalScript and two Animation objects named Idle and Walk to the Tool, and set the ids.
3. On `tool.Equipped`, load both with `animator:LoadAnimation()` and play idle or walk depending on whether `humanoid.MoveDirection.Magnitude` is 0.
4. Connect `humanoid:GetPropertyChangedSignal("MoveDirection")`. When it hits 0, play idle and stop walk, and the reverse when moving. Track the previous state so you don't restart the same track.
5. On `tool.Unequipped`, stop both tracks, disconnect the listener and clear the variables.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Tool.Equipped`
- `Tool.Unequipped`
- `Animator:LoadAnimation`
- `AnimationTrack:Play`
- `AnimationTrack:Stop`
- `Humanoid.MoveDirection`
- `Instance:GetPropertyChangedSignal`
- `RBXScriptConnection:Disconnect`

## Gotchas

- Use priority Action (or Action2+) for tool tracks so they override the default Animate script's Idle and Movement.
- Calling `:Play()` again on a track that's already playing restarts it and looks like a stutter. Check `IsPlaying` or the cached state.
- Disconnect the MoveDirection connection on unequip, or connections stack up every time you equip.
- Animations played on the local player's Animator replicate automatically, so no remote is needed.

## Example (original Luau, not the creator's code)

```lua
-- LocalScript inside the Tool
local tool = script.Parent
local idleAnim, walkAnim = tool:WaitForChild("Idle"), tool:WaitForChild("Walk")
local idleTrack, walkTrack, moveConn
local moving = nil

local function setMoving(isMoving: boolean)
	if isMoving == moving then return end
	moving = isMoving
	if isMoving then idleTrack:Stop(0.15); walkTrack:Play(0.15)
	else walkTrack:Stop(0.15); idleTrack:Play(0.15) end
end

tool.Equipped:Connect(function()
	local humanoid = tool.Parent:FindFirstChildOfClass("Humanoid")
	local animator = humanoid:WaitForChild("Animator")
	idleTrack = animator:LoadAnimation(idleAnim)
	walkTrack = animator:LoadAnimation(walkAnim)
	idleTrack.Priority, walkTrack.Priority = Enum.AnimationPriority.Action, Enum.AnimationPriority.Action
	moving = nil
	setMoving(humanoid.MoveDirection.Magnitude > 0)
	moveConn = humanoid:GetPropertyChangedSignal("MoveDirection"):Connect(function()
		setMoving(humanoid.MoveDirection.Magnitude > 0)
	end)
end)

tool.Unequipped:Connect(function()
	if moveConn then moveConn:Disconnect() end
	if idleTrack then idleTrack:Stop() end
	if walkTrack then walkTrack:Stop() end
	idleTrack, walkTrack, moveConn, moving = nil, nil, nil, nil
end)
```

## Caption

Idle and walking animations for tools in ROBLOX STUDIO #robloxstudio #robloxgamedev #robloxstudiogame #robloxstudiotutorial #robloxfyp #coding

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` Let's make some animations for our tool.
- `[0:03]` I start by animating a walk cycle and idle animation.
- `[0:07]` Publish these as normal and get their IDs.
- `[0:11]` Next, insert a local script into your tool, followed by two animation objects.
- `[0:16]` Name these animations idle and walk, then assign their IDs.
- `[0:21]` Time to script.
- `[0:22]` I start by defining some references.
- `[0:25]` These will be used later.
- `[0:26]` Now for the main part.
- `[0:28]` Whenever we equip our tool, we first load our animations.
- `[0:32]` If we're not moving, we play the idle animation, otherwise we play the walk animation.
- `[0:38]` Then, every time our humanoid's move direction changes, we run this bit of code.
- `[0:43]` If our new move magnitude is zero, we play our idle animation and stop our walk animation.
- `[0:49]` The reverse is true if our move magnitude is one.
- `[0:52]` We also keep track of our old magnitude to account for some edge cases.
- `[0:56]` Finally, when the tool is unequipped, we stop all animations and reset some variables.
- `[1:02]` And that's it.
- `[1:04]` If you found this helpful, leave a like.

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:02**

![[pr0_devv-7599322683100237078-01.jpg]]

**0:13**

![[pr0_devv-7599322683100237078-02.jpg]]

**0:30**

![[pr0_devv-7599322683100237078-03.jpg]]

**0:37**

![[pr0_devv-7599322683100237078-04.jpg]]

**0:51**

![[pr0_devv-7599322683100237078-05.jpg]]

**0:58**

![[pr0_devv-7599322683100237078-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - Custom Walk Animation via the Animate Script]]
- [[TikTok - pr0_devv - Run Animation While Sprinting]]
- [[TikTok - pr0_devv - Swapping a Tool Model (Handle, Welds and Grip)]]

**Skill hubs:**

- Skill - Animation
- Skill - Scripting (Luau)

**In the vault:**

- Animator and AnimationTrack
- Animation Priority
- Load Animation
- Tools

**Other TikTok creators:** [[TikTok Creators]]
