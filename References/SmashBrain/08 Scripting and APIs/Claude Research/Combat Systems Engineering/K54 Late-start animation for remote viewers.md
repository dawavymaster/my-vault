---
title: K54 Late-start animation for remote viewers
tags: [research, combat, animation, networking, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K54 Late-start animation for remote viewers

**Purpose:** when a remote viewer receives an attack cue late, start the animation part-way through so the decisive frames still line up with the server's hit, instead of playing the whole wind-up after the hit already happened.

## Mechanism

Rollback games solve a similar problem: when a remote action is learned late, the client skips the anticipation frames it missed but still shows the critical frames (SnapNet calls these "startup frames" that remote players may not see). With server cues carrying `serverStart`, each client knows exactly how late it is and can:
1. Compute `late = GetServerTimeNow() - serverStart`.
2. If `late` is small (under about 40 ms), play normally.
3. If `late` is less than the move's startup, jump `TimePosition` forward by `late` (scaled by playback speed) so the contact pose lands near the server contact time.
4. If `late` exceeds startup, start at the contact pose minus a few frames, so the viewer still sees the strike and recovery.
5. If `late` exceeds the whole move, skip the animation and show only the outcome (stun, impact).

This keeps visual timing honest without changing gameplay.

## Luau sketch (client)

```lua
--!strict
local function startLate(track: AnimationTrack, speed: number, startup: number, total: number, late: number)
	if late >= total then return false end -- too late: show outcome only
	track:Play(0.03, 1, speed)
	if late > 0.04 then
		local skip = math.min(late, startup - 0.05) -- keep ~3 frames of wind-up for readability
		if skip > 0 then track.TimePosition = skip * speed end
	end
	return true
end
```

## Application to Smash Universe

- Use for remote viewers of M1s and X/C/V attacks. The attacker's own client plays from the start (it predicted the move).
- G ultimates use the cinematic director's own phase sync (see vault note on cinematic synchronization), not this helper.
- Readability trade-off: very late viewers lose wind-up; that is honest, because the server hit already happened. Telegraphs for long moves should be designed longer than typical RTT ([K24](K24%20What%20remote%20viewers%20see.md)).

## Failure checklist
- Remote viewer plays full wind-up after the hit (victim sees the punch after their health bar drops).
- Skipping uses `track.Length` before load.
- Applying late-start to the attacker's own predicted animation.

## Sources
- [SnapNet part 2: startup frames during rollback](https://snapnet.dev/blog/netcode-architectures-part-2-rollback/) (read).
- [AnimationTrack reference](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack) (read; TimePosition and Length).
- [Workspace:GetServerTimeNow](https://create.roblox.com/docs/reference/engine/classes/Workspace) (read).

## Evidence limits
Not executed; the 40 ms threshold is a guess.

## Next exercise
Record a bystander client at the 3G preset watching an M1 with and without late-start, and review both at normal speed.

Related: [K Combat Systems Engineering](INDEX.md) · [K52 Server timeline drives animation](K52%20Server%20timeline%20drives%20animation.md) · [Cinematic synchronization with phase and cancellation](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Cinematic%20synchronization%20with%20phase%20and%20cancellation.md)
