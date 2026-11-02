> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Fixing the Kill Brick Memory Leak"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-scripting-luau, topic-bug-fixing]
creator: "@killedblox"
platform: tiktok
url: https://www.tiktok.com/@killedblox/video/7688110446427000078
date: 2026-09-21
upload_time_utc: 2026-09-21T21:55:13Z
duration_seconds: 55
views: 5410
likes: 159
comments: 34
shares: 0
saves: 32
music: "original sound - killedblox - killedblox"
hashtags: ["killbrick", "roblox", "robloxstudio", "tutorials"]
video_id: "7688110446427000078"
transcript_language: "en"
---

# Fixing the Kill Brick Memory Leak

From [[@killedblox Profile]] · [Watch on TikTok](https://www.tiktok.com/@killedblox/video/7688110446427000078) · 2026-09-21 · 0:55

**Stats (as reported by TikTok):** 5,410 views · 159 likes · 34 comments · 0 shares · 32 saves

![[killedblox-7688110446427000078-cover.jpg|240]]

## Summary

The creator's follow-up to their own "kill brick in under a minute" video after commenters pointed out a memory leak. The first version wired a new `Touched` connection inside `PlayerAdded` > `CharacterAdded` for every player and every respawn, and never disconnected them. The fix is one Touched connection on the part: find a Humanoid in `hit.Parent` and set its Health to 0.

## Key points

- Don't nest `Touched` connections inside PlayerAdded/CharacterAdded: each join or respawn adds another listener on the same part and none are cleaned up.
- One connection on the part handles every player: check whether the touching part's parent has a Humanoid.
- Set `Humanoid.Health = 0` to kill (the first video also showed `= nil`, which errors because Health must be a number).

## Steps for a Roblox dev

_Code below is copied from the on-screen editor in the video (lightly condensed)._

1. Insert a Part, colour it red, set Material to Neon, name it `KillBrick` and anchor it.
2. Insert a Script into the part:

   ```lua
   script.Parent.Touched:Connect(function(hit)
   	local humanoid = hit.Parent:FindFirstChild("Humanoid")
   	if humanoid then
   		humanoid.Health = 0
   	end
   end)
   ```
3. Playtest and walk onto the part.

## Code check

_Checked on import (2026-10-24) for correctness and best practice._

- The fixed code is correct and is the standard kill-brick pattern.
- Why the old version leaked: every CharacterAdded made a new Touched connection on the same part that captured that character, and old ones were never disconnected. Connections pile up for the whole server lifetime (see Script Memory Leaks, RBXScriptSignal Connections).
- Small upgrades: `hit.Parent:FindFirstChildOfClass("Humanoid")` doesn't depend on the name, and for many kill bricks use one script with CollectionService tags instead of a script per part.
- This only checks for a Humanoid, so NPCs die too. Add `Players:GetPlayerFromCharacter(hit.Parent)` if only players should die.

## Caption

Improving the Kill Brick code. #roblox #robloxstudio #tutorials #killbrick

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes (e.g. "ShopTogger" = Shop Toggle, "Printella world" = print hello world)._

- `[0:00]` In my previous video titled How to make a Killbrick in under one minute, I've since
- `[0:03]` been getting a lot of comments telling me that the code is bad, that it will cause a memory leak,
- `[0:08]` and that it was quote, the worst script I've ever seen.
- `[0:11]` Guess what? They're right. It can cause issues, and really I shouldn't have written it in that way.
- `[0:17]` Let's go ahead and fix it. Let's first start by inserting a part.
- `[0:19]` Call it red, set the material to neon, and name the part Killbrick.
- `[0:23]` From there, insert a script into the part. Instead of checking for a player and a
- `[0:27]` character being added, we'll immediately just start with a dot-touched event function.
- `[0:31]` We'll then set up a local variable that we use specifically to check whether the
- `[0:35]` object that interacted with the part contains a humanoid. If that's the case,
- `[0:39]` and the humanoid is found, we will then set its health to zero.
- `[0:43]` And that's literally it. Let's test it out.
- `[0:45]` And as you can see, when we walk over the part, we die immediately.
- `[0:49]` And that's all you have to do for a simple part like this.
- `[0:51]` I apologize for getting it wrong the first time. Follow, subscribe, and like for more.

## Keyframes

**0:03**

![[killedblox-7688110446427000078-frame_01_003s.jpg]]

**0:17**

![[killedblox-7688110446427000078-frame_03_017s.jpg]]

**0:24**

![[killedblox-7688110446427000078-frame_04_024s.jpg]]

**0:30**

![[killedblox-7688110446427000078-frame_05_030s.jpg]]

**0:37**

![[killedblox-7688110446427000078-frame_06_037s.jpg]]

**0:44**

![[killedblox-7688110446427000078-frame_07_044s.jpg]]

**0:51**

![[killedblox-7688110446427000078-frame_08_051s.jpg]]

_One keyframe left out on purpose (it shows other users' comments)._

## Related

- Profile: [[@killedblox Profile]]

**In the vault:**

- Script Memory Leaks
- RBXScriptSignal Connections
- Humanoid Health
- Guide - Obby Checkpoint System
- Guide - CollectionService Tags
