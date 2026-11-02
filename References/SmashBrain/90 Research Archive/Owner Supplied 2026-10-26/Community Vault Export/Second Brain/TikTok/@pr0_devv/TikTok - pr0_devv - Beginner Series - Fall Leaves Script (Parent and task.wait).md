> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Beginner Series - Fall Leaves Script (Parent and task.wait)"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7654483205252254998
source: https://www.tiktok.com/@pr0_devv/video/7654483205252254998
date: 2026-06-23
upload_time_utc: 2026-06-23T07:04:25Z
duration_seconds: 83
views: 1719
likes: 25
comments: 2
shares: 0
saves: 13
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["coding", "howtocode", "luau", "roblox", "robloxstudio", "robloxstudiotips"]
video_id: "7654483205252254998"
transcript_language: "en"
quality: keep
quality_reason: "absolute-beginner scripting: undefined variable errors, script.Parent hierarchy, Transparency, task.wait"
---

# Beginner Series - Fall Leaves Script (Parent and task.wait)

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7654483205252254998) · 2026-06-23 · 1:23

**Stats (as reported by TikTok):** 1,719 views · 25 likes · 2 comments · 0 shares · 13 saves

![[pr0_devv-7654483205252254998-01.jpg|240]]

## Summary

Part of his Absolute Beginner series (full episode on YouTube). The task: after 5 seconds a tree's leaves turn orange, and after 5 more they vanish. This snippet explains why `leaves.Transparency = 1` errors (leaves is undefined, then defined but nil), how the Explorer's parent/child hierarchy lets you write `script.Parent`, and how `task.wait(5)` adds the delay.

## Steps

1. Add a Script inside the Leaves part.
2. `leaves.Transparency = 1` errors because `leaves` was never defined.
3. `local leaves` still errors because it's nil (declared but not assigned).
4. `local leaves = script.Parent` works because the script sits inside Leaves in the Explorer.
5. Put `task.wait(5)` on the line above to delay it, then play-test.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Instance.Parent`
- `BasePart.Transparency`
- `task.wait`
- `Script`

## Gotchas

- Use `task.wait`, not the deprecated global `wait`.
- `script.Parent` breaks if you move the script. For shared code, reference objects by path (`workspace.Tree.Leaves`) or with `WaitForChild`.
- Read the Output window: "attempt to index nil" means the variable has no value yet.

## Example (original Luau, not the creator's code)

```lua
-- Script inside the Leaves part
local leaves = script.Parent

task.wait(5)
leaves.Color = Color3.fromRGB(230, 120, 30) -- autumn
task.wait(5)
for t = 0, 1, 0.1 do -- fade out instead of popping
	leaves.Transparency = t
	task.wait(0.05)
end
leaves.CanCollide = false
```

## Caption

ROBLOX STUDIO For Absolute Beginners - Full episode on youtube #roblox #robloxstudio #robloxstudiotips #howtocode #coding #luau

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` So let's make the following, after 5 seconds, the trees leaves switch to orange, representing fall.
- `[0:08]` Then, after 5 more seconds, the leaves disappear for winter.
- `[0:13]` On my leaves part, I'm going to add a new script.
- `[0:17]` If we wanted to make the leaves disappear, we could write, leaves.transparency equals 1.
- `[0:24]` However, trying to run this gives us an error. This is because our code
- `[0:28]` uses the word leaves, but we haven't defined what leaves is, so the script has no idea what
- `[0:34]` we are talking about. To fix this, we could write, local leaves.
- `[0:40]` However, this code will still error and that is because whilst we've defined leaves,
- `[0:45]` we haven't assigned it a value. This is why the Explorer window is so important.
- `[0:50]` If we look at our script, we can see that it is, is nested within leaves.
- `[0:55]` This is that parent-child relationship I mentioned earlier.
- `[0:59]` Now if we write script.parent, we refer to the object 1 level up the hierarchy.
- `[1:06]` If we try and run the game now, we should see the leaves go invisible.
- `[1:11]` However, we wanted a 5 second delay. To do this, on the line above, let's write task.wait5.
- `[1:19]` Test this and make sure it works.

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:02**

![[pr0_devv-7654483205252254998-01.jpg]]

**0:27**

![[pr0_devv-7654483205252254998-02.jpg]]

**0:37**

![[pr0_devv-7654483205252254998-03.jpg]]

**0:55**

![[pr0_devv-7654483205252254998-04.jpg]]

**1:04**

![[pr0_devv-7654483205252254998-05.jpg]]

**1:14**

![[pr0_devv-7654483205252254998-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - Beginner Series - BrickColor and the API Reference]]
- [[TikTok - pr0_devv - RemoteEvents in Two Minutes]]

**Skill hubs:**

- Skill - Studio Basics
- Skill - Scripting (Luau)
- Skill - Bug Fixing and Debugging

**In the vault:**

- Studio and Tooling
- Studio Workflow and Tools

**Other TikTok creators:** [[TikTok Creators]]
