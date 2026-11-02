---
title: "Multi-client tests with StudioTestService"
tags: [tools, studio, testing, multiplayer, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Multi-client tests with StudioTestService

## Purpose
SMASH is a fighting game: almost every bug that matters involves two players, such as hit registration, grabs, replication of effects and the TAB scoreboard. This recipe runs scripted two-client tests that start, pass arguments, end themselves and return a verdict, with no manual clicking.

## Mechanism
`StudioTestService` is a Studio-only service for plugin-driven tests. The documented members are:
- `ExecuteMultiplayerTestAsync(numPlayers, args)`: called from a plugin. It launches one server with 1 to 8 client DataModels, **yields until the test ends**, and returns whatever the server passed to `EndTest`. Only one multiplayer session can run per Studio instance.
- `ExecutePlayModeAsync(args)` and `ExecuteRunModeAsync(args)`: solo Play and Run equivalents.
- `GetTestArgs()`: read inside the test by the server or client scripts.
- `EndTest(value)`: called from the server to finish and return the value.
- `AddPlayers(n)`: server-side, adds clients mid-test (staggered joins).
- `LeaveTest()` and `CanLeaveTest()`: client-side disconnects.
- `EditModeActive`: plugin-only; true while Studio is idle in Edit.

The reference says these complement MCP `start_stop_play`, which only starts a single Play client.

The community MCP offers a quicker path: `start_playtest(mode, numPlayers)` runs server plus N clients through TestService, and `get_playtest_output(target = "client-2")` reads each side.

## Recipe: a two-player M1 trade test
Three pieces, all temporary and ZZ-named:
1. **Launcher** (plugin context; MCP Edit execution may stand in, untested):
   ```lua
   local STS = game:GetService("StudioTestService")
   local result = STS:ExecuteMultiplayerTestAsync(2, { case = "m1_trade", seconds = 8 })
   return result
   ```
   This blocks until the test ends. In a real plugin, wrap it in `task.spawn` so the plugin stays responsive.
2. **Server driver** (`ServerScriptService.ZZ_TestDriver`, active only when test args exist):
   ```lua
   local STS = game:GetService("StudioTestService")
   local ok, args = pcall(function() return STS:GetTestArgs() end)
   if not ok or type(args) ~= "table" then return end
   local Players = game:GetService("Players")
   while #Players:GetPlayers() < 2 do task.wait(0.2) end
   task.wait(args.seconds)
   local report = {}
   for _, p in Players:GetPlayers() do
       local h = p.Character and p.Character:FindFirstChildOfClass("Humanoid")
       report[p.Name] = h and h.Health
   end
   STS:EndTest(report)
   ```
3. **Client actor** (`StarterPlayerScripts.ZZ_TestActor`): a client script that, when args exist, faces the other player and performs M1 through [VirtualInput](09%20VirtualInput%20scripted%20combat%20input.md).

The verdict comes back as the launcher's return value: both players' health after eight seconds of trading. Expected damage follows from the M1 frame data.

## Applying it to SMASH
- Scenarios worth scripting:
  - M1 trade (clash and priority);
  - grab on a blocking target;
  - G ultimate cutscene with a second client watching (does the cutscene lock only the right players?);
  - TAB list with humans and bots;
  - join during a cutscene (`AddPlayers(1)` mid-ultimate).
- The driver must be inert in live servers. `GetTestArgs` is Studio-only, and the pcall guard plus the ZZ naming keep it out of production. Delete the temporary scripts after the test.

## Failure checklist
- Calling `ExecuteMultiplayerTestAsync` while another session runs. Only one is allowed.
- Forgetting that the launcher yields, which freezes an MCP call until the test ends. Keep `seconds` short.
- A driver that never calls `EndTest`, so the test hangs. Always add a deadline.
- Leaving ZZ test scripts in the place, where they could ship.
- Over-reading a Studio multi-client result: there is no real network latency unless the Network Simulator is used ([F41](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/41%20Multi-client%20and%20network%20testing.md)).

## Sources
- [StudioTestService reference](https://create.roblox.com/docs/reference/engine/classes/StudioTestService): read as raw YAML on 2026-10-25. It covers the member list, the 1 to 8 client limit, yield behaviour, the three-script example and the comparison with MCP.
- [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes): the Scripted testing section lists StudioTestService, StudioDeviceSimulatorService and VirtualInput.
- Community `start_playtest` schema (numPlayers 1 to 8 through TestService).

## Evidence limits
This recipe is built from the reference only. Whether MCP Edit execution counts as a plugin caller for `ExecuteMultiplayerTestAsync` is unknown. A small local plugin may be needed, and installing one requires owner approval.

## Next exercise
In a scratch baseplate, run the documented three-script example (one client leaves, the server ends with "Success!"). Record whether MCP Edit execution can launch it.

Related: [Track P index](INDEX.md) · [07 Play-mode](07%20Play-mode%20testing%20with%20Client%20and%20Server%20datamodels.md) · [09 VirtualInput](09%20VirtualInput%20scripted%20combat%20input.md) · [F41](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/41%20Multi-client%20and%20network%20testing.md)
