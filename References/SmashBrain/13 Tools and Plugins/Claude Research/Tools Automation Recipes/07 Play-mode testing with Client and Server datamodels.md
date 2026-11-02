---
title: "Play-mode testing with Client and Server datamodels"
tags: [tools, studio, mcp, playtest, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Play-mode testing with Client and Server datamodels

## Purpose
Test runtime behaviour (combos, cooldowns, ultimates, UI) through the official MCP instead of clicking Play through computer use. Each check should leave evidence from the side that actually owns the behaviour.

## Mechanism
In a solo Play test, Studio runs two simulations: a client and a server. The official MCP's `get_studio_state` lists which datamodels exist, and `execute_luau` targets one with `datamodel_type`:
- **Server:** authoritative health, damage, hit validation and server scripts.
- **Client:** the LocalPlayer, PlayerGui, camera, client effects and input.

Player-input tools (`character_navigation`, `user_keyboard_input`, `user_mouse_input`) are Client-only. `start_stop_play(is_start)` starts or stops a single-client Play session. Edits made during Play are discarded when it stops.

The vault's 2026-10 note "MCP can't reach play DataModels" was written about the **community** server. The official server documents Client and Server targets. Treat the old note as unverified for the official route until it has been tested.

## Recipe: an M1 combo smoke test
1. Preflight ([01](01%20Studio%20MCP%20session%20preflight.md)). Confirm the owner agreed to a playtest and isn't playing.
2. `start_stop_play(true)`, then poll `get_studio_state` until Client and Server both appear. Bound the wait: a large place (about 20 GB) cannot start Play at all.
3. Server probe: snapshot the starting state.
   ```lua
   local P = game:GetService("Players")
   local p = P:GetPlayers()[1]
   local h = p and p.Character and p.Character:FindFirstChildOfClass("Humanoid")
   return { players = #P:GetPlayers(), hp = h and h.Health, dummy = workspace:FindFirstChild("TrainingDummy") ~= nil }
   ```
4. Client: walk to the dummy with `character_navigation(instance_path = "game.Workspace.TrainingDummy")`.
5. Client: press the combat input. Mouse-button M1 goes through `user_mouse_input`. Ability keys use `user_keyboard_input` with `keyPress` on X, C, V or G and `wait` steps (0 to 10000 ms) between them.
6. Server probe: read the dummy's health and the hero's cooldown attributes again. A pass is a health drop and the cooldown set. A health drop with no cooldown is a bug.
7. `get_console_output`: look for errors raised during the window.
8. Optional picture: a capture from a fixed camera ([10](10%20screen_capture%20verification%20loop.md)).
9. `start_stop_play(false)`, then confirm `get_studio_state` is back to Edit.

## Applying it to SMASH
- Respect combat rules while testing:
  - G-only stun, knockdown and control denial;
  - the short M1 and parry exceptions;
  - the X/C/V grab limits.
  A test that shows a stun from X has found a rule violation. Report it rather than smoothing it over.
- Visual effects need motion review, not just a log line. Use the capture loop and the owner's own playtest for fluidity claims (vault rule: stills cannot establish fluidity).
- Keep using the temporary LocalScript or server-listener patterns from the Testing note when MCP Client execution is unavailable.

## Failure checklist
- Waiting for the datamodels with no deadline.
- Running Server code that expects `LocalPlayer`, or Client code that touches ServerStorage.
- Treating keyboard input as delivered without checking a state change.
- Leaving Play running at the end.
- Writing fixes during Play. They vanish when Play stops.
- Claiming a VFX looked right from a console log.

## Sources
- [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes): client/server toggle, colour-coded output, and that stopping resets the scene. Read on 2026-10-25.
- [Studio MCP](https://create.roblox.com/docs/studio/mcp): `execute_luau` targets Edit, Client or Server; playtest tools; player input simulation.
- Schemas for `character_navigation`, `user_keyboard_input` (a 0 to 10000 ms wait step, the KeyCode enum) and `start_stop_play`.
- [Testing workflow](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md): earlier community-route limitations and the large-place warning.

## Evidence limits
This route has not yet been tested on SMASH. Input-tool latency and whether the input reaches custom input handlers (ContextActionService versus UserInputService) are unknown.

## Next exercise
On a training dummy, run steps 2 to 9 once. Record whether the Client and Server targets answered, the time each step took, and whether keyPress X reached the ability handler.

Related: [Track P index](INDEX.md) · [08 multi-client](08%20Multi-client%20tests%20with%20StudioTestService.md) · [09 VirtualInput](09%20VirtualInput%20scripted%20combat%20input.md) · [F41 multi-client testing](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/41%20Multi-client%20and%20network%20testing.md)
