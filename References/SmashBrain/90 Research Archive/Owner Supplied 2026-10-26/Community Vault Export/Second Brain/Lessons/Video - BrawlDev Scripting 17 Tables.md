> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=PIyj-A9SZd4"
channel: "BrawlDev"
length: "27:52"
---
# Video - BrawlDev Scripting 17 Tables

**Video:** Tables - Roblox Beginners Scripting Tutorial #17 (2025) by BrawlDev (27:52)
**Source:** https://www.youtube.com/watch?v=PIyj-A9SZd4
**Wishlist:** BrawlDev playlist item 17
**Coverage:** full

Part of the BrawlDev Roblox Beginners Scripting 2025 series; see Skill - Scripting (Luau) for the full order.

## Summary
Arrays and dictionaries.

## Steps with timestamps
- **0:00** Arrays: ordered lists, index from 1
- **7:21** table.insert / table.remove
- **11:33** table.find
- **14:05** Dictionaries: key = value
- **19:51** pairs / ipairs loops; `_` for unused variables; loop a model's parts with GetChildren()

## Lessons
- Arrays start at 1 in Luau.
- `#t` only counts the array part; dictionaries need a manual count.

## Snippet (written for this vault)
```lua
local fruits = {"apple", "pear"}
table.insert(fruits, "kiwi")
print(table.find(fruits, "pear")) --> 2
for _, part in model:GetChildren() do
	if part:IsA("BasePart") then part.Transparency = 0.5 end
end
```

## Keyframes (ffmpeg scene detection)
![[yt_PIyj-A9SZd4_1.jpg]]
*Arrays*

![[yt_PIyj-A9SZd4_2.jpg]]
*Dictionaries*

![[yt_PIyj-A9SZd4_3.jpg]]
*Looping parts*

## Skills
- Skill - Scripting (Luau)

## In my existing vault
- Luau Tables
- Luau table Library
- Luau Generalized Iteration

Back to Second Brain Home
