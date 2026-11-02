> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=zuwX4qwQTs8"
channel: "BrawlDev"
length: "9:27"
---
# Video - BrawlDev Scripting 05 Properties

**Video:** Properties - Roblox Beginners Scripting Tutorial #5 (2025) by BrawlDev (9:27)
**Source:** https://www.youtube.com/watch?v=zuwX4qwQTs8
**Wishlist:** BrawlDev playlist item 5
**Coverage:** full

Part of the BrawlDev Roblox Beginners Scripting 2025 series; see Skill - Scripting (Luau) for the full order.

## Summary
Changing an object's properties from a script while the game runs.

## Steps with timestamps
- **0:23** Properties set in the editor (Color at 0:40) can also be set by code
- **2:30** Step 1: locate the object; paths use dots: `game.Workspace.Baseplate` (3:45)
- **4:42** Set Transparency to a number
- **6:04** Material uses Enum values: `Enum.Material.Neon`
- **7:30** Store the object in a variable first, then change several properties

## Lessons
- Property names are case sensitive and must match the Properties window exactly.
- `workspace` is a shortcut for `game.Workspace`.

## Snippet (written for this vault)
```lua
local base = workspace.Baseplate
base.Transparency = 0.5
base.Material = Enum.Material.Neon
base.BrickColor = BrickColor.new("Really red")
```

## Keyframes (ffmpeg scene detection)
![[yt_zuwX4qwQTs8_1.jpg]]
*Properties window*

![[yt_zuwX4qwQTs8_2.jpg]]
*Changed part*

## Skills
- Skill - Scripting (Luau)

## In my existing vault
- Instance.new and Parent

Back to Second Brain Home
