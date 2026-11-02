> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=4cxqWRmtqyY"
channel: "BrawlDev"
length: "15:37"
---
# Video - BrawlDev Scripting 14 FindFirstChild & WaitForChild

**Video:** FindFirstChild & WaitForChild - Roblox Beginners Scripting Tutorial #14 (2025) by BrawlDev (15:37)
**Source:** https://www.youtube.com/watch?v=4cxqWRmtqyY
**Wishlist:** BrawlDev playlist item 14
**Coverage:** full

Part of the BrawlDev Roblox Beginners Scripting 2025 series; see Skill - Scripting (Luau) for the full order.

## Summary
Safely locating children, then a kill brick.

## Steps with timestamps
- **1:00** Parent/child structure in Explorer (Baseplate has a Texture child)
- **1:49** Group parts into a Model and a Folder (3:00)
- **4:00** Put a Script inside the model; `script.Parent` is the model (5:04)
- **6:00** `model:FindFirstChild("Part1")` returns nil instead of erroring when it is missing; guard with `if part1 then` (7:00)
- **9:00** `WaitForChild("Part2")` yields until it exists; after a while you get an 'Infinite yield possible' warning (10:00)
- **12:00** Kill brick: Touched, then `otherPart.Parent:FindFirstChild("Humanoid")` (12:40, 14:00), then set Health to 0 (14:31)

## Lessons
- Server scripts: FindFirstChild for things that may be missing. Client scripts: WaitForChild for things that replicate in later.
- An 'Infinite yield possible' warning means a typo or the object really isn't there.

## Snippet (written for this vault)
```lua
local brick = script.Parent
brick.Touched:Connect(function(other)
	local hum = other.Parent:FindFirstChild("Humanoid")
	if hum then hum.Health = 0 end
end)
```

## Keyframes (ffmpeg scene detection)
![[yt_4cxqWRmtqyY_1.jpg]]
*FindFirstChild code*

![[yt_4cxqWRmtqyY_2.jpg]]
*Kill brick in the map*

![[yt_4cxqWRmtqyY_3.jpg]]
*Kill brick script*

## Skills
- Skill - Scripting (Luau)
- Skill - Bug Fixing and Debugging

## In my existing vault
- FindFirstChild and WaitForChild
- Humanoid Basics

Back to Second Brain Home
