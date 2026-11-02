> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How require() Backdoors Break Your Game"
tags: [source/tiktok, lesson/video, reference, topic-scripting-luau, topic-bug-fixing]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7648708639674338567
date: 2026-06-07
duration_seconds: 18
views: 198900
likes: 8446
comments: 247
shares: 530
saves: 2786
video_id: "7648708639674338567"
quality: keep
quality_score: 6.6
stale_risk: false
api_checked: 2026-10-24
---

# How require() Backdoors Break Your Game

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7648708639674338567) · 2026-06-07 · 0:18

**Stats (as reported by TikTok):** 198,900 views · 8,446 likes · 247 comments · 530 shares · 2,786 saves

**Original caption:** 😱 This breaks your Roblox Game #robloxstudio #robloxdeveloper #robloxdevelopment #robloxstudiogame

![[dminer_rbx-7648708639674338567-cover.jpg|240]]

## Summary

A security explainer. One line of code can change your map, pop up random game-pass prompts, or ban your players. It's **`require`** with an asset ID: it loads a ModuleScript from the Creator Store at runtime, so a free model can hide a tiny `require(123456)` that pulls in malicious code you never see in Studio. That can wreck months of work.

## Key points

- Classic backdoor: an innocent-looking script in a free model calls `require(<number>)` and loads remote code when the server starts.
- Symptoms: random prompts to buy game passes or items, map changes, admin commands you didn't add, unexplained kicks or bans.
- Defence: don't use unknown free models in live games. Search every script for `require(` with a number, `getfenv`, and `loadstring`, and delete anything you can't explain.

## API check and corrections (Creator Docs, 2026-10-24)

- Docs (checked 2026-10-24): `require()` can load an uploaded ModuleScript named **MainModule** by **asset ID, on the server only**. That's the mechanism these backdoors use. Normal `require(path)` and the newer `require("./Module")` string paths are safe for your own modules.
- `ServerScriptService.LoadStringEnabled` defaults to **false**. Keep it off, because backdoors often try to turn on `loadstring`.
- **Real 2026 example:** a February 2026 DevForum warning showed a modified ACS gun kit requiring an instance a client could supply. Never `require()` anything whose identity comes from the client. See [[TikTok - dminer_rbx - Adding the ACS Gun Kit (Free Model)]].
- This note is **defensive only**. It explains how to find and remove backdoors, not how to make them.

## Example (original, written for this vault)

_Not the creator's code (his scripts are behind Discord/comment links and weren't copied). A fresh example of the same idea._

```lua
-- Paste into Studio's Command Bar to list suspicious scripts (original example)
local patterns = { "require%s*%(%s*%d", "getfenv", "setfenv", "loadstring", "MarketplaceService" }
for _, inst in game:GetDescendants() do
	if inst:IsA("LuaSourceContainer") then
		local ok, src = pcall(function() return inst.Source end)
		if ok and src then
			for _, p in patterns do
				if src:find(p) then
					warn(("[%s] %s"):format(p, inst:GetFullName()))
				end
			end
		end
	end
end
```

`MarketplaceService` hits aren't always bad, since your own shop uses it. Only check ones inside models you didn't write. Also use **Find All** (Ctrl+Shift+F) for `require(`.

## Keyframes

**0:02**

![[dminer_rbx-7648708639674338567-frame_01_002s.jpg]]

**0:11**

![[dminer_rbx-7648708639674338567-frame_03_011s.jpg]]

**0:15**

![[dminer_rbx-7648708639674338567-frame_04_015s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- [[TikTok - whyitsjohnny - Check Free Models for Hidden Scripts]]
- [[TikTok - dminer_rbx - What Too Many Toolbox Models Do to Your Game]]
- Skill - Security and Anti-Exploit
- SECURITY-NOTES
- Guide - RemoteEvent Security and Server Validation
- j_server_security_validation

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 5 dev terms (function, game pass, prompt, script, toolbox), 2 step cues, 63 transcript words
