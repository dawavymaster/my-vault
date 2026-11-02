> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=5r1iB1aGuJk"
channel: "BrawlDev"
length: "9:11"
---
# Video - BrawlDev Scripting 15 Random

**Video:** Random - Roblox Beginners Scripting Tutorial #15 (2025) by BrawlDev (9:11)
**Source:** https://www.youtube.com/watch?v=5r1iB1aGuJk
**Wishlist:** BrawlDev playlist item 15
**Coverage:** full

Part of the BrawlDev Roblox Beginners Scripting 2025 series; see Skill - Scripting (Luau) for the full order.

## Summary
Adding chance with math.random.

## Steps with timestamps
- **0:00** Dice analogy: random outcomes in games
- **1:14** `math.random(min, max)` returns a whole number in the range (2:00, 3:00)
- **4:00** Random part color: three `math.random(0, 255)` values for red, green, blue into `Color3.fromRGB` (5:42)
- **6:00** Loop with a wait so you can watch it change and the script does not freeze
- **7:59** min must be smaller than max or you get an 'interval is empty' error

## Lessons
- For seeded or decimal randomness use Random.new(seed):NextInteger / NextNumber.

## Snippet (written for this vault)
```lua
while true do
	part.Color = Color3.fromRGB(math.random(0, 255), math.random(0, 255), math.random(0, 255))
	task.wait(0.5)
end
```

## Keyframes (ffmpeg scene detection)
![[yt_5r1iB1aGuJk_1.jpg]]
*math.random code*

![[yt_5r1iB1aGuJk_2.jpg]]
*Random colors in play*

## Skills
- Skill - Scripting (Luau)

## In my existing vault
- Random

Back to Second Brain Home
