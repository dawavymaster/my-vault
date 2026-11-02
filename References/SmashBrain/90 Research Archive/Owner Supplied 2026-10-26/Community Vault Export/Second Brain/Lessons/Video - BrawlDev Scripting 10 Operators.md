> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=udv7SG5ZTbQ"
channel: "BrawlDev"
length: "13:14"
---
# Video - BrawlDev Scripting 10 Operators

**Video:** Operators - Roblox Beginners Scripting Tutorial #10 (2025) by BrawlDev (13:14)
**Source:** https://www.youtube.com/watch?v=udv7SG5ZTbQ
**Wishlist:** wishlist items 9 and 10 (same link twice, playlist index 10)
**Coverage:** full

Part of the BrawlDev Roblox Beginners Scripting 2025 series; see Skill - Scripting (Luau) for the full order.

## Summary
Logical (and, or, not) and relational (==, ~=, <, >, <=, >=) operators in conditions.

## Steps with timestamps
- **1:00** Recap: an if statement with a true condition prints
- **2:00** `and`: both sides must be true, or nothing prints (3:00)
- **3:20** `or`: either side can be true (2+2 == 4 or 5+5 == 10, 4:00)
- **5:00** `not` goes before one condition and flips it; wrap it in parentheses: not (2+2 == 4) (7:00)
- **8:00** Relational operators: `==`, then `~=` not equal (8:26)
- **9:28** `>` and `<` (10:00), then `>=` / `<=` (11:00)

## Lessons
- Luau's not-equal is ~= (not !=).
- Wrap the condition in parentheses when using not, or it applies to the first value only.

## Snippet (written for this vault)
```lua
if not (2 + 2 == 4) then print("never") end
if 4 ~= 5 and 3 <= 3 then print("true") end
```

## Keyframes (ffmpeg scene detection)
![[yt_udv7SG5ZTbQ_1.jpg]]
*and / or examples*

![[yt_udv7SG5ZTbQ_2.jpg]]
*Relational operators*

## Skills
- Skill - Scripting (Luau)

## In my existing vault
- Luau Common Gotchas

Back to Second Brain Home
