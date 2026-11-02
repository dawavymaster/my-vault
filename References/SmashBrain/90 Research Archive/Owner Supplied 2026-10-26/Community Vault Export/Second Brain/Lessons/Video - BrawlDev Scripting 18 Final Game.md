> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, lesson/video]
source: "https://www.youtube.com/watch?v=72jPOsUr_Bc"
channel: "BrawlDev"
length: "23:58"
---
# Video - BrawlDev Scripting 18 Final Game

**Video:** Final Game - Roblox Beginners Scripting Tutorial #18 (2025) by BrawlDev (23:58)
**Source:** https://www.youtube.com/watch?v=72jPOsUr_Bc
**Wishlist:** BrawlDev playlist item 18
**Coverage:** full

Part of the BrawlDev Roblox Beginners Scripting 2025 series; see Skill - Scripting (Luau) for the full order.

## Summary
Capstone: a timed-button obby with gates, coins and leaderstats, using everything from the series.

## Steps with timestamps
- **1:15** Design: each stage has a button; touching it opens that stage's gate for a limited time (1:24)
- **3:45** Build a button part and a gate per stage, anchored (4:03); put them in Buttons and Gates folders (7:37)
- **8:38** One script loops the Buttons folder and connects Touched on each
- **9:44** Each button holds a BoolValue `Touched` and a NumberValue `Duration` (FindFirstChild to read them, 10:12)
- **12:01** Find the matching gate by name (`gates:FindFirstChild(button.Name)`), set Transparency and CanCollide false (13:05)
- **13:42** Countdown: `timer = duration.Value`, `while timer > 0 do timer -= 1 task.wait(1) end`, then close the gate
- **15:00** Coins: yellow Neon anchored parts with CanCollide off
- **16:15** leaderstats + Coins IntValue
- **17:37** Coin Touched: check for a Humanoid, find the player, +1 coin, set the coin's Transparency to 0.75 and mark it used (19:07)
- **21:15** Duplicate stages to extend the course

## Lessons
- Store per-object settings (Duration) in Value objects or Attributes so one script handles every button.
- Small finished games teach more than big unfinished ones.

## Snippet (written for this vault)
```lua
for _, button in workspace.Buttons:GetChildren() do
	button.Touched:Connect(function(hit)
		if button:GetAttribute("Active") then return end
		if not hit.Parent:FindFirstChild("Humanoid") then return end
		button:SetAttribute("Active", true)
		local gate = workspace.Gates[button.Name]
		gate.Transparency, gate.CanCollide = 0.8, false
		task.wait(button:GetAttribute("Duration") or 5)
		gate.Transparency, gate.CanCollide = 0, true
		button:SetAttribute("Active", false)
	end)
end
```

## Keyframes (ffmpeg scene detection)
![[yt_72jPOsUr_Bc_1.jpg]]
*Obby stages*

![[yt_72jPOsUr_Bc_2.jpg]]
*Gate button*

## Skills
- Skill - Scripting (Luau)
- Skill - Game Design
- Skill - Map Building

## In my existing vault
- Core Loop Design
- Leaderstats Convention

Back to Second Brain Home
