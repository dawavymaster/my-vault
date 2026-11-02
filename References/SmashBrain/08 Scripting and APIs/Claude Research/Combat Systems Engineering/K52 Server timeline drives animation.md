---
title: K52 Server timeline drives animation
tags: [research, combat, animation, networking, sync]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K52 Server timeline drives animation

**Purpose:** the synchronization contract between server move timings and client animations: the server timeline is authoritative; animations are authored or time-warped to match it; markers drive presentation only.

## Mechanism

Two clocks exist for every move: the **server timeline** (startup, active, recovery deadlines from move data) and each client's **animation playback**. They cannot be the same clock: the server does not render, clients start late by their latency, animators may be throttled, and `AnimationTrack.Length` reads 0 until the asset loads. So:
- The server never waits for an animation event to open a hit window.
- Each move's animation has its contact pose at the same time offset as the server's contact time (authored that way, or played with a speed factor computed from the data).
- Animation markers (`GetMarkerReachedSignal`) fire presentation (whoosh, trail on, impact flash if confirmed), each with a parameter string.
- If an animation is late or missing, presentation degrades; gameplay does not change.

## Luau sketch (client)

```lua
--!strict
-- Play a move so that its "Contact" marker lands at the server's contact time.
local function playSynced(animator: Animator, anim: Animation, contactAtAnim: number,
	contactAtServer: number, serverStart: number)
	local track = animator:GetTrackByAnimationId(anim.AnimationId) or animator:LoadAnimation(anim)
	local speed = contactAtAnim / math.max(contactAtServer, 1e-3)
	track:Play(0.05, 1, speed)
	local late = workspace:GetServerTimeNow() - serverStart
	if late > 0 then track.TimePosition = math.min(late * speed, contactAtAnim * 0.9) end -- skip wind-up if late
	return track
end
```

`contactAtAnim` comes from move data (measured once from the animation), not from `track.Length`, which can be 0 before loading.

## Application to Smash Universe

- Matches existing practice: Animations 323 time-warps purchased strikes so their impact frame lands on the server contact time (`HeroCatalog084 m1.contacts`); track A's marker note gives the marker set.
- The 2026-10-17 directive says preserve approved locomotion; this contract only touches attack tracks.
- Preload attack animations at spawn (`LoadAnimation` early; `ContentProvider:PreloadAsync` in the loading screen already exists for visible assets) so `Length` and markers are ready for the first M1.

## Failure checklist
- Server `GetMarkerReachedSignal` used to apply damage.
- Speed computed from `track.Length` before load (division by zero or huge speed).
- Late clients playing the full wind-up after the hit already landed.
- Two sources of contact time (cue module and server pack) disagreeing.

## Sources
- [Animation events](https://create.roblox.com/docs/animation/events) (read).
- [AnimationTrack reference: Length, GetMarkerReachedSignal](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack) (read).
- [Animator reference: EvaluationThrottled](https://create.roblox.com/docs/reference/engine/classes/Animator) (read).
- [A31 Markers and hit-frame synchronization](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/31%20Markers%20and%20hit-frame%20synchronization.md) and [Animations 323](../../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md) (vault, read A31 header).

## Evidence limits
`TimePosition` skipping behavior with fades not tested.

## Next exercise
For one hero, compare the measured contact frame of each M1 animation with the server contact time in move data and list mismatches over 1 frame (17 ms).

Related: [K Combat Systems Engineering](INDEX.md) · [K54 Late-start animation for remote viewers](K54%20Late-start%20animation%20for%20remote%20viewers.md) · [K53 Animation replication facts](K53%20Animation%20replication%20facts.md)
