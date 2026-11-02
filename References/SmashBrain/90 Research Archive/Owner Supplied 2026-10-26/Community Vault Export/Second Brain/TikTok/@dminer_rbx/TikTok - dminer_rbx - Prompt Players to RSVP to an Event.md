> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Prompt Players to RSVP to an Event"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-publishing-growth, topic-scripting-luau]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7585231363993767179
date: 2025-12-18
duration_seconds: 26
views: 122000
likes: 3400
comments: 66
shares: 375
saves: 2285
video_id: "7585231363993767179"
quality: keep
quality_score: 11.7
stale_risk: true
api_checked: 2026-10-24
---

# Prompt Players to RSVP to an Event

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7585231363993767179) · 2025-12-18 · 0:26

**Stats (as reported by TikTok):** 122,000 views · 3,400 likes · 66 comments · 375 shares · 2,285 saves

**Original caption:** How to prompt event in roblox studio tutorial #robloxstudio #robloxstudiotutorial #robloxstudiotutorials #robloxstudiogame

![[dminer_rbx-7585231363993767179-cover.jpg|240]]

## Summary

Same pattern as the group prompt, but for **Experience Events**. Make a Part with a ProximityPrompt and a Script (RunContext = Client) that calls `SocialService:PromptRsvpToEventAsync(eventId)`. Then in **Creator Hub → your experience → Events and Updates → Create event**, add an image, name, description and time, set privacy to Public, publish it, and copy the event ID from its URL into the script. In game, the prompt opens Roblox's RSVP / reminder dialog.

## Key points

- Events are created in Creator Hub, not in Studio. The script only needs the event ID.
- `PromptRsvpToEventAsync` is client-side and shows Roblox's own RSVP UI, so players get a reminder when the event starts.
- Good for update launches and live events. Put the prompt somewhere visible in the lobby.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2025-12-18 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

- `SocialService:PromptRsvpToEventAsync(eventId)`: current, yields, and takes the event ID as a **string** (checked 2026-10-24).
- Per the docs, the event must belong to the **current experience** and must **not have started yet**. If it has started, the call errors. Wrap it in `pcall`, and swap or remove the prompt when the event goes live.
- `SocialService:GetEventRsvpStatusAsync()` lets you check whether the player already RSVP'd, so you can change the prompt's text.
- Creator Hub labels move around. If "Events and Updates" isn't where the video shows it, look under your experience's **Engagement / Events** section.

## Example (original, written for this vault)

_Not the creator's code (his scripts are behind Discord/comment links and weren't copied). A fresh example of the same idea._

```lua
-- Script (RunContext = Client) inside a ProximityPrompt (original example)
local SocialService = game:GetService("SocialService")
local Players = game:GetService("Players")

local EVENT_ID = "0000000000000000000" -- from the event's Creator Hub URL (string)
local prompt = script.Parent

prompt.Triggered:Connect(function(who)
	if who ~= Players.LocalPlayer then return end
	local ok, err = pcall(function()
		SocialService:PromptRsvpToEventAsync(EVENT_ID)
	end)
	if not ok then
		warn("RSVP prompt failed (event started or wrong ID?):", err)
		prompt.Enabled = false
	end
end)
```

## Keyframes

**0:02**

![[dminer_rbx-7585231363993767179-frame_01_002s.jpg]]

**0:06**

![[dminer_rbx-7585231363993767179-frame_02_006s.jpg]]

**0:15**

![[dminer_rbx-7585231363993767179-frame_04_015s.jpg]]

**0:19**

![[dminer_rbx-7585231363993767179-frame_05_019s.jpg]]

**0:23**

![[dminer_rbx-7585231363993767179-frame_06_023s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- LiveOps and Events
- h_live_ops_events_updates
- a_seasonal_event_marketing
- Guide - ProximityPrompts
- [[TikTok - dminer_rbx - Prompt Players to Join Your Group]]

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 6 dev terms (client, part, prompt, script, server, tutorial), 10 step cues, 73 transcript words
