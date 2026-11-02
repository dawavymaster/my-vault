> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/sentinelcore/roblox-skills"
---
# Repo - sentinelcore roblox-skills

**Source:** https://github.com/sentinelcore/roblox-skills

## What it is
A small set of AI-agent skills: monetization, datastores, remote events, GUI and security.

## Key concepts and lessons
- Monetization: Game Passes, Developer Products, UGC, Premium Payouts, DevEx.
- DataStores: Get/Set/UpdateAsync, retries, saving on PlayerRemoving + BindToClose, OrderedDataStores for leaderboards, data versioning.
- Remotes: RemoteEvent / RemoteFunction / UnreliableRemoteEvent and **server-side validation** (distance, cooldown, type checks).
- GUI: ScreenGui/SurfaceGui/BillboardGui, UDim2 scale sizing, TweenService.

## APIs and patterns
- game:BindToClose
- UnreliableRemoteEvent
- OrderedDataStore:GetSortedAsync

## Snippet (written for this vault, not copied)
```lua
remote.OnServerEvent:Connect(function(plr, target)
	if typeof(target) ~= "Instance" or not target:IsA("BasePart") then return end
	local root = plr.Character and plr.Character:FindFirstChild("HumanoidRootPart")
	if not root then return end
	if (root.Position - target.Position).Magnitude > 12 then return end
	-- safe to act
end)
-- more: Guide - RemoteEvent Security and Server Validation
```

## Skills
- Skill - Monetization
- Skill - Data Saving
- Skill - Networking and Client-Server
- Skill - Security and Anti-Exploit
- Skill - UI and GUI
- Skill - AI-Assisted Dev

## Related
- [[Repo - roblox-suite (AI skills)]]
- [[Repo - ProfileStore]]

## In my existing vault
- Remote Argument Validation
- Rate Limiting Remotes
- Game Passes
- Developer Products
- Leaderstats Convention

Back to Second Brain Home
