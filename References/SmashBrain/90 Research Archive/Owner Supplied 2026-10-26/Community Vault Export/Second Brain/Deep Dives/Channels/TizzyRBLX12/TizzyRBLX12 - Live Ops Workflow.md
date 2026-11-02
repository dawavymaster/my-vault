> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [deep-dive, type/technique, source/youtube, live-ops, analytics, luau]
created: 2026-10-23
source: https://www.youtube.com/@TizzyRBLX12
videos: [TVdqb9O0RMw, _JyiKfNNqls, EZzztgpSaTU, HFcegpPPvpI]
---
# TizzyRBLX12 - Live Ops Workflow

Part of [[TizzyRBLX12 Channel Overview]] · Hubs: Extras - Analytics · Extras - Publishing Growth · Guide - ProximityPrompts

**Main source:** [How I Keep My Game Alive (Live Ops Tutorial)](https://www.youtube.com/watch?v=TVdqb9O0RMw). Also: [3 Viral Games in a Row](https://www.youtube.com/watch?v=_JyiKfNNqls) and [.../mo, here's what I learned](https://www.youtube.com/watch?v=EZzztgpSaTU).

## Two kinds of updates
- **Patches:** daily or as needed. Bugs, balance, small QoL.
- **Weekly updates:** each one aims at **one specific metric** (see [[TizzyRBLX12 - Stats Algorithm and Iteration Loop]]). Gameplay before monetization.

## Three data sources
1. **Qualitative:** bug reports in the community server, the group forum, the **Creator Hub Feedback tab** (it has an AI summary of comments), an **in-game feedback mailbox**, watching low-view YouTube playthroughs (often kids on iPads, which is the real audience), and playing your own game a lot ("if you're not near the top of your own playtime leaderboard, you're not testing enough").
2. **Quantitative:** funnels, retention, bounce, monetization tabs.
3. **Competitor research:** the "benchmark experiences with similar players" list. Ask core players which other games they play, and check which community-server tags your core players wear.

## Weekly cadence (as shown on the whiteboard)
| Day | Work |
|---|---|
| Sat | launch the week's update. Plan the next one from the data. |
| Sun | assign tasks |
| Mon–Wed | build |
| Thu | feature-complete |
| Fri | internal playtest plus a **core testers group** playtest on the test place |

## Rules
- Keep a **published test place** separate from live, and send testers links to it.
- Have a **dedicated tester group before launch**. The channel wishes it had done this sooner.
- Be patient with data (24–72 h) but move fast on obvious bugs.

## Luau illustration: in-game feedback mailbox
*Original example, not run. Verified: `ProximityPrompt.Triggered(playerWhoTriggered)`, `ProximityPrompt.ActionText/ObjectText/HoldDuration`, `RemoteEvent:FireClient`.*

```lua
-- Script inside a "Mailbox" Part in Workspace. Needs a RemoteEvent "OpenFeedback" in ReplicatedStorage.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local OpenFeedback = ReplicatedStorage:WaitForChild("OpenFeedback")

local prompt = Instance.new("ProximityPrompt")
prompt.ActionText = "Send feedback"
prompt.ObjectText = "Mailbox"
prompt.HoldDuration = 0.3
prompt.Parent = script.Parent

prompt.Triggered:Connect(function(player)
	OpenFeedback:FireClient(player) -- client shows a small text box + category buttons
end)
```
**Design notes:**
- Put the mailbox near spawn or a busy spot.
- Use preset categories ("bug", "too hard", "idea") so kids can answer with one tap.
- When the text comes back to the server, rate-limit it per player and store it privately for the team. Never display player-written text to other players unless it has gone through Roblox text filtering. See Guide - RemoteEvent Security and Server Validation for validating what the client sends.
