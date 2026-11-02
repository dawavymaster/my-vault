> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Day-Night Cycle Synced to Server Time"
tags: [source/tiktok, lesson/video, type/technique, guide]
creator: "@gnomecode"
platform: tiktok
url: https://www.tiktok.com/@gnomecode/video/7617212052909640982
date: 2026-03-14
duration_seconds: 56
views: 944
likes: 34
comments: 3
shares: 0
saves: 10
video_id: "7617212052909640982"
quality: keep
quality_score: 6.5
stale_risk: true
api_checked: 2026-10-24
---

# Day-Night Cycle Synced to Server Time

From [[@gnomecode Profile]] · [Watch on TikTok](https://www.tiktok.com/@gnomecode/video/7617212052909640982) · 2026-03-14 · 0:56

**Stats (as reported by TikTok):** 944 views · 34 likes · 3 comments · 0 shares · 10 saves

**Original caption:** ULTIMATE Day/Night cycle tutorial

![[gnomecode-7617212052909640982-cover.jpg|240]]

## Summary

A day/night cycle that runs on each **client** but stays in sync for everyone. In a LocalScript (StarterPlayerScripts) he loops on `RunService.Heartbeat:Wait()`, reads `workspace:GetServerTimeNow()`, turns it into a 0-24 hour value with `(serverTime % dayDuration) / dayDuration * 24` (dayDuration = 60 seconds), and writes it to `Lighting.ClockTime`. Because every client does the maths from the same synced server clock, a player who joins late sees the same time of day as everyone else, and the server does no work for it.

## Key points

- Pattern: `hour = (serverTime % cycleLength) / cycleLength * 24`, then set `Lighting.ClockTime = hour`.
- `workspace:GetServerTimeNow()` gives every client roughly the same timestamp, so all players agree on the hour without any remotes.
- Running it client-side keeps the server free, and each client updates its own sky smoothly every frame.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2026-03-14 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

- `Workspace:GetServerTimeNow()`, `Lighting.ClockTime`, `RunService.Heartbeat`: current, none deprecated (checked 2026-10-24). Docs: GetServerTimeNow returns a Unix timestamp that is "monotonic" and smoothed. It **errors if called on a client that isn't connected**.
- `Lighting.ClockTime` is tagged *NotReplicated*. A client setting it changes only that player's sky, and **server scripts still see the server's own value**. If gameplay depends on night (mob spawns, shop hours), compute the hour on the server with the same formula, for example from a shared ModuleScript, instead of reading `Lighting.ClockTime` there.
- `RunService.Heartbeat:Connect(fn)` does the same as his `while true do ... Heartbeat:Wait()` loop with less code. His per-frame `print` is just for the demo. Remove it, or it floods the Output.
- Related lighting change: `Lighting.Technology` is deprecated in favor of `Lighting.LightingStyle` (see Art - Lighting and Post-Processing). It doesn't affect this script.

## Example (original, written for this vault)

_Not the creator's code. A fresh example of the same idea._

```lua
-- LocalScript in StarterPlayerScripts (original example)
local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local CYCLE_SECONDS = 20 * 60 -- one in-game day per 20 real minutes
local START_HOUR = 6          -- server time 0 maps to 6 AM

local function hourNow(serverTime)
	local progress = (serverTime % CYCLE_SECONDS) / CYCLE_SECONDS
	return (START_HOUR + progress * 24) % 24
end

RunService.Heartbeat:Connect(function()
	Lighting.ClockTime = hourNow(Workspace:GetServerTimeNow())
end)
```

Put `hourNow` in a ModuleScript in ReplicatedStorage. Server code can then call it with `os.time()` or `Workspace:GetServerTimeNow()` to know whether it's night.

## Keyframes

**0:03**

![[gnomecode-7617212052909640982-frame_01_003s.jpg]]

**0:17**

![[gnomecode-7617212052909640982-frame_03_017s.jpg]]

**0:31**

![[gnomecode-7617212052909640982-frame_05_031s.jpg]]

**0:38**

![[gnomecode-7617212052909640982-frame_06_038s.jpg]]

**0:45**

![[gnomecode-7617212052909640982-frame_07_045s.jpg]]

## Related

- Profile: [[@gnomecode Profile]]

**In the vault:**

- Lighting Clock
- Lighting Service
- GetServerTimeNow
- Art - Lighting and Post-Processing
- i_lighting_service_props
- skill_lighting_atmosphere
- Skill - Scripting (Luau)

## Source notes

- Summary written from the auto-transcript (faster-whisper small, which has some speech-to-text errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- Package quality_reason: substantive: 4 dev terms (lighting, server, tutorial, variable), 2 step cues, 99 transcript words
