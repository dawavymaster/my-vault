---
title: K06 Animation under server authority
tags: [research, combat, animation, networking, server-authority]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K06 Animation under server authority

**Purpose:** record Roblox's rule against caching animation tracks when the simulation can rewind, and the lighter version of that rule Smash already needs today.

## Mechanism

When a predicted simulation rolls back, the engine rewinds animation state too. A script that loaded an `AnimationTrack` once at startup and keeps calling `AdjustSpeed` or `AdjustWeight` on it may be talking to a track that was stopped or replaced during the rewind, so the call has no visible effect. Roblox's guidance: store the animation id or `Animation` object, and ask the `Animator` for the live track each time with `Animator:GetTrackByAnimationId()` (the active track for that id, or nil) or `Animator:GetPlayingAnimationTracks()` (everything playing, fading or paused), loading a new track only when none exists. Animation-control logic must also run on both server and client in the shared simulation module, otherwise the two disagree and jitter.

`Animator.EvaluationThrottled` reports frames where the animator reused the previous pose because of level-of-detail throttling; `PreferLodEnabled = false` forces full evaluation. Procedural offsets layered on a throttled frame fight a stale pose.

## Application to Smash Universe

Smash runs animation on clients (`CityDirectionalAnimation`, `SpiderClient` poses) and the server calls `pose(target, ...)` helpers. Even without rollback, tracks get invalidated by respawn, costume swaps that rebuild the rig, and stream-out. So:
- Keep a table of `Animation` objects per move, not tracks; look up the live track when needed.
- On `CharacterAdded`, drop every cached track reference (generation change, see [K45](K45%20Death%20respawn%20and%20mid-move%20cancellation.md)).
- Never let a throttled frame drive a gameplay decision; animation is presentation ([K52](K52%20Server%20timeline%20drives%20animation.md)).
- For the hero currently fighting the camera owner, consider `PreferLodEnabled = false` only if a measured twitch is traced to throttling (see [EP03](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP03%20R6%20twitch%20from%20competing%20pose%20writers.md)); do not set it globally.

```lua
local function liveTrack(animator: Animator, anim: Animation): AnimationTrack
	return animator:GetTrackByAnimationId(anim.AnimationId) or animator:LoadAnimation(anim)
end
```

## Failure checklist
- A module-level `tracks` table that survives respawn.
- `AdjustSpeed` on a track whose `IsPlaying` is false with no fallback.
- Disabling LOD on every animator to "fix" a twitch without measurement.

## Sources
- [Server authority techniques](https://create.roblox.com/docs/projects/server-authority/techniques): read "Writing animation code".
- [Animator reference](https://create.roblox.com/docs/reference/engine/classes/Animator): read the class description, EvaluationThrottled, PreferLodEnabled.

## Evidence limits
`GetTrackByAnimationId` behavior with two tracks of the same id was not tested.

## Next exercise
Search the client scripts for module-level track caches and list which ones are not cleared on CharacterAdded.

Related: [K Combat Systems Engineering](INDEX.md) · [K53 Animation replication facts](K53%20Animation%20replication%20facts.md) · [K03 Roblox server authority beta](K03%20Roblox%20server%20authority%20beta.md)
