> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [deep-dive, type/technique, source/youtube, game-design, economy, luau]
created: 2026-10-23
source: https://www.youtube.com/@TizzyRBLX12
videos: [LZOohZHsJus, nggNvUILQ1I, _JyiKfNNqls, HFcegpPPvpI, BNdHkeKRUdE]
---
# TizzyRBLX12 - Progression and Economy Tuning

Part of [[TizzyRBLX12 Channel Overview]] · Hubs: Skill - Game Design · [[Deep Dive - Simulator Collect Sell Rebirth Loop]] · Extras - Analytics

**Main sources:** [My Game Makes .../mo (38K CCU)](https://www.youtube.com/watch?v=LZOohZHsJus), [ANOTHER .../mo Game (13.1k CCU)](https://www.youtube.com/watch?v=nggNvUILQ1I), [3 Viral Games in a Row](https://www.youtube.com/watch?v=_JyiKfNNqls).

## Lessons
- **Track milestones, not just sessions.** Examples: first and second purchase of the main generator, plot-upgrade % reached, first rebirth. If 80% buy the first generator and 20% buy the second, that's where the curve is broken.
- **Pay testers for a written playthrough.** The channel pays playtesters (around 1–2K Robux each) to play ~3 hours and keep a timestamped doc: "bored at 0:40", "couldn't afford X", "didn't know what to do". QA-tester communities exist for hiring them.
- **Remove economy breakers.** In one game, auto-roll plus roll-speed upgrades let players skip the loop and the economy collapsed. The fix was to remove auto-roll and make rolls cost cash. When players can't afford a roll, that becomes a natural spend moment.
- **Tease the rare stuff.** A "roller" that visibly flashes rare and secret pets before you roll raised the paying conversion rate (the channel cites ~0.3% → ~0.75%). Players buy what they can see.
- **D1 / D7 questions:** "Is there a reason to come back tomorrow?" (daily rewards, offline earnings, timed events). "Is there a deeper goal by day 7?" (rebirth tiers, collection index, classes). Survival-style games use **classes** as a retention hook.
- **Don't show everything in hour one.** If players see all the content in the first hour, they're gone.
- **Avoid cash packs and overpowered items.** They break progression for everyone (see [[TizzyRBLX12 - Monetization Playbook]]).

## Luau illustration 1: log milestones as progression
*Original example, not run. Verified: `AnalyticsService:LogProgressionCompleteEvent(player, progressionPathName, level, levelName, customFields?)`.*

```lua
-- Server. Call when a player buys their Nth generator.
local AnalyticsService = game:GetService("AnalyticsService")

local MILESTONES = { [1] = "FirstGenerator", [2] = "SecondGenerator", [5] = "FiveGenerators", [10] = "TenGenerators" }

local function onGeneratorCountChanged(player: Player, count: number)
	local name = MILESTONES[count]
	if name then
		AnalyticsService:LogProgressionCompleteEvent(player, "Generators", count, name)
	end
end

return onGeneratorCountChanged
```

## Luau illustration 2: "Buy 1 / Buy Max" for an upgrade
*Original pure-Luau math, no engine API. Cost grows by `growth` each level.*

```lua
local function costAt(level: number, base: number, growth: number): number
	return math.floor(base * growth ^ level)
end

-- How many levels can the player afford right now, and for how much?
local function maxAffordable(cash: number, level: number, base: number, growth: number, cap: number?)
	local count, total = 0, 0
	local limit = cap or 500 -- safety cap so a huge balance can't loop forever
	while count < limit do
		local nextCost = costAt(level + count, base, growth)
		if total + nextCost > cash then
			break
		end
		total += nextCost
		count += 1
	end
	return count, total
end

-- Example: maxAffordable(5000, 3, 100, 1.15) -> number of levels, total price
```
Always compute and deduct on the **server**. The client just shows the preview number (see Guide - RemoteEvent Security and Server Validation).

## Tuning workflow (condensed)
1. Pick one milestone that drops off sharply.
2. Read the tester docs around that time.
3. Change one price or reward (e.g. −20% on the second generator) as a hypothesis.
4. Ship it and compare the milestone % after 24–72 h of data. Revert if it got worse.
