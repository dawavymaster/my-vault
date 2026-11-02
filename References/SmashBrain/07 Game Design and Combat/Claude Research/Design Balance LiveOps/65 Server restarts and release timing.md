---
title: "Server restarts and release timing"
tags: [research, liveops, release, roblox]
date: 2026-10-25
status: research-complete-implementation-false
---
# Server restarts and release timing

**Purpose.** Ship SMASH updates without dropping players mid-round or splitting the population across versions, and pick release times that suit Roblox traffic patterns.

## Mechanism
Roblox Release game updates:
- Publishing does not move players off old servers. Either let old servers empty naturally (non-disruptive, but versions coexist for a long time, risky if the save format changed) or restart servers.
- **Restart servers** in Creator Hub > Configurations > Server management: choose places; option **Restart only servers with outdated versions** (recommended); option **Delay server restart** from 1 to 60 minutes (bleed-off). Roblox stops matchmaking into those servers, waits, then teleports everyone from one old server together into a new-version server.
- `DataModel.ServerRestartScheduled` fires on affected servers with the restart time, a reason (`DeveloperUpdate` or `RobloxMaintenance`) and optional attributes, so the game can show a countdown, save progress, or move players at a good moment.
- For time-sensitive releases, deploy early behind a **config** flag, then flip it ([44](44%20Experiments%20and%20configs%20for%20safe%20tuning.md)).
Discovery notes weekly seasonality (Home traffic usually peaks Saturday) plus summer and holiday cycles.

## Application to Smash Universe
- Listen for `ServerRestartScheduled` and show "Update in N minutes: finish your round" in the HUD; don't start a new round if the restart lands mid-round; force a final save of Credits and quest progress before the teleport (SMASH already flushes quest progress on leave, [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md)).
- Use a delay of about 6-7 minutes: one 5:00 round plus results.
- Release on a weekday (for example Tuesday to Thursday, early in the main audience's afternoon) so issues surface before Saturday's peak.
- Event content: publish days early with the event flag off, then turn it on at the announced time; avoids a restart at the exact moment the event starts.
- After a save-format change, always restart outdated servers (mixed versions could corrupt profiles).

## Failure checklist
- [ ] Restarting all servers, including already-updated ones.
- [ ] No in-game warning; players lose a round's rewards.
- [ ] A new round starts seconds before shutdown.
- [ ] Save-format change shipped without restarting old servers.
- [ ] Big releases on Saturday morning.

## Sources
- Roblox, Release game updates: https://create.roblox.com/docs/projects/update-games. Read in full.
- Roblox, Discovery (weekly and holiday seasonality): https://create.roblox.com/docs/discovery. Read.
- Local: [Data and persistence](../../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md), [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md), [Release annotations and observation windows](../../Development%20Studies/Analytics%20and%20live%20operations/Release%20annotations%20and%20observation%20windows.md).

## Evidence limits
The weekday release window is a proposal; SMASH's own hourly traffic curve was not viewed. No automatic publishing is authorised; releases remain the owner's action.

## Next exercise
Look at SMASH's concurrent-player chart by hour and weekday (owner screenshot) and pick the actual quietest weekday window.

Related: [Track L index](INDEX.md) · [25 Patch cadence](25%20Patch%20cadence%20hotfix%20minor%20and%20major.md) · [66 Calendar](66%20Live-ops%20calendar%20template.md) · [Converge a release around completion obligations](../../Studio%20Mastery/Player%20Experience%20and%20Production/52%20Converge%20a%20release%20around%20completion%20obligations.md)
