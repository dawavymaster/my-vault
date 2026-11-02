> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=f7aFVY5lCW4"
channel: "BrawlDev"
length: "8:35"
---
# Video - BrawlDev Scripting 06 Functions

**Video:** Functions - Roblox Beginners Scripting Tutorial #6 (2025) by BrawlDev (8:35)
**Source:** https://www.youtube.com/watch?v=f7aFVY5lCW4
**Wishlist:** BrawlDev playlist item 6
**Coverage:** full

Part of the BrawlDev Roblox Beginners Scripting 2025 series; see Skill - Scripting (Luau) for the full order.

## Summary
Wrapping repeated code in a function and calling it.

## Steps with timestamps
- **1:15** The problem: changing Baseplate.Transparency takes 3 repeated lines each time (2:30)
- **3:45** `local function name() ... end`
- **5:00** Creating a function does nothing until you call it: `name()`
- **6:15** Call it as many times as you like

## Lessons
- Define once, call anywhere; fixes then happen in one place.
- A function must be defined above the line that calls it (for local functions).

## Snippet (written for this vault)
```lua
local function changeTransparency()
	workspace.Baseplate.Transparency += 0.1
end
changeTransparency()
changeTransparency()
```

## Keyframes (ffmpeg scene detection)
![[yt_f7aFVY5lCW4_1.jpg]]
*Function code*

![[yt_f7aFVY5lCW4_2.jpg]]
*Result in the viewport*

## Skills
- Skill - Scripting (Luau)

## In my existing vault
- Luau Functions

Back to Second Brain Home
