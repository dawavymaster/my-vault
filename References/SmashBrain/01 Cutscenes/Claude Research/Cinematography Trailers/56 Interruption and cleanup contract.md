---
title: "Interruption and cleanup contract"
tags: [research, roblox, camera, cleanup, robustness, claude-campaign, track-j]
date: 2026-10-25
---

# Interruption and cleanup contract

**Purpose:** a list of every way a SMASH cutscene can end early, and the one cleanup path they all route through, so no exit leaves a frozen player, a Scriptable camera or leftover effects.

## Exit events (client view)

| Event | Detected by | Notes |
|---|---|---|
| Normal completion | track time ≥ end | the common path |
| Server abort | an "Arena changed" message (MapGeneration change, MapReady false, a side enters the lobby) | already exists in UltimateService101 |
| Local character died or respawned | `Humanoid.Died`, `player.CharacterAdded` | subject must move to the new character |
| Victim died or left | server message or Players.PlayerRemoving | cutscene can continue on doubles, but end gracefully |
| Round ends or match flow changes | RoundPhase attribute changes | lobby transition must win |
| Player opens a menu | lobby UI events | SMASH blocks the M menu in matches, so ignore or queue it |
| Teleport or kick | teleport events | best effort only |
| Asset failed to load | animation load timeout | fall back to a simple shot (the Knowledge interruption fallback note) |
| Script error inside the director | `pcall` around per-frame work | error goes to finish("error"), never a stuck state |

## Contract
1. **One session, one finish.** A `CinematicSession` has a `finish(reason)` that's idempotent (it runs once), and all exits call it.
2. **Use a cleanup bag.** Every connection, binding name, tween, instance (doubles, sets, emitters, post effects, ScreenGui bars) and lease is registered *when created*. `finish` disconnects and destroys everything in the bag. This mirrors Track D's pooling and lifecycle advice for VFX.
3. **Timeout watchdog.** If the session is still alive at `expectedEnd + 2 s`, force `finish("timeout")`.
4. **Restore order** as in note 55 (composition only for normal completion; on aborts, skip the blend and restore immediately).
5. **Fallback shot.** For an abort mid-spectacle, cut to a gameplay-matched wide (or simply release) rather than freezing on a remote set.
6. **Server truth wins.** The client never decides damage or positions. On abort the server state is authoritative, and the client just presents it.

## Sketch (untested)

```lua
local Session = {}
Session.__index = Session
function Session.new() return setmetatable({ bag = {}, done = false }, Session) end
function Session:add(item) table.insert(self.bag, item); return item end
function Session:finish(reason: string)
	if self.done then return end
	self.done = true
	for i = #self.bag, 1, -1 do
		local it = self.bag[i]
		if typeof(it) == "RBXScriptConnection" then it:Disconnect()
		elseif typeof(it) == "Instance" then
			if it:IsA("Tween") then it:Cancel() end -- stop writing before destroy
			it:Destroy()
		elseif typeof(it) == "function" then pcall(it) end -- e.g. unbind, restore lighting, release lease
	end
	table.clear(self.bag)
	-- then: restore snapshot (note 55), log reason
end
```

## Failure checklist
- [ ] Any exit path that bypasses finish().
- [ ] Instances created but not registered in the bag.
- [ ] Restores that assume the old character still exists.
- [ ] No watchdog.
- [ ] Errors in the per-frame callback leave the binding running and erroring every frame.

## Sources (what was read)
- Vault: [Ultimates and cutscenes system](../../SMASH%20Production/Ultimates%20and%20cutscenes%20system.md) (abort conditions, CinematicUntil), [Cinematic interruption with a useful fallback shot](../../Development%20Studies/Cinematography/Cinematic%20interruption%20with%20a%20useful%20fallback%20shot.md), [Track D pooling, cleanup and lifecycle](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/24%20Pooling%20cleanup%20and%20lifecycle.md).
- Roblox `RunService.yaml` (UnbindFromRenderStep) (official).

## Evidence limits
This is a design contract. SMASH's current handling wasn't audited in this session.

## Next exercise
In a test copy, trigger each exit event in the table during an ultimate and confirm: camera restored, movement restored, no cinematic instances left (count descendants before and after).

Related: [Handing the camera back](55%20Handing%20the%20camera%20back%20to%20gameplay.md) · [Render-step priority](54%20Render-step%20priority%20and%20camera%20conflicts.md) · [Shot exits and interruption](../../Studio%20Mastery/Cinematics%20and%20R6%20Combat/15%20Shot%20exits%20and%20interruption%20need%20explicit%20state%20outcomes.md) · [INDEX](INDEX.md)
