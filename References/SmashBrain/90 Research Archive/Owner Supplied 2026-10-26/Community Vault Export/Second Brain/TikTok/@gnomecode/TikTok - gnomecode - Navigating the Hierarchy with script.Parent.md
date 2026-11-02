> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Navigating the Hierarchy with script.Parent"
tags: [source/tiktok, lesson/video, type/technique]
creator: "@gnomecode"
platform: tiktok
url: https://www.tiktok.com/@gnomecode/video/7618187428830104835
date: 2026-03-17
duration_seconds: 55
views: 9954
likes: 385
comments: 20
shares: 28
saves: 89
video_id: "7618187428830104835"
quality: keep
quality_score: 5.4
stale_risk: true
api_checked: 2026-10-24
---

# Navigating the Hierarchy with script.Parent

From [[@gnomecode Profile]] · [Watch on TikTok](https://www.tiktok.com/@gnomecode/video/7618187428830104835) · 2026-03-17 · 0:55

**Stats (as reported by TikTok):** 9,954 views · 385 likes · 20 comments · 28 shares · 89 saves

**Original caption:** How to be an evil #robloxdev

![[gnomecode-7618187428830104835-cover.jpg|240]]

## Summary

Played as a joke ("how to be an evil robloxdev", with lines like `goblin.Parent = nil`), but the lesson is real: how to reach objects in the Explorer tree from code. With a Model > MyButton (Part) > ProximityPrompt > Script setup he shows two routes: the absolute path from `workspace` (`workspace.Model.MyButton.ProximityPrompt`), or relative from the script with `script.Parent`, chaining `.Parent` to climb (prompt → button → model → workspace). The punchline calls `:ClearAllChildren()` on the workspace, which wipes everything in it.

## Key points

- `script.Parent` is whatever the script sits inside. Each extra `.Parent` climbs one level.
- Absolute paths (`workspace.Model.Part`) break when you rename or move things. Relative paths survive copying the model.
- Setting `obj.Parent = nil` takes an object out of the game (it isn't destroyed). `:ClearAllChildren()` *destroys* every child and descendant.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2026-03-17 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

- `Instance.Parent`, `Instance:ClearAllChildren()`, `ProximityPrompt`: all current (checked 2026-10-24). The transcript's "proximitypomp" and "clear all children" are speech-to-text slips for `ProximityPrompt` and `ClearAllChildren()`.
- **Safer than long `.Parent.Parent.Parent` chains:** `Instance:FindFirstAncestorOfClass("Model")`, `:FindFirstAncestorWhichIsA()` or `:FindFirstAncestor("Name")`. They keep working if you add a folder in between.
- To remove something for good, `:Destroy()` is the documented call. It also disconnects its events. `Parent = nil` keeps it in memory if a variable still references it.
- Don't actually run `workspace:ClearAllChildren()` in a live game. It's the joke, not a technique.

## Example (original, written for this vault)

_Not the creator's code. A fresh example of the same idea._

```lua
-- Script inside a ProximityPrompt (original example)
local prompt = script.Parent
local button = prompt.Parent                              -- one level up
local machine = prompt:FindFirstAncestorOfClass("Model")  -- however deep the prompt is

prompt.Triggered:Connect(function(player)
	print(player.Name, "pressed", button.Name, "on", machine.Name)
end)
```

## Keyframes

**0:24**

![[gnomecode-7618187428830104835-frame_04_024s.jpg]]

**0:30**

![[gnomecode-7618187428830104835-frame_05_030s.jpg]]

**0:37**

![[gnomecode-7618187428830104835-frame_06_037s.jpg]]

**0:44**

![[gnomecode-7618187428830104835-frame_07_044s.jpg]]

**0:51**

![[gnomecode-7618187428830104835-frame_08_051s.jpg]]

## Related

- Profile: [[@gnomecode Profile]]

**In the vault:**

- Guide - ProximityPrompts
- ProximityPrompts
- Instance.new and Parent
- FindFirstChild and WaitForChild
- Video - BrawlDev Scripting 14 FindFirstChild & WaitForChild
- Instance Destroy and Cleanup
- Skill - Scripting (Luau)

## Source notes

- Summary written from the auto-transcript (faster-whisper small, which has some speech-to-text errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- Package quality_reason: substantive: 3 dev terms (prompt, script, workspace), 2 step cues, 140 transcript words
