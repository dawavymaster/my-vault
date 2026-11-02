> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [deep-dive, type/technique, source/youtube, game-design, analytics, luau]
created: 2026-10-23
source: https://www.youtube.com/@TizzyRBLX12
videos: [_JyiKfNNqls, LZOohZHsJus, HFcegpPPvpI, TVdqb9O0RMw, pu2o80prNV8]
---
# TizzyRBLX12 - Onboarding and First Session

Part of [[TizzyRBLX12 Channel Overview]] · Hubs: Skill - Game Design · Extras - Analytics · Guide - RemoteEvent Security and Server Validation

**Main sources:** [3 Viral Games in a Row](https://www.youtube.com/watch?v=_JyiKfNNqls), [My Game Makes .../mo (38K CCU)](https://www.youtube.com/watch?v=LZOohZHsJus), [Improve Your Stats FAST](https://www.youtube.com/watch?v=HFcegpPPvpI).

## Why it matters
Under Roblox's June 2026 metric changes (see [[TizzyRBLX12 - Stats Algorithm and Iteration Loop]]), **first-play bounce rate** (players who leave in the first ~60 s and ~61–180 s) and **D1 retention** are both judged against similar games. Bad onboarding throttles impressions even when the game itself is good. The channel credits most of its stat jumps to onboarding fixes.

## The rules
1. **Deliver the title's promise in the first 30 seconds.** If the thumbnail says "steal", the player steals in the first half-minute.
2. **Open with your most engaging mechanic.** Don't save the fun for later.
3. **First tutorial step signals the threat or goal.** Example: "lock your base" tells you right away that people can steal from you.
4. **Show, don't tell.** Kids don't read: no text walls. Use arrows, a glowing path, a beam to the target, and a one-word label.
5. **First 90 seconds = zero friction.** Auto-equip the first tool, pre-fill the first resource, skip menus.
6. **One mechanic at a time.** No context-switching between systems in the first session.
7. **Contextual tutorials later.** Teach a system *when it first becomes relevant* (e.g. at 1,000 cash teach trails, and when the plot fills up teach the plot upgrade), not all at once on join.
8. **A "wow" moment early.** A big first pull, a flashy first reveal or a short cutscene. The channel says cutscenes lowered bounce rate.
9. **Track every step and slice by device.** One funnel step dropped badly on console only, and it turned out to be a console bug. Test on a fresh alt account on phone, tablet and console.
10. **Watch "new user first session retention"** in Engagement, not just total playtime.

## Luau illustration 1: onboarding funnel steps
*Original example written for the vault. Not from the channel, not run. API verified on create.roblox.com/docs: `AnalyticsService:LogOnboardingFunnelStepEvent(player, step, stepName, customFields?)`.*

```lua
-- ModuleScript in ServerScriptService, named "Onboarding"
local Players = game:GetService("Players")
local AnalyticsService = game:GetService("AnalyticsService")

local STEPS = { "Joined", "GrabbedFirstItem", "BankedFirstItem", "LockedBase", "BoughtFirstUpgrade" }
local STEP_INDEX = {}
for i, name in STEPS do
	STEP_INDEX[name] = i
end

local reached = {} -- [Player] = last step logged this session

local Onboarding = {}

-- Call from your gameplay scripts, e.g. Onboarding.reach(player, "LockedBase")
function Onboarding.reach(player: Player, stepName: string)
	local index = STEP_INDEX[stepName]
	if not index then
		warn("Unknown onboarding step", stepName)
		return
	end
	local last = reached[player] or 0
	if index ~= last + 1 then
		return -- only log steps in order and only once each
	end
	reached[player] = index
	AnalyticsService:LogOnboardingFunnelStepEvent(player, index, stepName)
end

Players.PlayerAdded:Connect(function(player)
	-- Ideally only for players with no saved "OnboardingDone" flag (use your save system)
	Onboarding.reach(player, "Joined")
end)

Players.PlayerRemoving:Connect(function(player)
	reached[player] = nil
end)

return Onboarding
```
In Creator Hub → Analytics → Funnels, look for the **single biggest drop between two steps**. That step is your next hypothesis.

## Luau illustration 2: contextual tips that fire once
*Original example. Verified: `Instance:GetAttributeChangedSignal`, `Instance:SetAttribute/GetAttribute`, `RemoteEvent:FireClient`, `Players.PlayerAdded`.*

```lua
-- Script in ServerScriptService. Assumes your economy keeps "Cash" and "PlotFull"
-- as attributes on the Player, and a RemoteEvent "ShowTip" in ReplicatedStorage.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ShowTip = ReplicatedStorage:WaitForChild("ShowTip")

local TIPS = {
	{ id = "Trails", watch = "Cash", ready = function(p) return (p:GetAttribute("Cash") or 0) >= 1000 end },
	{ id = "PlotUpgrade", watch = "PlotFull", ready = function(p) return p:GetAttribute("PlotFull") == true end },
}

local function check(player: Player)
	for _, tip in TIPS do
		local flag = "TipShown_" .. tip.id
		if not player:GetAttribute(flag) and tip.ready(player) then
			player:SetAttribute(flag, true) -- once per session; save it if it should be once ever
			ShowTip:FireClient(player, tip.id) -- client plays an arrow + one-word label
		end
	end
end

Players.PlayerAdded:Connect(function(player)
	for _, tip in TIPS do
		player:GetAttributeChangedSignal(tip.watch):Connect(function()
			check(player)
		end)
	end
end)
```
The client listens with `ShowTip.OnClientEvent` and points at the shop or upgrade button. Keep the server as the one that decides *when*. The client only displays.

## Quick test protocol (from the channel)
- Fresh alt account, phone first, then console. Time the first 30 s and 90 s with a stopwatch.
- Ask: "Did I do the thumbnail's verb yet? Did I read anything? Did I have to open a menu?"
- Pay a few testers to record their very first session (see [[TizzyRBLX12 - Progression and Economy Tuning]]).
