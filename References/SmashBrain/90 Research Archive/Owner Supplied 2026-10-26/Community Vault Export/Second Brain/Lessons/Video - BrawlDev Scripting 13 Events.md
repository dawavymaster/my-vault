> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=Wp3WhFo-km4"
channel: "BrawlDev"
length: "12:07"
---
# Video - BrawlDev Scripting 13 Events

**Video:** Events - Roblox Beginners Scripting Tutorial #13 (2025) by BrawlDev (12:07)
**Source:** https://www.youtube.com/watch?v=Wp3WhFo-km4
**Wishlist:** BrawlDev playlist item 13
**Coverage:** full

Part of the BrawlDev Roblox Beginners Scripting 2025 series; see Skill - Scripting (Luau) for the full order.

## Summary
Running code when something happens, with two built-in events: PlayerAdded and Touched.

## Steps with timestamps
- **2:10** `game.Players.PlayerAdded:Connect(function(player) ... end)`
- **3:45** The function receives the player who joined
- **6:00** `part.Touched` fires when another part touches it; the argument is that other part (6:16)
- **8:45** Touching with your character reports body parts (Head, UpperTorso...)
- **10:00** Debounce: a true/false flag so the code doesn't run 20 times per touch (10:45)

## Lessons
- Touched fires many times per contact; always debounce.
- Disconnect connections you no longer need (memory leaks).

## Snippet (written for this vault)
```lua
local debounce = false
part.Touched:Connect(function(hit)
	if debounce then return end
	debounce = true
	print(hit.Name .. " touched me")
	task.wait(1)
	debounce = false
end)
```

## Keyframes (ffmpeg scene detection)
![[yt_Wp3WhFo-km4_1.jpg]]
*PlayerAdded*

![[yt_Wp3WhFo-km4_2.jpg]]
*Touched event*

## Skills
- Skill - Scripting (Luau)
- Skill - Bug Fixing and Debugging

## In my existing vault
- RBXScriptSignal Connections
- Script Memory Leaks

Back to Second Brain Home
