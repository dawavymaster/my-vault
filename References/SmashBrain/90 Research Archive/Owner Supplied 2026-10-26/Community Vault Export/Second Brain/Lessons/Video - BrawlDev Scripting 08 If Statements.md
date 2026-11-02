> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=sTyqW1vSPSk"
channel: "BrawlDev"
length: "12:50"
---
# Video - BrawlDev Scripting 08 If Statements

**Video:** If Statements - Roblox Beginners Scripting Tutorial #8 (2025) by BrawlDev (12:50)
**Source:** https://www.youtube.com/watch?v=sTyqW1vSPSk
**Wishlist:** BrawlDev playlist item 8
**Coverage:** full

Part of the BrawlDev Roblox Beginners Scripting 2025 series; see Skill - Scripting (Luau) for the full order.

## Summary
Running code only when a condition is true.

## Steps with timestamps
- **1:15** `if condition then ... end` (Studio adds `end` for you, 2:30)
- **5:00** `elseif`: another check if the first failed; chain as many as needed (6:15)
- **8:31** `==` compares, `=` assigns
- **8:45** `else` catches everything else
- **10:00** Checking function results in conditions

## Lessons
- Common bug: `if x = 5` is a syntax error; use `==`.
- Only the first true branch of an if/elseif chain runs.

## Snippet (written for this vault)
```lua
if coins >= 100 then
	print("rich")
elseif coins > 0 then
	print("some")
else
	print("broke")
end
```

## Keyframes (ffmpeg scene detection)
![[yt_sTyqW1vSPSk_1.jpg]]
*If statement*

![[yt_sTyqW1vSPSk_2.jpg]]
*elseif chain*

## Skills
- Skill - Scripting (Luau)

## In my existing vault
- Luau Common Gotchas

Back to Second Brain Home
