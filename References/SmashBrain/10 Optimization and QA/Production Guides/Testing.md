---
title: Testing
tags: [workflow, testing]
date: 2026-10-10
---
# Testing

## QAUlt188 harness
- `ServerStorage.QAUlt188` is a ModuleScript that runs any ultimate's cutscene director headless in Edit mode, start to finish, and reports errors.
- Use: `require(game.ServerStorage.QAUlt188:Clone())(...)` from MCP `execute_luau`. Clone it so each run gets a fresh module.
- On 2026-10-10 all 23 ultimates passed. It checks crashes and cleanup, not looks.

## Playtests
- Start and stop with Studio's toolbar Play/Stop (or F5 / Shift+F5) via computer use; the MCP `start/stop_playtest` calls are unreliable. Check whether a playtest is running before assuming.
- Runtime code can be tested with a temporary LocalScript plus a playtest; delete it afterwards.
- Tell the owner before starting or stopping playtests; don't click while the owner is playing.
- Windows text-input pop-ups (`TextInputHost`) can steal focus and block clicks; ask the owner to click Studio's title bar.
- Large places (about 20 GB) cannot start a playtest; free memory first.

## What the MCP can and can't do
- **Can:** read and edit scripts and instances in Edit mode, run Luau in Edit mode, capture viewport screenshots (needs Allow Mesh / Image APIs).
- **Can't:** reach the play DataModels (client and server targets time out). Use Studio's command bar during a playtest instead.
- Never `require` game modules (FX135, Cues...) from `execute_luau`: they yield on the game clock, time out and get retried, leaving duplicate clones.
- If ChangeHistory is stuck recording, `edit_script_lines` hangs and lands stale writes later. Edit with exact `Source =` replacement and restart Studio after saving.

## Visual effect checks (2026-10-10)
- Spawn stand-ins on a sky platform from a temporary server script and pose them with CombatPose attributes; add a temporary LocalScript that fixes the camera (Scriptable) and hides ScreenGuis. Remove both afterwards (ZZ* names).
- Place stand-ins with `PrimaryPart` + `SetPrimaryPartCFrame`, not `PivotTo`: PivotTo sank cloned characters 2 studs and hid every leg/hand effect.
- MCP `start_playtest` often claims success without starting, or says a test is already running. Reliable: computer-use, focus Studio, press F5; Stop = the red button left of the toolbar (about 452,37 on this layout).
- Client errors can be sent to a temporary server listener (Request remote) and posted to a local receiver; MCP cannot read client output.

Related: [Helper agents](../../14%20Studio%20Production/Workflows/Helper%20agents.md), [Open issues](../../99%20Vault%20Administration/History/Open%20issues.md), [Workflows](../../14%20Studio%20Production/Workflows/INDEX.md)

## Gotcha (2026-10-10)
- A cloned character keeps a Humanoid, and a Humanoid turns limb collisions back on every frame. Visual clones of characters must use a no-collide collision group (Ghost189), not just CanCollide=false.
- Screenshots of Studio can't see the playtest while Roblox Player is open on top; the owner's own playtest is the reliable check then.
- Presentation087 (health bars) and CapePhysics089 attach to ANY model with a Humanoid anywhere in workspace, including under the Camera. Visual clones must be skipped by name (SpeedGhost189) or carry no Humanoid.
- FX135 `ghost()` and other F.* effects silently do nothing when `F.Busy()` (more than 1500 live tracked parts, common in the lobby). For effects that must always show, don't route them through F.Busy-gated helpers.
- On-screen debug labels can cover game menus and block test clicks; keep them small and in a corner.
- Game code can't read Script.Source at runtime (only plugins/MCP can). Any lookup of module data must require() it.
