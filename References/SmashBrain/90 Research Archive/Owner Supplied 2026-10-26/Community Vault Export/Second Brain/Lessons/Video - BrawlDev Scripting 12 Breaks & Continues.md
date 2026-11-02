> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=wGOIHay5y2A"
channel: "BrawlDev"
length: "12:56"
---
# Video - BrawlDev Scripting 12 Breaks & Continues

**Video:** Breaks & Continues - Roblox Beginners Scripting Tutorial #12 (2025) by BrawlDev (12:56)
**Source:** https://www.youtube.com/watch?v=wGOIHay5y2A
**Wishlist:** wishlist items 11 and 12 (same link twice, playlist index 12)
**Coverage:** full

Part of the BrawlDev Roblox Beginners Scripting 2025 series; see Skill - Scripting (Luau) for the full order.

## Summary
Stopping a loop early (break) or skipping one pass (continue), plus comments.

## Steps with timestamps
- **1:15** Code after a loop waits until the loop finishes
- **2:30** for loop increment defaults to 1
- **3:45** `break` stops the loop (e.g. when i == 500, 5:00)
- **6:15** `continue` skips the rest of this pass and moves to the next
- **8:26** Comments: `--` for one line
- **10:00** Block comments with double square brackets: `--...`
- **12:30** Comment out unused code instead of deleting it

## Lessons
- Every `while true do` loop needs a `task.wait()` or a `break`, or Studio freezes.

## Snippet (written for this vault)
```lua
for i = 1, 10 do
	if i % 2 == 0 then continue end
	if i > 7 then break end
	print(i) --> 1 3 5 7
end
```

## Keyframes (ffmpeg scene detection)
![[yt_wGOIHay5y2A_1.jpg]]
*break*

![[yt_wGOIHay5y2A_2.jpg]]
*continue*

## Skills
- Skill - Scripting (Luau)

## In my existing vault
- Luau Deprecated wait spawn delay

Back to Second Brain Home
