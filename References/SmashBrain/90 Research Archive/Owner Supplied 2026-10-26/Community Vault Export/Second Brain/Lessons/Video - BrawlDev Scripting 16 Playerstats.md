> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=FPo3UNTfk-w"
channel: "BrawlDev"
length: "12:20"
---
# Video - BrawlDev Scripting 16 Playerstats

**Video:** Playerstats - Roblox Beginners Scripting Tutorial #16 (2025) by BrawlDev (12:20)
**Source:** https://www.youtube.com/watch?v=FPo3UNTfk-w
**Wishlist:** BrawlDev playlist item 16
**Coverage:** full

Part of the BrawlDev Roblox Beginners Scripting 2025 series; see Skill - Scripting (Luau) for the full order.

## Summary
Creating instances from code, then the leaderboard (leaderstats).

## Steps with timestamps
- **1:15** An instance is any object in the game
- **2:30** `Instance.new("Part")`, set Name (3:45) and Parent (where it goes, 3:27)
- **5:00** Value objects: StringValue, IntValue...
- **6:15** Players service holds a Player object for everyone in the server
- **7:14** PlayerAdded: create a Folder named exactly `leaderstats` inside the player (7:30)
- **9:07** Add an IntValue named Coins to it; it shows top-right
- **11:15** Change `coins.Value`, not the coins object itself

## Lessons
- leaderstats only displays values; saving needs a DataStore (see Guide - ProfileStore Save System).
- Stats show in the order you add them, unless you add an `IsPrimary` BoolValue or a `Priority` NumberValue (official docs).

## Snippet (written for this vault)
```lua
game.Players.PlayerAdded:Connect(function(plr)
	local ls = Instance.new("Folder")
	ls.Name = "leaderstats"
	ls.Parent = plr
	local coins = Instance.new("IntValue")
	coins.Name = "Coins"
	coins.Parent = ls
end)
```

## Keyframes (ffmpeg scene detection)
![[yt_FPo3UNTfk-w_1.jpg]]
*leaderstats code*

![[yt_FPo3UNTfk-w_2.jpg]]
*Leaderboard in game*

## Skills
- Skill - Scripting (Luau)
- Skill - Data Saving

## In my existing vault
- Leaderstats Convention
- Instance.new and Parent

Back to Second Brain Home
